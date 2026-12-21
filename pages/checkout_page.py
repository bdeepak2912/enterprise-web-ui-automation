from decimal import Decimal
from pages.base_page import BasePage
class CheckoutPage(BasePage):
    FIRST = '[data-test="firstName"]'
    LAST = '[data-test="lastName"]'
    POSTAL = '[data-test="postalCode"]'
    CONTINUE = '[data-test="continue"]'
    ERROR = '[data-test="error"]'
    SUMMARY_ITEMS = '[data-test="inventory-item"]'
    SUMMARY_NAMES = '[data-test="inventory-item-name"]'
    SUMMARY_PRICES = '[data-test="inventory-item-price"]'
    SUBTOTAL = '[data-test="subtotal-label"]'
    FINISH = '[data-test="finish"]'
    CONFIRMATION = '[data-test="complete-header"]'
    def enter_details(self, first: str, last: str, postal: str):
        self.fill(self.FIRST, first)
        self.fill(self.LAST, last)
        self.fill(self.POSTAL, postal)
        self.click(self.CONTINUE)
    def error_text(self) -> str:
        return self.text(self.ERROR)
    def summary_names(self) -> list[str]:
        return self._page.locator(self.SUMMARY_NAMES).all_inner_texts()
    def summary_prices(self) -> list[Decimal]:
        return [Decimal(x.replace("$", "").strip()) for x in self._page.locator(self.SUMMARY_PRICES).all_inner_texts()]
    def subtotal(self) -> Decimal:
        return Decimal(self.text(self.SUBTOTAL).split("$")[-1])
    def finish(self):
        self.click(self.FINISH)
    def confirmation(self) -> str:
        return self.text(self.CONFIRMATION)
