import json
from pathlib import Path

import pytest

from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.login_page import LoginPage

DATA = json.loads(
    (Path(__file__).parent.parent / "data" / "test_data.json").read_text(encoding="utf-8")
)
CHECKOUT = DATA["checkout"]
FIRST = CHECKOUT["first_product"]
SECOND = CHECKOUT["second_product"]


@pytest.mark.regression
def test_cart_totals_update_with_quantity(page):
    home = HomePage(page)
    checkout = CheckoutPage(page)

    home.add_product_to_cart(FIRST, expected_cart_count=1)
    home.add_product_to_cart(SECOND, expected_cart_count=2)
    checkout.open_cart()

    first_price = checkout.unit_price(FIRST)
    second_price = checkout.unit_price(SECOND)

    checkout.set_quantity(SECOND, 2)

    checkout.expect_line_total(FIRST, first_price)
    checkout.expect_line_total(SECOND, round(second_price * 2, 2))
    checkout.expect_cart_total(round(first_price + second_price * 2, 2))


@pytest.mark.smoke
def test_full_checkout_journey(page, registered_user):
    login_page = LoginPage(page)
    home = HomePage(page)
    checkout = CheckoutPage(page)

    # Log in with a fresh user created through the API
    login_page.open()
    login_page.login(registered_user["email"], registered_user["password"])
    login_page.expect_logged_in()

    # Add two tools and check the cart
    home.add_product_to_cart(FIRST, expected_cart_count=1)
    home.add_product_to_cart(SECOND, expected_cart_count=2)
    checkout.open_cart()
    total = checkout.unit_price(FIRST) + checkout.unit_price(SECOND)
    checkout.expect_cart_total(round(total, 2))

    # Go through sign-in, address and payment steps
    checkout.proceed_from_cart()
    checkout.proceed_from_signin()
    checkout.fill_billing_address(CHECKOUT["address"])
    checkout.pay_with(CHECKOUT["payment_method"])

    checkout.expect_order_confirmed()