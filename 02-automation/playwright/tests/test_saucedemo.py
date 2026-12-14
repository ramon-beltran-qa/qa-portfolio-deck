"""E2E tests for saucedemo.com (Swag Labs): the full purchase flow.

Covers login, inventory, cart, checkout and logout, plus automated
reproductions of BUG-02 and BUG-05. Each docstring names the manual test
case (TC) and requirement (REQ) it covers: see 01-manual/TRACEABILITY-MATRIX.md.
"""
import re

from playwright.sync_api import Page, expect

from pages import LoginPage, InventoryPage, CartPage, CheckoutPage

BACKPACK = "sauce-labs-backpack"


def _go_to_checkout(inventory: InventoryPage) -> CheckoutPage:
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    CartPage(inventory.page).checkout()
    return CheckoutPage(inventory.page)


# ---------- Login ----------

def test_login_valid_credentials_opens_inventory(page: Page):
    """TC-01 / REQ-01"""
    LoginPage(page).open().login()
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page).to_have_title("Swag Labs")


def test_login_wrong_password_shows_error(page: Page):
    """TC-02 / REQ-02"""
    login = LoginPage(page).open()
    login.login(password="wrong_password")
    expect(login.error).to_contain_text("Username and password do not match")
    expect(page).not_to_have_url(re.compile("inventory"))


def test_login_locked_out_user_is_rejected(page: Page):
    """TC-03 / REQ-03"""
    login = LoginPage(page).open()
    login.login(username="locked_out_user")
    expect(login.error).to_contain_text("Sorry, this user has been locked out.")
    expect(page).not_to_have_url(re.compile("inventory"))


# ---------- Inventory ----------

def test_inventory_lists_six_products(logged_in: InventoryPage):
    """TC-04 / REQ-04"""
    expect(logged_in.items).to_have_count(6)


def test_inventory_sort_price_low_to_high(logged_in: InventoryPage):
    """TC-05 / REQ-05"""
    logged_in.sort_by("lohi")
    prices = logged_in.price_values()
    assert prices == sorted(prices), f"not sorted: {prices}"


# ---------- Cart ----------

def test_add_and_remove_product_updates_badge(logged_in: InventoryPage):
    """TC-06 / REQ-06"""
    logged_in.add_to_cart(BACKPACK)
    expect(logged_in.cart_badge).to_have_text("1")
    logged_in.remove_from_cart(BACKPACK)
    expect(logged_in.cart_badge).to_have_count(0)


def test_cart_shows_added_product_name_and_price(logged_in: InventoryPage):
    """TC-07 / REQ-07"""
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    cart = CartPage(logged_in.page)
    expect(cart.items).to_have_count(1)
    expect(cart.item_names).to_have_text("Sauce Labs Backpack")
    expect(cart.item_prices).to_have_text("$29.99")


# ---------- Checkout ----------

def test_checkout_empty_form_requires_first_name(logged_in: InventoryPage):
    """TC-08 / REQ-08"""
    checkout = _go_to_checkout(logged_in)
    checkout.continue_button.click()
    expect(checkout.error).to_have_text("Error: First Name is required")


def test_checkout_complete_flow_confirms_order(logged_in: InventoryPage):
    """TC-09 / REQ-09"""
    checkout = _go_to_checkout(logged_in)
    checkout.fill_information("Ramon", "Beltran", "80000")
    expect(checkout.items).to_have_count(1)
    expect(checkout.total).to_have_text("Total: $32.39")  # $29.99 + 8% tax
    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


def test_bug02_checkout_accepts_500_char_first_name(logged_in: InventoryPage):
    """REQ-11 / BUG-02 (01-manual/bug-reports/bug-02.md).

    Documents the CURRENT defective behaviour: passes while the bug is
    present. If it starts failing, the bug was fixed: close BUG-02.
    """
    checkout = _go_to_checkout(logged_in)
    checkout.fill_information("A" * 500, "Beltran", "80000")
    expect(checkout.error).to_have_count(0)
    expect(logged_in.page).to_have_url(re.compile(r"/checkout-step-two\.html$"))


# ---------- Session ----------

def test_logout_returns_to_login(logged_in: InventoryPage):
    """TC-10 / REQ-10"""
    logged_in.logout()
    expect(logged_in.page).to_have_url(re.compile(r"saucedemo\.com/$"))
    expect(LoginPage(logged_in.page).login_button).to_be_visible()


def test_bug05_cart_persists_after_logout(logged_in: InventoryPage):
    """REQ-10 / BUG-05 (01-manual/bug-reports/bug-05.md).

    Documents the CURRENT defective behaviour: the cart survives a logout.
    If it starts failing, the bug was fixed: close BUG-05.
    """
    logged_in.add_to_cart(BACKPACK)
    logged_in.logout()
    LoginPage(logged_in.page).login()
    expect(logged_in.cart_badge).to_have_text("1")
