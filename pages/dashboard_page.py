from playwright.sync_api import expect

from pages.base_page import BasePage
from utils.helpers import url_contains


class DashboardPage(BasePage):
    path = "/dashboard/index"

    MAIN_MENU = ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info",
                 "Performance", "Dashboard", "Directory", "Maintenance", "Claim", "Buzz"]

    def __init__(self, page) -> None:
        super().__init__(page)
        self.user_dropdown = page.locator(".oxd-userdropdown-tab")
        self.user_name = page.locator(".oxd-userdropdown-name")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(url_contains(self.path))
        self.expect_heading("Dashboard")

    def open_user_menu(self) -> None:
        self.user_dropdown.click()

    def logout(self) -> None:
        self.open_user_menu()
        self.page.get_by_role("menuitem", name="Logout").click()
        expect(self.page).to_have_url(url_contains("/auth/login"))
