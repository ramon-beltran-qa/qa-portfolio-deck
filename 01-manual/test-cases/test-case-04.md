# TC-04: Inventory lists all six products

| Field | Value |
|---|---|
| **ID** | TC-04 |
| **Requirement** | REQ-04 |
| **Type** | Functional / UI |
| **Priority** | Medium |
| **Module** | Inventory |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`

## Steps
1. Look at the product list on `/inventory.html`
2. Count the product cards
3. Check each card has name, description, price and **Add to cart** button

## Expected result
Exactly **6** products are listed, each with name, description, price and an **Add to cart** button.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_inventory_lists_six_products` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
