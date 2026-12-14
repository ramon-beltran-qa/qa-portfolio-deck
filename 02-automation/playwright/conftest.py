"""Shared fixtures. pytest-playwright provides `page`, `browser`, `context`.

Set CHROMIUM_PATH to use a custom Chromium binary (used inside the Cline
code-server container, see ../../05-ai-assisted/).
"""
import os

import pytest

from pages import LoginPage, InventoryPage


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    path = os.environ.get("CHROMIUM_PATH")
    if path:
        return {**browser_type_launch_args, "executable_path": path}
    return browser_type_launch_args


@pytest.fixture
def logged_in(page) -> InventoryPage:
    """A page already logged in as standard_user, on the inventory screen."""
    LoginPage(page).open().login()
    page.wait_for_url(InventoryPage.URL_PATTERN)
    return InventoryPage(page)
