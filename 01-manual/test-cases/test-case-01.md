# TC-01: Login with valid credentials opens the inventory

| Field | Value |
|---|---|
| **ID** | TC-01 |
| **Requirement** | REQ-01 |
| **Type** | Functional |
| **Priority** | High |
| **Module** | Login |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Browser open at https://www.saucedemo.com

## Steps
1. Type `standard_user` in **Username**
2. Type `secret_sauce` in **Password**
3. Click **Login**

## Expected result
The app navigates to `/inventory.html` and the page title is **Swag Labs**.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_login_valid_credentials_opens_inventory` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
