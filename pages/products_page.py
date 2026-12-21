from decimal import Decimal
from pages.base_page import BasePage
class ProductsPage(BasePage):
    ITEMS = '[data-test="inventory-item"]'
    NAMES = '[data-test="inventory-item-name"]'
    PRICES = '[data-test="inventory-item-price"]'
    SORT = '[data-test="product-sort-container"]'
    BADGE = '[data-test="shopping-cart-badge"]'
    CART = '[data-test="shopping-cart-link"]'
    def wait_until_loaded(self):
        self._page.locator(self.ITEMS).first.wait_for(state="visible")
    def names(self) -> list[str]:
        return self._page.locator(self.NAMES).all_inner_texts()
    def prices(self) -> list[Decimal]:
        return [Decimal(x.strip().replace("$", "")) for x in self._page.locator(self.PRICES).all_inner_texts()]
    def sort(self, option: str):
        self._page.locator(self.SORT).select_option(option)
    def item(self, name: str):
        return self._page.locator(self.ITEMS).filter(has=self._page.locator(self.NAMES, has_text=name))
    def add(self, name: str):
        self.item(name).locator('button[data-test^="add-to-cart"]').click()
    def remove(self, name: str):
        self.item(name).locator('button[data-test^="remove"]').click()
    def cart_count(self) -> int:
        badge = self._page.locator(self.BADGE)
        return int(badge.inner_text()) if badge.count() else 0
    def open_cart(self):
        self.click(self.CART)
