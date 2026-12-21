from behave import when, then
from utils.data import DataReader
@when('I proceed to checkout')
def proceed(context):
    context.cart_page.checkout()
@when('I submit checkout details from Excel row {row:d}')
def checkout_excel(context, row):
    records = DataReader.excel("checkout.xlsx", "Customers")
    assert 1 <= row <= len(records), "Excel row out of range"
    data = records[row - 1]
    context.checkout_page.enter_details(str(data["first_name"] or ""), str(data["last_name"] or ""), str(data["postal_code"] or ""))
@when('I submit checkout details "{first}", "{last}", "{postal}"')
def checkout_values(context, first, last, postal):
    context.checkout_page.enter_details(first, last, postal)
@then('I should see checkout error containing "{message}"')
def checkout_error(context, message):
    assert message in context.checkout_page.error_text()
@then('the checkout summary should contain "{name}" with matching subtotal')
def checkout_summary(context, name):
    assert name in context.checkout_page.summary_names()
    assert context.checkout_page.subtotal() == sum(context.checkout_page.summary_prices())
@when('I finish checkout')
def finish(context):
    context.checkout_page.finish()
@then('I should see the order confirmation')
def confirmed(context):
    assert context.checkout_page.confirmation() == "Thank you for your order!"
