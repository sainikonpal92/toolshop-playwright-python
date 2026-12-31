import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

DATA = json.loads(
    (Path(__file__).parent.parent / "data" / "test_data.json").read_text(encoding="utf-8")
)
SEARCH = DATA["search"]


@pytest.mark.smoke
def test_search_shows_matching_products(page):
    home = HomePage(page)
    home.open()
    home.search(SEARCH["term"])
    names = home.get_product_names()
    assert len(names) > 0, "Search returned no products"
    for name in names:
        assert SEARCH["term"].lower() in name.lower(), f"Unexpected product: {name}"


@pytest.mark.regression
def test_search_with_no_match_shows_message(page):
    home = HomePage(page)
    home.open()
    home.search(SEARCH["no_results_term"])
    expect(home.no_results).to_have_text("There are no products found.")


@pytest.mark.regression
def test_filter_by_category(page):
    home = HomePage(page)
    home.open()
    home.filter_by_category(SEARCH["category"])
    names = home.get_product_names()
    assert len(names) > 0, "Filter returned no products"
    for name in names:
        assert SEARCH["category"].lower() in name.lower(), f"Unexpected product: {name}"


@pytest.mark.regression
def test_sort_by_price_low_to_high(page):
    home = HomePage(page)
    home.open()
    home.sort_by("Price (Low - High)")
    prices = home.get_product_prices()
    assert len(prices) > 1, "Not enough products to check sorting"
    assert prices == sorted(prices), f"Prices are not in ascending order: {prices}"