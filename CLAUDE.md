# Device Passport — notes for AI agents

- Domain `device_passport`, repository `systemedomotiqueresilient/ha-device-passport`. Name checked free on 2026-12-05 and 2026-12-07 (HACS default, HA core, GitHub).
- Project card: Evernote notebook of the agents, note 22. Read it before any change.
- Rules (SDR): no third-party service, no new Python dependency, FR/EN texts, `ruff check` clean, pytest coverage ≥ 50 % (currently ~96 %), VERSION consistent with `manifest.json`, `const.py` and README, CHANGELOG and ROADMAP kept up to date, commits signed `systemedomotiqueresilient <317274367+systemedomotiqueresilient@users.noreply.github.com>` (never the old noreply address without the id; history rewrite only after the catalog PR ends).
- Minimum HA: 2026.3 (brand folder, OptionsFlowWithReload). Only `translations/` (no `strings.json`).
- Logging: never WARNING for normal situations (Bug Beacon turns WARNING+ into repairs).
- Frontend: plain web component in `frontend/`, no build. User text only through `textContent`; only http(s) links rendered.
- Files: nothing is ever deleted. Duplicates → `inbox/_duplicates`, unsupported or set aside → `inbox/_rejected`.
- Light data in `.storage/device_passport.data` (always in HA backups); files in the user's folder (default `/share/device_passport`).
- Shared tools copied unchanged from ha-sdr (main 4facc19): tools/iqs_check.py 1.1.0 (SHA-256 checked by tests/test_quality_scale.py) and tools/check_manifest.py; quality_scale.yaml has the 54 core rules, silver passes; coverage fail_under 95.
- Dev: `pip install -r requirements_test.txt pytest-cov && pytest --cov && ruff check .`
- Publication rules (Evernote notes 00 and 04): README with Marketplace then HACS sections inside `ha-marketplace:exclude` markers; manifest `categories` = productivity_information.documents_photos (to validate by Mathieu); release tag = manifest version; never write user YAML (catalog refusal of Package Keeper, 2026-12-08); one catalog request at a time, order decided by Mathieu.
- Mathieu's local clone: C:\Users\Mathieu\Documents\Gits\Device_Passport\ha-device-passport. His instance: ask for Entity Brief's integrations file (entity_brief_integrations.yaml).
- Event loop: every disk access (resolve, stat, is_file, isdir, open…) runs in the executor; `/share` may be a slow network mount (catalog review of 0.1.0, frenck).
- Catalog review lessons (Evernote note 00): no `allowlist_external_dirs`, no internal data of another integration, no automatic page reload, imports only from `__all__`. While the catalog PR is open, change nothing unless the review asks for it.
- CHANGELOG: Keep a Changelog 1.1.0 (Added / Changed / Fixed…, link references at the bottom).
- End of every version (Evernote note 00): CHANGELOG and versions consistent, Notion card "Fiche intégration — Device Passport" updated, site file `device-passport.md` (Evernote note 26) delivered, row of the Notion page "Suivi des intégrations SDR au Marketplace" updated, entry in the journal (note 02), bundle including HEAD.
