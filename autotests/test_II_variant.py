import os
import re
from playwright.sync_api import Page, expect

USER = os.getenv("SAUCE_USER", "standard_user")
PASSWORD = "secret_sauce"


def login(page: Page, user: str = USER, password: str = PASSWORD) -> None:
    page.goto("/")
    page.get_by_test_id("username").fill(user)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()


def test_remove_item_from_cart_hides_badge(page: Page):
    login(page)
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    badge = page.locator(".shopping_cart_badge")
    expect(badge).to_have_text("1", timeout=5000)

    page.get_by_test_id("remove-sauce-labs-backpack").click()

    expect(badge, "Лічильник кошика має зникнути після видалення товару").to_have_count(0)


def test_logout_returns_to_login_page(page: Page):
    login(page)
    page.get_by_role("button", name="Open Menu").click()
    page.get_by_test_id("logout-sidebar-link").click()

    expect(page, "Після виходу має відкритися сторінка входу").to_have_url(re.compile(r"saucedemo\.com/?$"))
    expect(page.get_by_test_id("login-button"), "Кнопка Login має бути видимою").to_be_visible()