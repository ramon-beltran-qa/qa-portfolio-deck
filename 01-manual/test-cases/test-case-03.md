# TC-03: Locked-out user cannot log in

| Field | Value |
|---|---|
| **ID** | TC-03 |
| **Requirement** | REQ-03 |
| **Type** | Functional / Negative |
| **Priority** | High |
| **Module** | Login |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Browser open at https://www.saucedemo.com

## Steps
1. Type `locked_out_user` in **Username**
2. Type `secret_sauce` in **Password**
3. Click **Login**

## Expected result
An error is shown: *Epic sadface: Sorry, this user has been locked out.* The user stays on the login page.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_login_locked_out_user_is_rejected` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
