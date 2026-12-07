# Device Passport — notes for AI agents

- Domain `device_passport`, repository `systemedomotiqueresilient/ha-device-passport`. Name checked free on 2026-12-05 and 2026-12-07 (HACS default, HA core, GitHub).
- Project card: Evernote notebook of the agents, note 22. Read it before any change.
- Rules (SDR): no third-party service, no new Python dependency, FR/EN texts, `ruff check` clean, pytest coverage ≥ 50 % (currently ~96 %), VERSION consistent with `manifest.json`, `const.py` and README, CHANGELOG and ROADMAP kept up to date, commits signed `systemedomotiqueresilient` with the GitHub noreply address.
- Minimum HA: 2026.3 (brand folder, OptionsFlowWithReload). Only `translations/` (no `strings.json`).
- Logging: never WARNING for normal situations (Bug Beacon turns WARNING+ into repairs).
- Frontend: plain web component in `frontend/`, no build. User text only through `textContent`; only http(s) links rendered.
- Files: nothing is ever deleted. Duplicates → `inbox/_duplicates`, unsupported or set aside → `inbox/_rejected`.
- Light data in `.storage/device_passport.data` (always in HA backups); files in the user's folder (default `/share/device_passport`).
- Dev: `pip install -r requirements_test.txt pytest-cov && pytest --cov && ruff check .`
