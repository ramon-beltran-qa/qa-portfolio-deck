# TC-05: Sort products by price, low to high

| Field | Value |
|---|---|
| **ID** | TC-05 |
| **Requirement** | REQ-05 |
| **Type** | Functional |
| **Priority** | Medium |
| **Module** | Inventory |
| **Application** | Sauce Demo (Swag Labs), https://www.saucedemo.com |

## Preconditions
- Logged in at https://www.saucedemo.com as `standard_user` / `secret_sauce`

## Steps
1. Open the sort dropdown (top right)
2. Select **Price (low to high)**
3. Read the prices from top to bottom

## Expected result
Prices are in ascending order: $7.99 first, $49.99 last.

## Actual result
✅ PASS: executed 2026-12-14, Chromium, Windows 11.

## Automation
Covered by `test_inventory_sort_price_low_to_high` in [test_saucedemo.py](../../02-automation/playwright/tests/test_saucedemo.py).
