from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from helpers.locators import Locators
from helpers.urls import Urls
import allure
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Перейти по URL: {url}")
    def navigate_to_url(self, url):
        self.driver.get(url)


    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return self.driver.find_element(*locator)
        except TimeoutException:
            raise NoSuchElementException(f"Элемент с локатором {locator} не найден за {timeout} секунд.")

    @allure.step("Найти все элементы: {locator}")
    def find_elements(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return self.driver.find_elements(*locator)
        except TimeoutException:
            raise NoSuchElementException(f"Элементы с локатором {locator} не найдены за {timeout} секунд.")

    @allure.step("Кликнуть по элементу: {locator}")
    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    @allure.step("Получить текст элемента: {locator}")
    def get_element_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Дождаться совпадения URL: {expected_url}")
    def wait_until_url_matches(self, expected_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(expected_url)
        )
        
    @allure.step("Перетащить элемент {source_locator} в {target_locator}")
    def drag_and_drop(self, source_locator, target_locator, timeout=5):
        source_element = self.find_element(source_locator, timeout)
        target_element = self.find_element(target_locator, timeout)
        action = ActionChains(self.driver)
        action.drag_and_drop(source_element, target_element).perform()

    @allure.step("Дождаться исчезновения элемента: {locator}")
    def wait_until_element_invisible(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step("Дождаться появления элемента: {locator}")
    def wait_until_element_visible(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step("Дождаться кликабельности элемента: {locator}")
    def wait_element_to_be_clickable(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
    
    @allure.step("Проверить видимость элемента: {locator}")
    def is_element_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    @allure.step("Дождаться появления текста в элементе: {locator}")
    def wait_for_text_in_element(self, locator, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element(locator, text))
    
    @allure.step("Дождаться, что элемент содержит число")
    def wait_for_element_to_have_number(self, locator, timeout=20):
        WebDriverWait(self.driver, timeout).until(lambda driver: any(char.isdigit() for char in self.get_element_text(locator)))

    @allure.step("Принудительная пауза: {seconds} секунд")
    def sleep(self, seconds):
        time.sleep(seconds)