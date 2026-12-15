import pytest
from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage
from utils.helpers import url_contains

pytestmark = [pytest.mark.dashboard, pytest.mark.authenticated]


@pytest.mark.smoke
def test_dashboard_loads_for_admin(dashboard):
    dashboard.expect_loaded()
    expect(dashboard.user_name).not_to_be_empty()


@pytest.mark.smoke
def test_main_menu_contains_all_modules(dashboard):
    for item in DashboardPage.MAIN_MENU:
        expect(dashboard.menu_item(item)).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(
    "menu, url_part, heading",
    [
        ("Admin", "/admin/viewSystemUsers", "Admin"),
        ("PIM", "/pim/viewEmployeeList", "PIM"),
        ("Leave", "/leave/viewLeaveList", "Leave"),
        ("Time", "/time/viewEmployeeTimesheet", "Time"),
        ("Recruitment", "/recruitment/viewCandidates", "Recruitment"),
        ("My Info", "/pim/viewPersonalDetails", "PIM"),
        ("Performance", "/performance/searchEvaluatePerformanceReview", "Performance"),
        ("Directory", "/directory/viewDirectory", "Directory"),
        ("Claim", "/claim/viewAssignClaim", "Claim"),
        ("Buzz", "/buzz/viewBuzz", "Buzz"),
    ],
)
def test_menu_navigation(dashboard, menu, url_part, heading):
    dashboard.go_to_menu(menu)
    expect(dashboard.page).to_have_url(url_contains(url_part))
    dashboard.expect_heading(heading)


@pytest.mark.regression
def test_user_dropdown_options(dashboard):
    dashboard.open_user_menu()
    for option in ["About", "Support", "Change Password", "Logout"]:
        expect(dashboard.page.get_by_role("menuitem", name=option)).to_be_visible()
