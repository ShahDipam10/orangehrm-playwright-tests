"""Global fixtures. pytest-playwright supplies `page`, `context`, `browser`.

Tests marked `@pytest.mark.authenticated` start already logged in as Admin (the session
is created once per worker and reused), so they keep trace/video/screenshot-on-failure.
Everything else starts anonymous.
"""
import pytest
from playwright.sync_api import expect

from config import settings
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

VIEWPORT = {"width": 1440, "height": 900}

expect.set_options(timeout=settings.EXPECT_TIMEOUT_MS)


@pytest.fixture(scope="session")
def admin_storage_state(browser, pytestconfig) -> str:
    """Log in once per worker and persist cookies for reuse."""
    settings.AUTH_STATE_FILE.parent.mkdir(exist_ok=True)
    context = browser.new_context(base_url=pytestconfig.getini("base_url"), viewport=VIEWPORT)
    page = context.new_page()
    LoginPage(page).open().login(settings.USERNAME, settings.PASSWORD)
    DashboardPage(page).expect_loaded()
    context.storage_state(path=str(settings.AUTH_STATE_FILE))
    context.close()
    return str(settings.AUTH_STATE_FILE)


@pytest.fixture
def browser_context_args(browser_context_args, request):
    args = {**browser_context_args, "viewport": VIEWPORT, "locale": "en-US"}
    if request.node.get_closest_marker("authenticated"):
        args["storage_state"] = request.getfixturevalue("admin_storage_state")
    return args


@pytest.fixture(autouse=True)
def _default_timeouts(page):
    page.set_default_timeout(settings.ACTION_TIMEOUT_MS)
    page.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT_MS)


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def dashboard(page) -> DashboardPage:
    dash = DashboardPage(page)
    dash.open()
    return dash


@pytest.fixture
def fresh_session_dashboard(page) -> DashboardPage:
    """Log in through the UI with a brand-new session.

    Use this for tests that destroy the session (e.g. logout). The server invalidates the
    session on logout, so such tests must never share the cached `admin_storage_state`.
    """
    LoginPage(page).open().login(settings.USERNAME, settings.PASSWORD)
    dash = DashboardPage(page)
    dash.expect_loaded()
    return dash
