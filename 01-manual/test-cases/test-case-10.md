# TC-10: Logout returns to the login page

| Field | Value |
|---|---|
| **ID** | TC-10 |
| **Requirement** | REQ-10 |
| **Type** | Functional / Session |
| **Priority** | High |
| **Module** | Session |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`

## Steps
1. Open the menu (top left)
2. Click **Logout**

## Expected result
The app returns to the login page at the site root and the **Login** button is visible.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_logout_returns_to_login` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).

## Notes
Related defect: after logging back in, the cart still has the items from before logout: see [BUG-05](../bug-reports/bug-05.md) (automated: `test_bug05_cart_persists_after_logout`).
