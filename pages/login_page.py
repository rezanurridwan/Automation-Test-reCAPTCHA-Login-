from urllib.parse import urlsplit

from playwright.sync_api import Error, TimeoutError as PlaywrightTimeout, expect

class LoginPage:
    def __init__(self, page, settings):
        self.page = page
        self.settings = settings
        form = page.locator("#login")
        self.email = page.get_by_test_id("login-email")
        self.password = form.locator("input[type=password]")
        self.submit = form.get_by_role("button", name="Masuk")
    
    def open(self):
        self.page.goto(self.settings.base_url + self.settings.login_path)
        expect(self.email).to_be_visible(timeout=30000)
        self._wait_until_ready()

    def _wait_until_ready(self):
        try:
            self.page.wait_for_load_state("networkidle", timeout=10000)
            self.page.wait_for_function("() => !!window.grecaptcha", timeout=60000)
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
        
    def submit_and_wait(self):
        target = self.settings.auth_url.rstrip("/")
        sent = []

        def is_login_post(request):
            return request.method == "POST" and request.url.split("?")[0].rstrip("/") == target

        def catat(request):
            if is_login_post(request):
                sent.append(request)

        self.page.on("request", catat)
        try:
            for _ in range(3):
                if not self.is_filled():
                    self.fill_credentials()
                    continue
                try:
                    with self.page.expect_response(
                        lambda r: is_login_post(r.request), timeout=60000
                    ) as info:
                        self.submit.click()
                    return info.value
                except PlaywrightTimeout:
                    if sent:
                        raise AssertionError("POST terkirim tapi tidak ada response") from None
                    self._wait_until_ready()
            raise AssertionError("POST login tidak pernah terkirim")
        finally:
            self.page.remove_listener("request", catat)
            
    def expect_still_on_login(self):
        expect(self.email).to_be_visible()
        assert urlsplit(self.page.url).path == self.settings.login_path

    def expect_left_login(self):
        self.page.wait_for_url(
            lambda url: urlsplit(url).path == self.settings.success_path, timeout=60000
        )