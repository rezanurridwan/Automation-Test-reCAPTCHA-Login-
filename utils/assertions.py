PESAN_DITOLAK = ("recaptcha token is required", "recaptcha verification failed")


def assert_rejected_by_recaptcha(response):
    status = response.status
    assert 400 <= status < 500, f"Diharapkan 4xx, dapat {status}"

    message = str(response.json().get("message", ""))
    assert any(p in message.lower() for p in PESAN_DITOLAK), (
        f"Ditolak ({status}) tapi bukan karena reCAPTCHA: {message}"
    )
def assert_login_success(response):
    assert 200 <= response.status < 300, f"Diharapkan 2xx, dapat {response.status}"