import pytest
from playwright.sync_api import expect

from config import settings
from pages.dashboard_page import DashboardPage
from utils.helpers import url_contains

pytestmark = pytest.mark.auth


@pytest.mark.smoke
def test_login_page_renders(login_page):
    expect(login_page.page).to_have_title("OrangeHRM")
    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.password_input).to_have_attribute("type", "password")
    expect(login_page.forgot_password_link).to_be_visible()


@pytest.mark.smoke
def test_valid_login_redirects_to_dashboard(login_page):
    login_page.login(settings.USERNAME, settings.PASSWORD)
    DashboardPage(login_page.page).expect_loaded()


@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password",
    [
        pytest.param("Admin", "wrong-password", id="valid-user-wrong-password"),
        pytest.param("not-a-user", "admin123", id="unknown-user-valid-password"),
        pytest.param("not-a-user", "wrong-password", id="both-wrong"),
        pytest.param("admin", "ADMIN123", id="wrong-case-password"),
    ],
)
def test_invalid_credentials_show_error(login_page, username, password):
    login_page.login(username, password)
    login_page.expect_invalid_credentials()
    expect(login_page.page).to_have_url(url_contains("/auth/login"))


@pytest.mark.regression
@pytest.mark.negative
def test_empty_form_shows_required_errors(login_page):
    login_page.login_button.click()
    login_page.expect_required_errors(2)


@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize("missing", ["username", "password"])
def test_single_empty_field_shows_one_required_error(login_page, missing):
    if missing == "username":
        login_page.password_input.fill(settings.PASSWORD)
    else:
        login_page.username_input.fill(settings.USERNAME)
    login_page.login_button.click()
    login_page.expect_required_errors(1)


@pytest.mark.regression
@pytest.mark.negative
def test_sql_injection_payload_is_rejected(login_page):
    login_page.login("' OR '1'='1' --", "' OR '1'='1' --")
    login_page.expect_invalid_credentials()


@pytest.mark.regression
def test_forgot_password_navigates_to_reset_page(login_page):
    login_page.forgot_password_link.click()
    expect(login_page.page).to_have_url(url_contains("/auth/requestPasswordResetCode"))
    expect(login_page.page.get_by_role("heading", name="Reset Password")).to_be_visible()


@pytest.mark.smoke
def test_logout_returns_to_login(fresh_session_dashboard):
    dashboard = fresh_session_dashboard
    dashboard.logout()
    expect(dashboard.page.get_by_role("button", name="Login")).to_be_visible()


@pytest.mark.regression
def test_session_ends_after_logout(fresh_session_dashboard):
    dashboard = fresh_session_dashboard
    dashboard.logout()
    dashboard.page.goto("/web/index.php/dashboard/index")
    expect(dashboard.page).to_have_url(url_contains("/auth/login"))


@pytest.mark.regression
def test_protected_page_redirects_anonymous_user_to_login(page):
    page.goto("/web/index.php/pim/viewEmployeeList")
    expect(page).to_have_url(url_contains("/auth/login"))
