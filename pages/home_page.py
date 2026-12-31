from playwright.sync_api import Page, expect
from settings import BASE_URL

URL = f"{BASE_URL}/"

class HomePage:
    URL = "https://practicesoftwaretesting.com/"

    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator("[data-test='search-query']")
        self.search_btn = page.locator("[data-test='search-submit']")
        self.search_term = page.locator("[data-test='search-term']")
        self.sort_dropdown = page.locator("[data-test='sort']")
        self.product_cards = page.locator("a.card")
        self.product_names = page.locator("a.card [data-test='product-name']")
        self.product_prices = page.locator("a.card [data-test='product-price']")
        self.no_results = page.locator("[data-test='no-results']")
        self.add_to_cart_btn = page.locator("[data-test='add-to-cart']")
        self.cart_count = page.locator("[data-test='cart-quantity']")

    def open(self):
        self.page.goto(self.URL)
        expect(self.product_cards.first).to_be_visible()

    def search(self, term: str):
        self.search_input.fill(term)
        self.search_btn.click()
        expect(self.page.locator("[data-test='search_completed']")).to_be_visible()
        expect(self.search_term).to_have_text(term)

    def filter_by_category(self, category: str):
        self.page.get_by_label(category, exact=True).check()
        expect(self.page.locator("[data-test='filter_completed']")).to_be_visible()

    def sort_by(self, option_label: str):
        self.sort_dropdown.select_option(label=option_label)
        expect(self.page.locator("[data-test='sorting_completed']")).to_be_visible()

    def get_product_names(self):
        return [name.strip() for name in self.product_names.all_inner_texts()]

    def get_product_prices(self):
        return [float(p.replace("$", "").strip()) for p in self.product_prices.all_inner_texts()]

    def open_product(self, name: str):
        self.product_cards.filter(
            has=self.page.get_by_role("heading", name=name, exact=True)
        ).click()

    def add_product_to_cart(self, name: str, expected_cart_count: int):
        self.open()
        self.search(name)
        self.open_product(name)
        self.add_to_cart_btn.click()
        expect(self.cart_count).to_have_text(str(expected_cart_count))