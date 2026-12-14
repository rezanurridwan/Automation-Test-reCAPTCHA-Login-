from urllib.parse import urlsplit

from playwright.sync_api import Error, TimeoutError as PlaywrightTimeout, expect

class LoginPage:
    def __init__(self, page, settings):
        self.page = page
        self.settings = settings
        form = page.locator("#login")
        self.email = page.get_by_test_id("login_email")
        self.password = form.locator("input[type=password]")
        self.submit = form.get_by_role("button", name="Masuk")
    
    def open(self):
        self.page.goto(self.settings.base_url + self.settings.login_path)
        expect(self.email).to_be_visible(timeout=30000)
        self._wait_until_ready()

    def _wait_until_ready(self):
        try:
            self.page.wait_for_load_state("networkidle", timeout=10000)
            self.page.wait_for_function("() => !!window.grecaptcha", timeout=10000)
        except PlaywrightTimeout:
            pass
    def fill_credentials(self):
        try:
            self.email.fill(self.settings.email)
            self.password.fill(self.settings.password)
        except Error:
            raise AssertionError("Gagal mengisi form login") from None

    def is_filled(self) -> bool:
        return (self.email.input_value() == self.settings.email
                and self.password.input_value() == self.settings.password)