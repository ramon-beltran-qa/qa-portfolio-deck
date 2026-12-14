from playwright.sync_api import Page


class InventoryPage:
    URL_PATTERN = "**/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator('[data-test="inventory-item"]')
        self.prices = page.locator('[data-test="inventory-item-price"]')
        self.sort_select = page.locator('[data-test="product-sort-container"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')

    def add_to_cart(self, product_slug: str):
        """product_slug as used in data-test ids, e.g. 'sauce-labs-backpack'."""
        self.page.locator(f'[data-test="add-to-cart-{product_slug}"]').click()

    def remove_from_cart(self, product_slug: str):
        self.page.locator(f'[data-test="remove-{product_slug}"]').click()

    def sort_by(self, option_value: str):
        """'az', 'za', 'lohi' or 'hilo'."""
        self.sort_select.select_option(option_value)

    def price_values(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]

    def open_cart(self):
        self.cart_link.click()
        self.page.wait_for_url("**/cart.html")

    def logout(self):
        self.menu_button.click()
        self.logout_link.click()
