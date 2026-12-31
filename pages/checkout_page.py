from playwright.sync_api import Page, expect


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = page.locator("[data-test='nav-cart']")
        self.cart_total = page.locator("[data-test='cart-total']")
        self.proceed_cart_btn = page.locator("[data-test='proceed-1']")
        self.proceed_signin_btn = page.locator("[data-test='proceed-2']")
        self.proceed_address_btn = page.locator("[data-test='proceed-3']")
        self.country = page.locator("[data-test='country']")
        self.postal_code = page.locator("[data-test='postal_code']")
        self.house_number = page.locator("[data-test='house_number']")
        self.street = page.locator("[data-test='street']")
        self.city = page.locator("[data-test='city']")
        self.state = page.locator("[data-test='state']")
        self.payment_method = page.locator("[data-test='payment-method']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.payment_success = page.locator("[data-test='payment-success-message']")
        self.order_confirmation = page.locator("#order-confirmation")

    # ---------- Cart ----------
    def open_cart(self):
        self.cart_link.click()
        expect(self.proceed_cart_btn).to_be_visible()

    def row(self, product_name: str):
        return self.page.locator("tbody tr").filter(has_text=product_name)

    def unit_price(self, product_name: str) -> float:
        text = self.row(product_name).locator("[data-test='product-price']").inner_text()
        return float(text.replace("$", "").strip())

    def set_quantity(self, product_name: str, quantity: int):
        box = self.row(product_name).locator("[data-test='product-quantity']")
        box.fill(str(quantity))
        box.press("Tab")

    def expect_line_total(self, product_name: str, amount: float):
        line = self.row(product_name).locator("[data-test='line-price']")
        expect(line).to_have_text(f"${amount:.2f}")

    def expect_cart_total(self, amount: float):
        expect(self.cart_total).to_have_text(f"${amount:.2f}")

    # ---------- Checkout steps ----------
    def proceed_from_cart(self):
        self.proceed_cart_btn.click()

    def proceed_from_signin(self):
        self.proceed_signin_btn.click()

    def fill_billing_address(self, address: dict):
        self.country.select_option(address["country"])
        self.postal_code.fill(address["postal_code"])
        # Typing the house number makes the site look up street, city and state.
        # Wait for that lookup: the order is rejected if they don't match.
        with self.page.expect_response("**/postcode-lookup*") as lookup_info:
            self.house_number.fill(address["house_number"])
        found = lookup_info.value.json()
        expect(self.street).to_have_value(found["street"])
        expect(self.city).to_have_value(found["city"])
        expect(self.state).to_have_value(found["state"])
        self.proceed_address_btn.click()

    def pay_with(self, method: str):
        self.payment_method.select_option(method)
        self.finish_btn.click()
        expect(self.payment_success).to_be_visible()
        self.finish_btn.click()

    def expect_order_confirmed(self):
        expect(self.order_confirmation).to_contain_text("Thanks for your order")