import json
from pathlib import Path
from settings import BASE_URL
import pytest

def open(self):
        self.page.goto(f"{BASE_URL}/auth/login")
        
from pages.login_page import LoginPage

DATA = json.loads(
    (Path(__file__).parent.parent / "data" / "test_data.json").read_text(encoding="utf-8")
)
INVALID_CASES = DATA["invalid_login_cases"]


@pytest.mark.smoke
def test_invalid_login_shows_error(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("wrong@example.com", "WrongPass123")
    login_page.expect_error_visible()


@pytest.mark.smoke
def test_valid_login_opens_account_page(page, registered_user):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(registered_user["email"], registered_user["password"])
    login_page.expect_logged_in()


@pytest.mark.regression
def test_wrong_password_for_real_user(page, registered_user):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(registered_user["email"], "WrongPass123!")
    login_page.expect_error_text("Invalid email or password")


@pytest.mark.regression
@pytest.mark.parametrize("case", INVALID_CASES, ids=[c["id"] for c in INVALID_CASES])
def test_login_field_validation(page, case):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(case["email"], case["password"])
    login_page.expect_field_error(case["error_field"], case["message"])