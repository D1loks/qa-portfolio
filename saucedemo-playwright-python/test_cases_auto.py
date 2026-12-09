import re
from playwright.sync_api import Page, expect
from time import sleep


def test_with_valid_credentials(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard_user")
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_with_invalid_password(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard_user")
    page.fill("[data-test='password']", "secret")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Username and password do not match any user in this service")


def test_with_invalid_username(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard")
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Username and password do not match any user in this service")


def test_login_with_empty_username_field(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "")
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Username is required")


def test_login_with_empty_password_field(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard_user")
    page.fill("[data-test='password']", "")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Password is required")


def test_login_with_empty_username_and_password_field(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "")
    page.fill("[data-test='password']", "")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Username is required")


def test_login_with_locked_credentials(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "locked_out_user")
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Sorry, this user has been locked out.")


def test_log_out(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("[data-test='username']", "standard_user")
    page.fill("[data-test='password']", "secret_sauce")
    page.click("[data-test='login-button']")
    page.click("[id='react-burger-menu-btn']")
    page.click("[id='logout_sidebar_link']")
    expect(page).to_have_url("https://www.saucedemo.com/")

