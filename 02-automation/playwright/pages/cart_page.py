from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator('[data-test="inventory-item"]')
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

    def checkout(self):
        self.checkout_button.click()
        self.page.wait_for_url("**/checkout-step-one.html")
