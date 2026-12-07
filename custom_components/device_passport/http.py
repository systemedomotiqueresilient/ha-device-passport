"""HTTP views: multiple upload, and opening an invoice from the panel.

The panel opens an invoice with a signed path (auth/sign_path), so the link
works in a new tab without exposing the access token.
"""

from __future__ import annotations

from http import HTTPStatus
import logging
from pathlib import Path
from typing import IO
from urllib.parse import quote, unquote
import uuid

from aiohttp import BodyPartReader, web
from homeassistant.components.http import HomeAssistantView
from homeassistant.core import HomeAssistant

from .const import INVOICE_URL, MAX_UPLOAD_BYTES, UPLOAD_URL
from .invoices import safe_name, unique_path
from .runtime import get_runtime, update_classify_issue

_LOGGER = logging.getLogger(__name__)


def _is_admin(request: web.Request) -> bool:
    user = request.get("hass_user")
    return bool(user and user.is_admin)


class UploadView(HomeAssistantView):
    """Receive one or more files and file them through the inbox pipeline."""

    url = UPLOAD_URL
    name = "api:device_passport:upload"
    requires_auth = True

    async def post(self, request: web.Request) -> web.Response:
        """Handle a multipart upload."""
        hass: HomeAssistant = request.app["hass"]
        if not _is_admin(request):
            return self.json_message("Admin only", HTTPStatus.FORBIDDEN)
        data = get_runtime(hass)
        if data is None:
            return self.json_message("Not loaded", HTTPStatus.SERVICE_UNAVAILABLE)
        inbox = data.library.inbox
        names: list[str] = []
        too_large: list[str] = []
        reader = await request.multipart()
        while (part := await reader.next()) is not None:
            if not isinstance(part, BodyPartReader) or not part.filename:
                continue
            final = await _receive(hass, part, inbox)
            if final is None:
                too_large.append(part.filename)
            else:
                names.append(final)
        report = await data.library.async_ingest_now(names)
        update_classify_issue(hass, data)
        result = report.as_dict()
        result["too_large"] = too_large
        return self.json(result)


async def _receive(hass: HomeAssistant, part: BodyPartReader, inbox: Path) -> str | None:
    """Stream one part to inbox/.upload-<uuid>.part, then rename it."""
    temp = inbox / f".upload-{uuid.uuid4().hex}.part"
    handle: IO[bytes] = await hass.async_add_executor_job(temp.open, "wb")
    written = 0
    try:
        while chunk := await part.read_chunk(256 * 1024):
            written += len(chunk)
            if written > MAX_UPLOAD_BYTES:
                break
            await hass.async_add_executor_job(handle.write, chunk)
    finally:
        await hass.async_add_executor_job(handle.close)
    if written > MAX_UPLOAD_BYTES:
        await hass.async_add_executor_job(temp.unlink)
        return None

    def _rename() -> str:
        target = unique_path(inbox, safe_name(unquote(part.filename or "file")))
        temp.rename(target)
        return target.name

    return await hass.async_add_executor_job(_rename)


class InvoiceView(HomeAssistantView):
    """Serve an indexed invoice (admins, or a signed path made by an admin)."""

    url = INVOICE_URL
    name = "api:device_passport:invoice"
    requires_auth = True

    async def get(self, request: web.Request, sha: str) -> web.StreamResponse:
        """Return the file inline."""
        hass: HomeAssistant = request.app["hass"]
        if not _is_admin(request):
            return self.json_message("Admin only", HTTPStatus.FORBIDDEN)
        data = get_runtime(hass)
        if data is None:
            return self.json_message("Not loaded", HTTPStatus.SERVICE_UNAVAILABLE)
        path = data.library.file_path(sha)
        if path is None or not await hass.async_add_executor_job(path.is_file):
            return self.json_message("Not found", HTTPStatus.NOT_FOUND)
        record = data.store.invoices[sha]
        filename = quote(safe_name(record["filename"]))
        return web.FileResponse(
            path,
            headers={
                "Content-Type": record["mime"],
                "Content-Disposition": f"inline; filename*=UTF-8''{filename}",
                "X-Content-Type-Options": "nosniff",
                "Cache-Control": "private, no-store",
            },
        )
