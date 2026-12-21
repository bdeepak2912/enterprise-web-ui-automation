from behave import when, then
@when('I add product "{name}" to the cart')
def add_product(context, name):
    context.products_page.add(name)
    context.logger.info("Added product: %s", name)
@when('I remove product "{name}" from the products page')
def remove_product(context, name):
    context.products_page.remove(name)
@when('I open the shopping cart')
def open_cart(context):
    context.products_page.open_cart()
@when('I remove product "{name}" from the cart')
def remove_from_cart(context, name):
    context.cart_page.remove(name)
@then('the cart should contain "{name}"')
def contains_product(context, name):
    assert name in context.cart_page.names()
@then('the cart should not contain "{name}"')
def not_contains_product(context, name):
    assert name not in context.cart_page.names()
@then('the cart should contain {count:d} items')
def cart_items(context, count):
    assert len(context.cart_page.names()) == count
@then('the cart badge should show {count:d}')
def badge_count(context, count):
    assert context.products_page.cart_count() == count
