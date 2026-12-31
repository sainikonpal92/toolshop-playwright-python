import re

from playwright.sync_api import Page, expect
from settings import BASE_URL

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = page.get_by_placeholder("Your email")
        self.password_input = page.get_by_placeholder("Your password")
        self.login_btn = page.get_by_role("button", name="Login")
        self.error_msg = page.locator("[data-test='login-error']")
        self.account_title = page.locator("[data-test='page-title']")

    def open(self):
        self.page.goto(f"{BASE_URL}/auth/login")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_btn.click()

    def expect_error_visible(self):
        expect(self.error_msg).to_be_visible()

    def expect_error_text(self, text: str):
        expect(self.error_msg).to_contain_text(text)

    def expect_field_error(self, field: str, text: str):
        expect(self.page.locator(f"[data-test='{field}']")).to_contain_text(text)

    def expect_logged_in(self):
        expect(self.page).to_have_url(re.compile(r"/account$"))
        expect(self.account_title).to_have_text("My account")