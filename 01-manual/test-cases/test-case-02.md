# TC-02: Login with a wrong password is rejected

| Field | Value |
|---|---|
| **ID** | TC-02 |
| **Requirement** | REQ-02 |
| **Type** | Functional / Negative |
| **Priority** | High |
| **Module** | Login |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Browser open at https://www.saucedemo.com

## Steps
1. Type `standard_user` in **Username**
2. Type `wrong_password` in **Password**
3. Click **Login**

## Expected result
An error is shown: *Epic sadface: Username and password do not match any user in this service*. The user stays on the login page.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_login_wrong_password_shows_error` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
