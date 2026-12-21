from pages.base_page import BasePage
class LoginPage(BasePage):
    USERNAME = '[data-test="username"]'
    PASSWORD = '[data-test="password"]'
    SUBMIT = '[data-test="login-button"]'
    ERROR = '[data-test="error"]'
    def login(self, username: str, password: str):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)
    def error_text(self) -> str:
        return self.text(self.ERROR)
    def has_error(self) -> bool:
        return self.visible(self.ERROR)
