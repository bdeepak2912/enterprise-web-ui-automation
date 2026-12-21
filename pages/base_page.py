from abc import ABC
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
class BasePage(ABC):
    def __init__(self, page: Page):
        self._page = page
    def click(self, selector: str):
        try:
            self._page.locator(selector).click()
        except PlaywrightTimeoutError as exc:
            raise RuntimeError(f"Element unavailable for click: {selector}") from exc
    def fill(self, selector: str, value: str):
        try:
            self._page.locator(selector).fill(value)
        except PlaywrightTimeoutError as exc:
            raise RuntimeError(f"Element unavailable for input: {selector}") from exc
    def text(self, selector: str) -> str:
        return self._page.locator(selector).inner_text()
    def visible(self, selector: str) -> bool:
        return self._page.locator(selector).is_visible()
