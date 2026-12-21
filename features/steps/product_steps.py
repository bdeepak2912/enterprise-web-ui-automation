from behave import given, when, then
from utils.data import DataReader
@given('I am logged in as a standard user')
def logged_in(context):
    username, password = DataReader.credentials()
    context.login_page.login(username, password)
    context.products_page.wait_until_loaded()
@then('products should be displayed')
def displayed(context):
    assert len(context.products_page.names()) > 0
@then('product names and prices should be valid')
def valid_products(context):
    names, prices = context.products_page.names(), context.products_page.prices()
    assert len(names) == len(prices) and len(names) > 0
    assert all(name.strip() for name in names)
    assert all(price > 0 for price in prices)
@when('I sort products by "{option}"')
def sort_products(context, option):
    context.products_page.sort(option)
@then('products should be sorted by "{option}"')
def sorted_products(context, option):
    if option in ("lohi", "hilo"):
        values = context.products_page.prices()
        assert values == sorted(values, reverse=option == "hilo")
    else:
        values = context.products_page.names()
        assert values == sorted(values, key=str.casefold, reverse=option == "za")
