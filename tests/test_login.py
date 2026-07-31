import os

from dotenv import load_dotenv

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

load_dotenv()


# ==================================
# Positive Login
# ==================================

def test_successful_login(page):

    login = LoginPage(page)

    login.open()

    login.login(

        os.getenv("ZEN_USERNAME"),

        os.getenv("ZEN_PASSWORD")

    )

    page.wait_for_timeout(3000)

    assert "login" not in page.url.lower()


# ==================================
# Negative Login
# ==================================

def test_unsuccessful_login(page):

    login = LoginPage(page)

    login.open()

    login.login("wronguser", "wrongpassword")

    page.wait_for_timeout(3000)

    assert "login" in page.url.lower() or "sign" in page.url.lower()


# ==================================
# Validate Username Box
# ==================================

def test_username_box(page):

    login = LoginPage(page)

    login.open()

    assert login.username_visible()


# ==================================
# Validate Password Box
# ==================================

def test_password_box(page):

    login = LoginPage(page)

    login.open()

    assert login.password_visible()


# ==================================
# Validate Submit Button
# ==================================

def test_submit_button(page):

    login = LoginPage(page)

    login.open()

    assert login.submit_enabled()


# ==================================
# Logout Test
# ==================================

def test_logout(page):

    login = LoginPage(page)

    dashboard = DashboardPage(page)

    login.open()

    login.login(

        os.getenv("ZEN_USERNAME"),

        os.getenv("ZEN_PASSWORD")

    )

    page.wait_for_timeout(3000)

    dashboard.logout_user()

    assert "login" in page.url.lower() or "sign" in page.url.lower()
    