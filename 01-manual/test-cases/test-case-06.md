# TC-06: Add and remove a product updates the cart badge

| Field | Value |
|---|---|
| **ID** | TC-06 |
| **Requirement** | REQ-06 |
| **Type** | Functional |
| **Priority** | High |
| **Module** | Cart |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`
- Cart is empty

## Steps
1. Click **Add to cart** on *Sauce Labs Backpack*
2. Check the cart icon badge
3. Click **Remove** on the same product
4. Check the cart icon again

## Expected result
After step 1 the badge shows **1** and the button changes to **Remove**. After step 3 the badge disappears.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_add_and_remove_product_updates_badge` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
