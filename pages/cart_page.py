from pages.base_page import BasePage
class CartPage(BasePage):
    ITEMS = '[data-test="inventory-item"]'
    NAMES = '[data-test="inventory-item-name"]'
    CHECKOUT = '[data-test="checkout"]'
    def names(self) -> list[str]:
        return self._page.locator(self.NAMES).all_inner_texts()
    def remove(self, name: str):
        item = self._page.locator(self.ITEMS).filter(has=self._page.locator(self.NAMES, has_text=name))
        item.locator('button[data-test^="remove"]').click()
    def checkout(self):
        self.click(self.CHECKOUT)
