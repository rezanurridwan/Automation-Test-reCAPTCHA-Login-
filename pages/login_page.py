from urllib.parse import urlsplit

from playwright.sync_api import Error, TimeoutError as PlaywrightTimeoutError, expect

class LoginPage:
    def __init__(self, page, settings):
        self.page = page
        self.settings = settings
        form = page.locator("#login")
        self.email = page.get_by_test_id("login_email")
        self.password = form.locator("input[type=password]")
        self.submit = form.get_by_role("button", name="Masuk")