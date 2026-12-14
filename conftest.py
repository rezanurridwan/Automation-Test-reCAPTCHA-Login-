import pytest
from playwright.sync_api import sync_playwright

from config.settings import load_settings
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings():
    return load_settings()