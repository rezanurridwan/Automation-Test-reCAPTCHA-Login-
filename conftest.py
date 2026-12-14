import pytest
from playwright.sync_api import sync_playwright

from config.settings import load_settings
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings():
    return load_settings()

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context(viewport={"width": 1280, "height": 720})
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def login_page(page, settings):
    return LoginPage(page, settings)