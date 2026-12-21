from behave import given, when, then
from utils.data import DataReader
@given('I am on the login page')
def on_login(context):
    assert context.page.locator(context.login_page.SUBMIT).is_visible()
@when('I log in as "{role}"')
def login_role(context, role):
    username, password = DataReader.credentials(role)
    context.login_page.login(username, password)
    context.logger.info("Login attempted for role %s", role)
@when('I log in with username "{username}" and password "{password}"')
def login_custom(context, username, password):
    context.login_page.login(username, password)
@then('I should see the products page')
def products_visible(context):
    context.products_page.wait_until_loaded()
    assert context.page.url.endswith("/inventory.html")
@then('I should see login error containing "{message}"')
def error_message(context, message):
    assert message in context.login_page.error_text()
    context.logger.info("Validated login error: %s", message)
