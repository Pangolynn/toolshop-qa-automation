from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://practicesoftwaretesting.com/auth/login"
        self.email_input = page.locator("[data-test='email']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-submit']")
        self.error_alert = page.locator("[data-test='login-error']")

    def navigate(self):
        self.page.goto(self.url, wait_until="networkidle")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_error_visible(self):
        expect(self.error_alert).to_be_visible()

