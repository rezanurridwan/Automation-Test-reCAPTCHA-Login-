from utils.assertions import assert_rejected_by_recaptcha


def test_login_via_automation_is_blocked_by_recaptcha(login_page):
    login_page.open()
    login_page.fill_credentials()

    response = login_page.submit_and_wait()

    assert_rejected_by_recaptcha(response)
    login_page.expect_still_on_login()