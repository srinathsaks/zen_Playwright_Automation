import os

from dotenv import load_dotenv
from playwright.sync_api import TimeoutError

load_dotenv()


class LoginPage:

    def __init__(self, page):
        self.page = page

        self.url = os.getenv("ZEN_URL")

        # Update selectors according to your Zen portal
        self.username = "#email"
        self.password = "#password"
        self.login_btn = "button[type='submit']"

    def open(self):
        self.page.goto(self.url)

    def login(self, username, password):

        try:
            self.page.wait_for_selector(self.username, timeout=10000)

            self.page.fill(self.username, username)
            self.page.fill(self.password, password)

            self.page.click(self.login_btn)

        except TimeoutError:
            raise Exception("Login page elements not found.")

    def username_visible(self):
        return self.page.locator(self.username).is_visible()

    def password_visible(self):
        return self.page.locator(self.password).is_visible()

    def submit_enabled(self):
        return self.page.locator(self.login_btn).is_enabled()