from page_objects.base_page import BasePage
from helpers.locators import Locators
from helpers.urls import Urls
import allure

class LoginPage(BasePage):
    
    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.click_element(Locators.PERSONAL_ACCOUNT_BUTTON)
        self.wait_until_url_matches(Urls.PERSONAL_ACCOUNT_URL)
        return self
    
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        self.enter_text(Locators.EMAIL_INPUT, email)
        return self
    
    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.enter_text(Locators.PASSWORD_INPUT, password)
        return self
    
    @allure.step("Нажать кнопку 'Войти'")
    def submit(self):
        self.click_element(Locators.SIGN_IN_BUTTON)
        return self
    
    @allure.step("Выполнить авторизацию пользователем {email}")
    def authorize(self, email, password):
        self.open()
        self.enter_email(email)
        self.enter_password(password)
        self.submit()
        return self