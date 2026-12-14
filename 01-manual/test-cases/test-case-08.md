# TC-08: Checkout form requires First Name

| Field | Value |
|---|---|
| **ID** | TC-08 |
| **Requirement** | REQ-08 |
| **Type** | Functional / Negative |
| **Priority** | High |
| **Module** | Checkout |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`
- *Sauce Labs Backpack* in the cart

## Steps
1. Open the cart and click **Checkout**
2. Leave all fields empty
3. Click **Continue**

## Expected result
The form does not advance and shows *Error: First Name is required*.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_checkout_empty_form_requires_first_name` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
