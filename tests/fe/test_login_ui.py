import os
import pytest

from utils.assertions import assert_rejected_by_recaptcha, assert_login_success

def ganti_token(page, settings, token):
    """Ganti header x-recaptcha-token pada POST login sebelum dikirim."""
    target = settings.auth_url.rstrip("/")
    diganti = []

    def handler(route):
        request = route.request
        if request.method != "POST":
            return route.continue_()
        headers = {**request.headers, "x-recaptcha-token": token}
        diganti.append(True)
        route.continue_(headers=headers)
    page.route(lambda url: url.split("?")[0].rstrip("/") == target, handler)
    return diganti

def login(login_page):
    login_page.open()
    login_page.fill_credentials()
    return login_page.submit_and_wait()
    

def test_login_via_automation_is_blocked_by_recaptcha(login_page):
    login_page.open()
    login_page.fill_credentials()

    response = login_page.submit_and_wait()

    assert_rejected_by_recaptcha(response)
    login_page.expect_still_on_login()

def test_login_via_automation_with_bypass_id(login_page):
    os.environ["RECAPTCHA_BYPASS_ID"] = login_page.settings.bypass_id

    login_page.open()
    login_page.fill_credentials()

    response = login_page.submit_and_wait()

    assert_login_success(response)
    
def test_login_with_recaptcha_token_succeeds(page, settings, login_page):
    token = os.getenv("RECAPTCHA_TOKEN")
    if not token:
        pytest.skip("RECAPTCHA_TOKEN belum diisi")
    diganti = ganti_token(page, settings, token)

    response = login(login_page)
    print(f"\nPOST /api/user/auth/ -> HTTP {response.status}")

    assert diganti, "Header token tidak sempat diganti"
    assert_login_success(response)
    login_page.expect_left_login()
    print(f"Halaman setelah login: {page.url}")

    # page.wait_for_timeout(5000)