# TC-07: Cart shows the added product with name and price

| Field | Value |
|---|---|
| **ID** | TC-07 |
| **Requirement** | REQ-07 |
| **Type** | Functional |
| **Priority** | High |
| **Module** | Cart |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`
- Cart is empty

## Steps
1. Click **Add to cart** on *Sauce Labs Backpack*
2. Click the cart icon

## Expected result
The cart lists 1 item: **Sauce Labs Backpack**, **$29.99**, quantity 1.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_cart_shows_added_product_name_and_price` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
