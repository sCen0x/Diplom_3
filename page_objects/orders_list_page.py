from page_objects.base_page import BasePage
from helpers.locators import Locators
import time
import re
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OrdersListPage(BasePage):

    def navigate_to_orders_list(self):
        
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(Locators.ORDER_LIST_TITLE))


    def assemble_burger_and_place_order(self):
        WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(Locators.BASKET))
        self.drag_and_drop(Locators.BUN_ITEM, Locators.BASKET)
        self.drag_and_drop(Locators.SPICY_SAUCE_ITEM, Locators.BASKET)
        self.click_element(Locators.PLACE_ORDER_BUTTON)
        self.wait_until_element_invisible(Locators.ORDERS_POPUP_OVERLAY)

    def get_order_number_from_popup(self):
        order_number = self.get_element_text(Locators.ORDER_NUMBER)
        return f'#00{order_number}'

    def get_order_number_from_in_progress_section(self):
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        WebDriverWait(self.driver, 20).until(
        lambda driver: bool(re.search(r'\d+', self.get_element_text(Locators.ORDER_IN_PROGRESS)))
    )
        order_number = self.get_element_text(Locators.ORDER_IN_PROGRESS)
        return f'#0{order_number}'

    def close_order_popup(self):
        
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Locators.CLOSE_CROSS_BUTTON))
        self.click_element(Locators.CLOSE_CROSS_BUTTON)


    def get_all_time_counter_data(self):
        time.sleep(5)
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(Locators.ALL_ORDERS_COUNT))
        counter = int(self.get_element_text(Locators.ALL_ORDERS_COUNT))
        return counter

    def get_today_counter_data(self):
        
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(Locators.ALL_ORDERS_COUNT))
        counter = int(self.get_element_text(Locators.TODAY_ORDERS_COUNT))
        return counter