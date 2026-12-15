import os
import pytest

from utils.assertions import assert_rejected_by_recaptcha, assert_login_success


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