# Module 2: Test automation

## UI / E2E: Playwright + pytest

12 tests on **Sauce Demo** ([`tests/test_saucedemo.py`](playwright/tests/test_saucedemo.py)):
login (valid, wrong password, locked-out user), inventory (6 products, sort by price), cart
(add/remove, contents), checkout (required fields, totals and confirmation), logout, and automated
reproductions of **BUG-02** and **BUG-05**.

- **Page Object Model:** one class per screen in [`pages/`](playwright/pages/); tests never touch selectors.
- **pytest-playwright fixtures:** `page` per test, `logged_in` fixture in [`conftest.py`](playwright/conftest.py).
- **Traceability:** each test's docstring names its test case and requirement (e.g. `TC-09 / REQ-09`).
- **Debugging:** on failure, Playwright keeps a trace and a screenshot (`test-results/`); an HTML
  report is always generated (`reports/e2e-report.html`). In CI both are uploaded as artifacts.

```bash
cd 02-automation/playwright
pip install -r requirements.txt
python -m playwright install chromium
pytest -v
```

## API: Postman + Newman

Collection on [JSONPlaceholder](https://jsonplaceholder.typicode.com), full CRUD: 5 requests, 14 assertions.

| Request | Checks |
|---|---|
| `GET /posts` | 200, 100 posts, structure of each post, response time < 2 s |
| `GET /posts/1` | 200, structure, `id = 1`, title not empty |
| `POST /posts` | 201, created with `id = 101` |
| `PUT /posts/1` | 200, fields updated |
| `DELETE /posts/1` | 200, empty object |

```bash
newman run 02-automation/postman/collection.json -e 02-automation/postman/environment.json
```

## CI
[GitHub Actions](../.github/workflows/test.yml) runs E2E, API and performance as three parallel
jobs on every push and pull request.
