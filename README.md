# OrangeHRM — Playwright (Python) Test Automation

End-to-end UI test suite for the public [OrangeHRM demo](https://opensource-demo.orangehrmlive.com/),
built with **Python, Playwright and pytest** using the **Page Object Model**.

> Status: work in progress — built incrementally, module by module.

## Coverage so far

| Area      | What is tested |
|-----------|----------------|
| Auth      | page render, valid login, 4 invalid-credential combos, required-field validation, SQL-injection payload, forgot-password flow, logout, session invalidation, protected-route redirect |
| Dashboard | module landing, full main-menu presence, navigation to 10 modules, user dropdown |

## Project layout

```
config/      settings (env-driven, no secrets in code)
pages/       page objects (BasePage -> LoginPage, DashboardPage ...)
tests/       tests grouped by feature (auth/, dashboard/ ...)
utils/       small shared helpers
conftest.py  fixtures: cached admin session, page-object fixtures
pytest.ini   markers, reporting, trace/video/screenshot on failure
.github/     CI workflow
```

## Design decisions

- **Page Object Model** — locators and actions live in `pages/`; tests read like requirements.
- **Resilient locators** — role / placeholder / text based, no brittle XPath.
- **Auth once per worker** — tests marked `@pytest.mark.authenticated` reuse a saved session
  (via `storage_state`), so login is tested once, not before every test.
- **Independent tests** — no ordering dependencies, safe to run in parallel (`pytest-xdist`).
- **Failure diagnostics** — screenshot, video and Playwright trace kept for failed tests only.
- **Config via env** — see `.env.example`.

## Setup

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

## Running

```powershell
pytest                      # whole suite
pytest -n 4                 # in parallel
pytest -m smoke             # critical path only
pytest -m "auth and negative"
pytest --headed --slowmo 300
pytest --browser firefox    # needs: playwright install firefox
```

Report: `reports/report.html`. Open a failure trace with
`playwright show-trace reports/artifacts/<test>/trace.zip`.

## Notes

The demo is a shared public environment that resets periodically, so tests only rely on
the built-in `Admin` account and avoid assumptions about existing data.
