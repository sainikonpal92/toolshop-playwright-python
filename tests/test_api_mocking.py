from playwright.sync_api import Page, expect
from settings import BASE_URL

def test_server_error_handling(page: Page):
    # Intercept the products API and fake a 500 Internal Server Error
    page.route(
        "**/products*",
        lambda route: route.fulfill(status=500, body="Server Error"),
    )

    # Open the home page and wait for the faked response to arrive
    with page.expect_response("**/products*") as response_info:
                page.goto(f"{BASE_URL}/")
    assert response_info.value.status == 500

    # Real product cards are links (a.card); none should appear when the API fails
    expect(page.locator("a.card")).to_have_count(0)