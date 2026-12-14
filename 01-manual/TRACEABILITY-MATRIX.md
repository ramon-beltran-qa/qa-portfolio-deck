# Traceability Matrix: Requirements → Tests

Maps every requirement to its manual test case (TC), automated test, and linked defects.

**Coverage criterion**
- ✅ **Covered**: manual test case AND automated test (API and performance: automated and verified in CI)
- ⚠️ **Partial**: one layer only
- ❌ **Not covered**

**Result** is the outcome of the last run (2026-12-14): ✅ meets the requirement · 🐞 open defect.

---

## Sauce Demo (Swag Labs): UI

| REQ | Requirement | Manual | Automated (`test_saucedemo.py`) | Defects | Coverage | Result |
|---|---|---|---|---|---|---|
| REQ-01 | Valid login opens the inventory | [TC-01](test-cases/test-case-01.md) | `test_login_valid_credentials_opens_inventory` | — | ✅ | ✅ |
| REQ-02 | Wrong password is rejected with an error | [TC-02](test-cases/test-case-02.md) | `test_login_wrong_password_shows_error` | — | ✅ | ✅ |
| REQ-03 | A locked-out user cannot log in | [TC-03](test-cases/test-case-03.md) | `test_login_locked_out_user_is_rejected` | — | ✅ | ✅ |
| REQ-04 | The inventory lists 6 complete products | [TC-04](test-cases/test-case-04.md) | `test_inventory_lists_six_products` | — | ✅ | ✅ |
| REQ-05 | Products can be sorted by price | [TC-05](test-cases/test-case-05.md) | `test_inventory_sort_price_low_to_high` | — | ✅ | ✅ |
| REQ-06 | Adding/removing a product updates the cart badge | [TC-06](test-cases/test-case-06.md) | `test_add_and_remove_product_updates_badge` | — | ✅ | ✅ |
| REQ-07 | The cart shows each product with name and price | [TC-07](test-cases/test-case-07.md) | `test_cart_shows_added_product_name_and_price` | — | ✅ | ✅ |
| REQ-08 | Checkout requires the customer's data | [TC-08](test-cases/test-case-08.md) | `test_checkout_empty_form_requires_first_name` | — | ✅ | ✅ |
| REQ-09 | Checkout calculates the total and confirms the order | [TC-09](test-cases/test-case-09.md) | `test_checkout_complete_flow_confirms_order` | — | ✅ | ✅ |
| REQ-10 | Logout ends the session and clears its state | [TC-10](test-cases/test-case-10.md) | `test_logout_returns_to_login`, `test_bug05_cart_persists_after_logout` | [BUG-05](bug-reports/bug-05.md) | ✅ | 🐞 |
| REQ-11 | Checkout validates length and format of the input | Exploratory | `test_bug02_checkout_accepts_500_char_first_name` | [BUG-02](bug-reports/bug-02.md), [BUG-03](bug-reports/bug-03.md), [BUG-04](bug-reports/bug-04.md) | ✅ | 🐞 |
| REQ-12 | Product names and descriptions are consistent | Exploratory | — | [BUG-01](bug-reports/bug-01.md) | ⚠️ | 🐞 |

## JSONPlaceholder: REST API (Postman + Newman)

| REQ | Requirement | Request (assertions) | Coverage | Result |
|---|---|---|---|---|
| REQ-13 | List all posts | `GET /posts` (5) | ✅ | ✅ |
| REQ-14 | Read one post | `GET /posts/1` (3) | ✅ | ✅ |
| REQ-15 | Create a post | `POST /posts` (2) | ✅ | ✅ |
| REQ-16 | Update a post | `PUT /posts/1` (2) | ✅ | ✅ |
| REQ-17 | Delete a post | `DELETE /posts/1` (2) | ✅ | ✅ |

## QuickPizza: performance (k6)

| REQ | Requirement | Test | Coverage | Result |
|---|---|---|---|---|
| REQ-18 | With 10 concurrent users: p95 < 1.5 s overall, p95 < 2 s for recommendations, < 1% errors | [`quickpizza-load-test.js`](../03-performance/k6-scripts/quickpizza-load-test.js) | ✅ | see latest CI run |

---

## Coverage summary

| Metric | Value |
|---|---|
| Requirements | 18 |
| ✅ Covered (two layers or verified in CI) | 17 |
| ⚠️ Partial | 1 (REQ-12) |
| ❌ Not covered | 0 |
| **Full coverage** | **94%** |
| **At least one layer** | **100%** |

### Gaps and next steps
1. **REQ-12** has no automated check: compare each product's name with its description.
2. **BUG-03 and BUG-04** are not yet reproduced by automated tests (only BUG-02 and BUG-05 are).
3. Other demo users (`problem_user`, `performance_glitch_user`) are out of scope for this cycle.
