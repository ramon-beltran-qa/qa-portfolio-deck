# Test Plan: Sauce Demo (Swag Labs)

## 1. Objective
Verify that a customer can log in, browse products, manage the cart and complete a purchase on
**https://www.saucedemo.com**, and find defects in input validation and session handling before release.

## 2. Scope

### In scope
- Login (valid, invalid and locked-out users)
- Inventory (product list, sorting)
- Cart (add, remove, contents)
- Checkout (required fields, totals, order confirmation, input validation)
- Session (logout and state after logout)
- Public REST API contract (JSONPlaceholder, `02-automation/postman/`)
- Load behaviour of a public demo API (QuickPizza, `03-performance/`)

### Out of scope
- Payment processing (the demo has no real payment)
- Other demo users (`problem_user`, `performance_glitch_user`, …): next cycle
- Browsers other than Chromium; mobile devices

## 3. Test approach

| Level | How | Where |
|---|---|---|
| Manual functional | 10 scripted test cases | `01-manual/test-cases/` |
| Exploratory | Input validation and session; findings filed as bugs | `01-manual/bug-reports/` |
| UI automation (E2E) | Playwright + pytest, Page Object Model, runs on every push | `02-automation/playwright/` |
| API | Postman collection run by Newman, runs on every push | `02-automation/postman/` |
| Performance | k6 load test with thresholds, runs on every push | `03-performance/` |

Every requirement is mapped to its tests in the [traceability matrix](TRACEABILITY-MATRIX.md).

## 4. Environment
- Application: https://www.saucedemo.com (public demo, test credentials published on the login page)
- Browser: Chromium (Playwright); manual runs on Chrome, Windows 11
- CI: GitHub Actions, `ubuntu-latest`

## 5. Entry criteria
- Application reachable
- Test cases reviewed and linked to a requirement

## 6. Exit criteria
- 100% of test cases executed
- All automated suites green in CI
- No open Critical defects; open High defects documented with reproduction steps

## 7. Deliverables
- 10 test cases, 5 bug reports, traceability matrix
- 12 automated E2E tests, 5 API requests (14 assertions), 1 k6 load test
- CI reports downloadable from each GitHub Actions run (HTML E2E report, Newman HTML report, k6 summary)
