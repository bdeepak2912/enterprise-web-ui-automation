import re
import time
import allure
from allure_commons.types import AttachmentType
from utils.browser import BrowserManager
from utils.config import Settings
from utils.history import HistoryRepository
from utils.logging_utils import setup_logging
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def before_all(context):
    settings = Settings()
    context.logger = setup_logging()
    context.history = HistoryRepository()
    browser = context.config.userdata.get("browser", settings.get("browser", "name"))
    headless = str(context.config.userdata.get("headless", settings.get("browser", "headless"))).lower() in ("true", "1", "yes")
    context.base_url = settings.get("application", "base_url")
    context.manager = BrowserManager(browser, headless, int(settings.get("browser", "timeout_ms")))
    context.manager.start()
    context.logger.info("Browser initialized: %s; headless=%s", browser, headless)

def before_scenario(context, scenario):
    context.started = time.perf_counter()
    context.browser_context, context.page = context.manager.new_session()
    context.login_page = LoginPage(context.page)
    context.products_page = ProductsPage(context.page)
    context.cart_page = CartPage(context.page)
    context.checkout_page = CheckoutPage(context.page)
    context.logger.info("START: %s", scenario.name)
    try:
        context.page.goto(context.base_url, wait_until="domcontentloaded")
        context.page.locator(LoginPage.SUBMIT).wait_for(state="visible")
    except Exception:
        context.browser_context.close()
        raise

def after_scenario(context, scenario):
    duration = time.perf_counter() - getattr(context, "started", time.perf_counter())
    status = getattr(scenario.status, "name", str(scenario.status)).upper()
    failed = status not in ("PASSED", "SKIPPED", "UNTESTED")
    errors = [str(step.exception) for step in scenario.steps if getattr(step, "exception", None)]
    error = " | ".join(errors)
    try:
        if failed and hasattr(context, "page"):
            directory = Settings().path("screenshots")
            directory.mkdir(parents=True, exist_ok=True)
            name = re.sub(r"[^a-zA-Z0-9_-]+", "_", scenario.name)[:80]
            image = context.page.screenshot(full_page=True)
            (directory / f"{name}_{int(time.time() * 1000)}.png").write_bytes(image)
            allure.attach(image, name="Failure screenshot", attachment_type=AttachmentType.PNG)
        context.history.record(scenario.name, status, duration, error)
        context.logger.info("END: %s | %s | %.2fs | %s", scenario.name, status, duration, error)
    finally:
        if hasattr(context, "browser_context"):
            context.browser_context.close()

def after_all(context):
    if hasattr(context, "manager"):
        context.manager.stop()
