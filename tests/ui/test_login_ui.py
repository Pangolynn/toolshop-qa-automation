from playwright.sync_api import Page
from pages.login_page import LoginPage

def test_invalid_login_shows_error_without_console_crashes(page: Page):
    """Verify invalid login shows a clear UI error and triggers zero JS page errors."""
    page_errors = []
    page.on("pageerror", lambda err: page_errors.append(err))

    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("not-a-real-user@example.com", "DefinitelyNotThePW123")

    login_page.assert_error_visible()
    assert len(page_errors) == 0, f"Unexpected JS errors: {page_errors}"
