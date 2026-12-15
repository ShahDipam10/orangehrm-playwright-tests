"""Shared behaviour for every page object."""
from playwright.sync_api import Locator, Page, expect


class BasePage:
    path = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.spinner = page.locator(".oxd-loading-spinner")
        self.toast = page.locator(".oxd-toast")
        self.heading = page.locator(".oxd-topbar-header-breadcrumb h6")

    def open(self) -> None:
        self.page.goto(f"/web/index.php{self.path}")
        self.wait_until_loaded()

    def wait_until_loaded(self) -> None:
        """OrangeHRM shows a spinner during XHRs; wait for it to disappear."""
        self.page.wait_for_load_state("domcontentloaded")
        expect(self.spinner).to_have_count(0)

    def menu_item(self, name: str) -> Locator:
        return self.page.get_by_role("link", name=name, exact=True)

    def go_to_menu(self, name: str) -> None:
        self.menu_item(name).click()
        self.wait_until_loaded()

    def expect_heading(self, text: str) -> None:
        expect(self.heading.first).to_contain_text(text)
