import pytest
import allure
import uuid

# from utils.api import register_user  # pyright: ignore[reportMissingImports]
from playwright.sync_api import expect

expect.set_options(timeout=10_000)

from api.auth_api import register_user

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG
            )

@pytest.fixture
def registered_user(playwright):
    """Creates a brand-new user through the API and returns the login details."""
    email = f"qa.{uuid.uuid4().hex[:12]}@example.com"
    password = f"Qa!{uuid.uuid4().hex[:10]}Z9"
    request = playwright.request.new_context()
    register_user(request, email, password)
    request.dispose()
    return {"email": email, "password": password}