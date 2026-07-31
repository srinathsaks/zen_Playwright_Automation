from playwright.sync_api import TimeoutError


class DashboardPage:

    def __init__(self, page):
        self.page = page

        # Update selectors for your portal
        self.profile = "text=Profile"
        self.logout = "text=Logout"

    def logout_user(self):

        try:

            self.page.wait_for_selector(self.profile, timeout=10000)

            self.page.click(self.profile)

            self.page.click(self.logout)

        except TimeoutError:
            raise Exception("Logout button not found.")