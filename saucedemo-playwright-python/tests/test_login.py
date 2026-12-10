import time

import pytest
from playwright.sync_api import expect

LOGIN_URL = "https://www.saucedemo.com/"
INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
NO_MATCH = "Epic sadface: Username and password do not match any user in this service"
NOT_LOGGED_IN = "Epic sadface: You can only access '/inventory.html' when you are logged in."


def test_login_001_valid_credentials(login_as):
    page = login_as("standard_user")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_login_002_invalid_password(login_as):
    page = login_as("standard_user", "secret")
    expect(page.locator("[data-test='error']")).to_have_text(NO_MATCH)


def test_login_003_invalid_username(login_as):
    page = login_as("standard", "secret_sauce")
    expect(page.locator("[data-test='error']")).to_have_text(NO_MATCH)


def test_login_004_empty_username(login_as):
    page = login_as("", "secret_sauce")
    expect(page.locator("[data-test='error']")).to_have_text("Epic sadface: Username is required")


def test_login_005_empty_password(login_as):
    page = login_as("standard_user", "")
    expect(page.locator("[data-test='error']")).to_have_text("Epic sadface: Password is required")


def test_login_006_empty_username_and_password(login_as):
    page = login_as("", "")
    expect(page.locator("[data-test='error']")).to_have_text("Epic sadface: Username is required")


def test_login_007_locked_out_user(login_as):
    page = login_as("locked_out_user")
    expect(page.locator("[data-test='error']")).to_have_text("Epic sadface: Sorry, this user has been locked out.")


def test_login_008_logout_after_login(login_as):
    page = login_as("standard_user")
    page.click("[id='react-burger-menu-btn']")
    page.click("[id='logout_sidebar_link']")
    expect(page).to_have_url("https://www.saucedemo.com/")


def test_login_009_problem_user(login_as):
    page = login_as("problem_user")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_login_010_login_with_enter_key(page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard_user")
    page.fill("[data-test='password']", "secret_sauce")
    page.press("[data-test='password']", "Enter")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


@pytest.mark.parametrize(
    "username, password",
    [
        ("STANDARD_USER", "secret_sauce"),      # LOGIN-011
        ("standard_user", "SECRET_SAUCE"),      # LOGIN-012
        (" standard_user", "secret_sauce"),     # LOGIN-013
        ("a" * 256, "secret_sauce"),            # LOGIN-014
        ("' OR 1=1 --", "secret_sauce"),        # LOGIN-015
        ("locked_out_user", "wrong_password"),  # LOGIN-026
    ],
    ids=["LOGIN-011", "LOGIN-012", "LOGIN-013", "LOGIN-014", "LOGIN-015", "LOGIN-026"],
)


def test_login_rejected_with_invalid_credentials(login_as, page, username, password):
    login_as(username, password)
    expect(page.locator("[data-test='error']")).to_have_text(NO_MATCH)
    expect(page).to_have_url(LOGIN_URL)
    expect(page.locator("[data-test='login-button']")).to_be_visible()


def test_login_016_script_tag_in_username(login_as, page):
    dialogs = []

    def on_dialog(dialog):
        dialogs.append(dialog.message)
        dialog.dismiss()

    page.on("dialog", on_dialog)
    login_as("<script>alert(1)</script>", "secret_sauce")
    expect(page.locator("[data-test='error']")).to_have_text(NO_MATCH)
    assert dialogs == []


def test_login_017_password_is_masked(page):
    page.goto(LOGIN_URL)
    page.fill("[data-test='password']", "secret_sauce")
    expect(page.locator("[data-test='password']")).to_have_attribute("type", "password")


def test_login_018_close_error_message(login_as):
    page = login_as("", "")
    expect(page.locator("[data-test='error']")).to_be_visible()
    page.click("[data-test='error-button']")
    expect(page.locator("[data-test='error']")).to_have_count(0)
    expect(page).to_have_url(LOGIN_URL)


def test_login_019_login_after_failed_attempt(login_as):
    page = login_as("standard_user", "secret")
    expect(page.locator("[data-test='error']")).to_be_visible()
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator("[data-test='error']")).to_have_count(0)


def test_login_020_direct_url_without_login(page):
    page.goto(INVENTORY_URL)
    expect(page).to_have_url(LOGIN_URL)
    expect(page.locator("[data-test='error']")).to_have_text(NOT_LOGGED_IN)


def test_login_021_back_button_after_logout(login_as):
    page = login_as("standard_user")
    page.click("[id='react-burger-menu-btn']")
    page.click("[id='logout_sidebar_link']")
    page.go_back()
    expect(page).to_have_url(LOGIN_URL)
    expect(page.locator("[data-test='error']")).to_have_text(NOT_LOGGED_IN)


def test_login_022_session_after_refresh(login_as):
    page = login_as("standard_user")
    expect(page).to_have_url(INVENTORY_URL)
    page.reload()
    expect(page).to_have_url(INVENTORY_URL)


def test_login_023_error_user(login_as):
    page = login_as("error_user")
    expect(page).to_have_url(INVENTORY_URL)


def test_login_024_visual_user(login_as):
    page = login_as("visual_user")
    expect(page).to_have_url(INVENTORY_URL)


def test_login_025_performance_glitch_user(login_as):
    start = time.perf_counter()
    page = login_as("performance_glitch_user")
    expect(page.locator("[data-test='inventory-list']")).to_be_visible(timeout=15000)
    print(f"Login took {time.perf_counter() - start:.1f} s")


def test_login_027_login_page_elements(page):
    page.goto(LOGIN_URL)
    expect(page.locator(".login_logo")).to_have_text("Swag Labs")
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("Password")).to_be_visible()
    expect(page.locator("[data-test='login-button']")).to_be_visible()
    expect(page.get_by_text("Accepted usernames are:")).to_be_visible()
    expect(page.get_by_text("Password for all users:")).to_be_visible()