from playwright.sync_api import Page

STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"  # public demo credentials published on saucedemo.com


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto("/")
        return self

    def login(self, username: str = STANDARD_USER, password: str = PASSWORD):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
