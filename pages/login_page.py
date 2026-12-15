from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/auth/login"

    def __init__(self, page) -> None:
        super().__init__(page)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.forgot_password_link = page.get_by_text("Forgot your password?")
        self.alert = page.get_by_role("alert")
        self.field_errors = page.locator(".oxd-input-field-error-message")

    def open(self) -> "LoginPage":
        self.page.goto(f"/web/index.php{self.path}")
        expect(self.login_button).to_be_visible()
        return self

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def expect_invalid_credentials(self) -> None:
        expect(self.alert).to_have_text("Invalid credentials")

    def expect_required_errors(self, count: int) -> None:
        expect(self.field_errors).to_have_count(count)
        for err in self.field_errors.all():
            expect(err).to_have_text("Required")
