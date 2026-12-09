from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://practicesoftwaretesting.com/auth/login"
        self.email_input = page.get_by_placeholder("Your email")
        self.password_input = page.get_by_placeholder("Your password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_alert = page.locator("[data-test='login-error']")

    def navigate(self):
        self.page.goto(self.url)

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_error_visible(self):
        expect(self.error_alert).to_be_visible()

