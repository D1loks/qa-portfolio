import pytest
from playwright.sync_api import Page

BASE_URL = "https://www.saucedemo.com"
PASSWORD = "secret_sauce"

@pytest.fixture
def login_as(page: Page):
    def _login(username: str, password: str = PASSWORD) -> Page:
        page.goto(BASE_URL)
        page.fill("[data-test='username']", username)
        page.fill("[data-test='password']", password)
        page.click("[data-test='login-button']")
        return page
    return _login