# TC-09: Complete checkout confirms the order

| Field | Value |
|---|---|
| **ID** | TC-09 |
| **Requirement** | REQ-09 |
| **Type** | Functional / E2E |
| **Priority** | High |
| **Module** | Checkout |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`
- *Sauce Labs Backpack* in the cart

## Steps
1. Open the cart and click **Checkout**
2. Fill First Name `Ramon`, Last Name `Beltran`, Zip `80000`
3. Click **Continue**
4. Check the overview total
5. Click **Finish**

## Expected result
The overview shows 1 item and **Total: $32.39** (item $29.99 + tax $2.40). After **Finish** the page shows **Thank you for your order!**

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_checkout_complete_flow_confirms_order` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
