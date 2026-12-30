"""The test guard really catches disk access made by the integration on the event loop."""

from __future__ import annotations

from tests.conftest import _PACKAGE


async def test_guard_catches_disk_access_on_loop(no_disk_access_on_event_loop) -> None:
    """Code living in the integration's folder that calls os.stat on the loop is reported."""
    code = compile("import os\nos.stat('.')\n", f"{_PACKAGE}/fake_module.py", "exec")
    exec(code, {})
    assert no_disk_access_on_event_loop == ["stat('.',)"]
    no_disk_access_on_event_loop.clear()


async def test_guard_allows_the_executor(hass, no_disk_access_on_event_loop) -> None:
    """The same call run in the executor is allowed."""
    source = "import os\ndef run():\n    os.stat('.')\n"
    code = compile(source, f"{_PACKAGE}/fake_module.py", "exec")
    namespace: dict = {}
    exec(code, namespace)
    await hass.async_add_executor_job(namespace["run"])
    assert no_disk_access_on_event_loop == []


async def test_guard_sees_through_pathlib(no_disk_access_on_event_loop) -> None:
    """A Path.resolve() or is_file() made by the integration is caught behind pathlib."""
    source = "from pathlib import Path\nPath('.').resolve()\nPath('x').is_file()\n"
    exec(compile(source, f"{_PACKAGE}/fake_module.py", "exec"), {})
    assert no_disk_access_on_event_loop
    no_disk_access_on_event_loop.clear()
