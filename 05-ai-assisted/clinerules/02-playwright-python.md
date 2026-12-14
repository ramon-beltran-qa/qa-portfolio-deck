# Playwright Python Conventions

## Structure
- pytest + pytest-playwright: use the `page` fixture, never launch browsers by hand
- Page Object Model: one class per screen in `02-automation/playwright/pages/`
- Tests only call page objects; selectors live in the page objects
- Selectors by `data-test` when they exist
- Each test docstring names its TC and REQ (traceability)

## Assertions
- Use `expect()` from `playwright.sync_api` (auto-waits)
- Plain `assert` only for computed values (e.g. a sorted list)

## Running
- Headless by default (pytest-playwright)
- Inside the code-server container: export `CHROMIUM_PATH=/home/coder/chromium-wrapper.sh`
  (read by `conftest.py`), never `headless=False`
- Traces and screenshots are kept only for failed tests (`pytest.ini`)
