import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str
    auth_url: str
    login_path: str
    success_path: str
    email: str = field(repr=False)
    password: str = field(repr=False)
    bypass_id: str = field(repr=False)
    recaptcha: str = field(repr=False)

def _wajib(nama: str) -> str:
    nilai = os.getenv(nama)
    if not nilai:
        raise RuntimeError(f"{nama} belum diisi di .env")
    return nilai


def load_settings() -> Settings:
    return Settings(
        base_url=_wajib("BASE_URL").rstrip("/"),
        auth_url=_wajib("AUTH_URL"),
        login_path=os.getenv("LOGIN_PATH", "/"),
        success_path=os.getenv("SUCCESS_PATH", "/notification"),
        email=_wajib("APP_EMAIL"),
        password=_wajib("APP_PASSWORD"),
        bypass_id=_wajib("RECAPTCHA_BYPASS_ID"),
        recaptcha=_wajib("RECAPTCHA_TOKEN")
    )