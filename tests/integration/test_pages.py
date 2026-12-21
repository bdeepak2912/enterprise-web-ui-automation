"""
These tests import the framework's actual Page Objects (the same classes
features/environment.py wires up for the Behave suite) and drive them
against the local mock site with a real Chromium instance. They mirror the
scenarios in features/*.feature one-for-one, so a regression in BasePage,
LoginPage, ProductsPage, CartPage or CheckoutPage is caught here without
needing network access to the real SauceDemo site.
"""
from decimal import Decimal

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def _login(page, mock_server, username="standard_user", password="secret_sauce"):
    page.goto(f"{mock_server}/login.html")
    LoginPage(page).login(username, password)


# ---------------------------------------------------------------- login ---
def test_valid_login_reaches_inventory(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    assert page.url.endswith("/inventory.html")


def test_invalid_login_shows_error(page, mock_server):
    _login(page, mock_server, "unknown_user", "wrong_password")
    login_page = LoginPage(page)
    assert login_page.has_error()
    assert "Username and password do not match" in login_page.error_text()


def test_empty_username_shows_error(page, mock_server):
    _login(page, mock_server, "", "")
    assert "Username is required" in LoginPage(page).error_text()


def test_empty_password_shows_error(page, mock_server):
    _login(page, mock_server, "standard_user", "")
    assert "Password is required" in LoginPage(page).error_text()


# ------------------------------------------------------------- products ---
def test_products_are_displayed(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    names = products.names()
    assert len(names) == 4
    assert all(name.strip() for name in names)


def test_product_names_and_prices_are_valid(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    names, prices = products.names(), products.prices()
    assert len(names) == len(prices) > 0
    assert all(price > 0 for price in prices)


def test_sort_price_low_to_high(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.sort("lohi")
    values = products.prices()
    assert values == sorted(values)


def test_sort_price_high_to_low(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.sort("hilo")
    values = products.prices()
    assert values == sorted(values, reverse=True)


def test_sort_name_a_to_z(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.sort("az")
    values = products.names()
    assert values == sorted(values, key=str.casefold)


def test_sort_name_z_to_a(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.sort("za")
    values = products.names()
    assert values == sorted(values, key=str.casefold, reverse=True)


# ------------------------------------------------------------------ cart ---
def test_add_single_product_to_cart(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.add("Sauce Labs Backpack")
    products.open_cart()
    cart = CartPage(page)
    assert "Sauce Labs Backpack" in cart.names()


def test_add_multiple_products_to_cart(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.add("Sauce Labs Backpack")
    products.add("Sauce Labs Bike Light")
    products.open_cart()
    cart = CartPage(page)
    assert len(cart.names()) == 2


def test_remove_product_from_cart(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.add("Sauce Labs Backpack")
    products.open_cart()
    cart = CartPage(page)
    cart.remove("Sauce Labs Backpack")
    assert "Sauce Labs Backpack" not in cart.names()


def test_cart_badge_count(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    assert products.cart_count() == 0
    products.add("Sauce Labs Backpack")
    products.add("Sauce Labs Bike Light")
    assert products.cart_count() == 2


# -------------------------------------------------------------- checkout ---
def _reach_checkout_step_one(page, mock_server):
    _login(page, mock_server)
    products = ProductsPage(page)
    products.wait_until_loaded()
    products.add("Sauce Labs Backpack")
    products.open_cart()
    CartPage(page).checkout()


def test_checkout_requires_first_name(page, mock_server):
    _reach_checkout_step_one(page, mock_server)
    checkout = CheckoutPage(page)
    checkout.enter_details("", "Kumar", "600001")
    assert "First Name is required" in checkout.error_text()


def test_checkout_requires_last_name(page, mock_server):
    _reach_checkout_step_one(page, mock_server)
    checkout = CheckoutPage(page)
    checkout.enter_details("Deepak", "", "600001")
    assert "Last Name is required" in checkout.error_text()


def test_checkout_requires_postal_code(page, mock_server):
    _reach_checkout_step_one(page, mock_server)
    checkout = CheckoutPage(page)
    checkout.enter_details("Deepak", "Kumar", "")
    assert "Postal Code is required" in checkout.error_text()


def test_checkout_summary_matches_subtotal(page, mock_server):
    _reach_checkout_step_one(page, mock_server)
    checkout = CheckoutPage(page)
    checkout.enter_details("Deepak", "Kumar", "600001")
    assert "Sauce Labs Backpack" in checkout.summary_names()
    assert checkout.subtotal() == sum(checkout.summary_prices())
    assert checkout.subtotal() == Decimal("29.99")


def test_completes_checkout_with_confirmation(page, mock_server):
    _reach_checkout_step_one(page, mock_server)
    checkout = CheckoutPage(page)
    checkout.enter_details("Deepak", "Kumar", "600001")
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"
