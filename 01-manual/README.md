# Module 1: Manual Testing

Application under test: **Sauce Demo (Swag Labs)**, https://www.saucedemo.com

- [Test plan](test-plan.md): objective, scope, approach, entry/exit criteria
- [Traceability matrix](TRACEABILITY-MATRIX.md): 18 requirements → tests and defects

## Test cases

| ID | Title | Type | Priority | Result | Automated |
|---|---|---|---|---|---|
| [TC-01](test-cases/test-case-01.md) | Login with valid credentials opens the inventory | Functional | High | ✅ PASS | ✅ |
| [TC-02](test-cases/test-case-02.md) | Login with a wrong password is rejected | Negative | High | ✅ PASS | ✅ |
| [TC-03](test-cases/test-case-03.md) | Locked-out user cannot log in | Negative | High | ✅ PASS | ✅ |
| [TC-04](test-cases/test-case-04.md) | Inventory lists all six products | Functional / UI | Medium | ✅ PASS | ✅ |
| [TC-05](test-cases/test-case-05.md) | Sort products by price, low to high | Functional | Medium | ✅ PASS | ✅ |
| [TC-06](test-cases/test-case-06.md) | Add and remove a product updates the cart badge | Functional | High | ✅ PASS | ✅ |
| [TC-07](test-cases/test-case-07.md) | Cart shows the added product with name and price | Functional | High | ✅ PASS | ✅ |
| [TC-08](test-cases/test-case-08.md) | Checkout form requires First Name | Negative | High | ✅ PASS | ✅ |
| [TC-09](test-cases/test-case-09.md) | Complete checkout confirms the order | E2E | High | ✅ PASS | ✅ |
| [TC-10](test-cases/test-case-10.md) | Logout returns to the login page | Session | High | ✅ PASS (see BUG-05) | ✅ |

Last executed: 2026-12-14, Chromium, Windows 11.

## Bug reports

Found by exploratory testing. Reports are written in Spanish; titles translated here.

| ID | Title | Severity | Priority | Automated repro |
|---|---|---|---|---|
| [BUG-01](bug-reports/bug-01.md) | Product "Backpack" described as "Sly Pack" (content inconsistency) | Low | Low | — |
| [BUG-02](bug-reports/bug-02.md) | Checkout accepts a 500-character first name | Medium | Medium | ✅ |
| [BUG-03](bug-reports/bug-03.md) | Checkout accepts HTML in Last Name (possible XSS) | High | High | — |
| [BUG-04](bug-reports/bug-04.md) | Checkout accepts a zip code made only of symbols | Medium | Medium | — |
| [BUG-05](bug-reports/bug-05.md) | Cart persists after logout | Medium | High | ✅ |

BUG-02 and BUG-05 re-verified on 2026-12-14 by their automated tests.
