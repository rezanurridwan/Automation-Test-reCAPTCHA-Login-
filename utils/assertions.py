def assert_rejected_by_recaptcha(response):
    status = response.status
    assert 400 <= status < 500, f"Diharapkan 4xx, dapat {status}"

    message = str(response.json().get("message", ""))
    assert "recaptcha verification failed" in message.lower(), (
        f"Ditolak ({status}) tapi bukan karena reCAPTCHA: {message}"
    )