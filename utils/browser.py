from playwright.sync_api import sync_playwright
class BrowserManager:
    def __init__(self, name: str, headless: bool, timeout_ms: int):
        if name not in ("chromium", "firefox", "webkit"):
            raise ValueError(f"Unsupported browser: {name}")
        self.name, self.headless, self.timeout_ms = name, headless, timeout_ms
        self.playwright = None
        self.browser = None
    def start(self):
        try:
            self.playwright = sync_playwright().start()
            self.browser = getattr(self.playwright, self.name).launch(headless=self.headless)
        except Exception as exc:
            self.stop()
            raise RuntimeError(f"Browser initialization failed: {exc}") from exc
    def new_session(self):
        if self.browser is None:
            raise RuntimeError("Browser is not started")
        context = self.browser.new_context(viewport={"width": 1440, "height": 900})
        context.set_default_timeout(self.timeout_ms)
        context.set_default_navigation_timeout(self.timeout_ms)
        return context, context.new_page()
    def stop(self):
        try:
            if self.browser:
                self.browser.close()
        finally:
            if self.playwright:
                self.playwright.stop()
            self.browser = None
            self.playwright = None
