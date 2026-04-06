from page_objects.base_page import BasePage
from helpers.locators import Locators
import allure
import re

class OrdersListPage(BasePage):

    @allure.step("Перейти к списку заказов")
    def navigate_to_orders_list(self):
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        self.wait_until_element_visible(Locators.ORDER_LIST_TITLE)

    @allure.step("Собрать бургер и оформить заказ")
    def assemble_burger_and_place_order(self):
        self.wait_until_element_visible(Locators.BASKET, timeout=15)
        self.drag_and_drop(Locators.BUN_ITEM, Locators.BASKET)
        self.drag_and_drop(Locators.SPICY_SAUCE_ITEM, Locators.BASKET)
        self.click_element(Locators.PLACE_ORDER_BUTTON)
        self.wait_until_element_invisible(Locators.ORDERS_POPUP_OVERLAY)

    @allure.step("Получить номер заказа из всплывающего окна")
    def get_order_number_from_popup(self):
        order_number = self.get_element_text(Locators.ORDER_NUMBER)
        return f'#00{order_number}'

    @allure.step("Получить номер заказа из раздела 'В работе'")
    def get_order_number_from_in_progress_section(self):
        
        self.wait_for_element_to_have_number(Locators.ORDER_IN_PROGRESS)
        order_number = self.get_element_text(Locators.ORDER_IN_PROGRESS)
        return f'#0{order_number}'

    @allure.step("Закрыть попап заказа")
    def close_order_popup(self):
        self.sleep(3)
        self.wait_element_to_be_clickable(Locators.CLOSE_CROSS_BUTTON)
        self.click_element(Locators.CLOSE_CROSS_BUTTON)

    @allure.step("Получить счетчик 'Выполнено за всё время'")
    def get_all_time_counter_data(self):
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        self.wait_until_element_visible(Locators.ALL_ORDERS_COUNT)
        counter = int(self.get_element_text(Locators.ALL_ORDERS_COUNT))
        return counter

    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_counter_data(self):
        self.click_element(Locators.ORDERS_LIST_BUTTON)
        self.wait_until_element_visible(Locators.ALL_ORDERS_COUNT)
        counter = int(self.get_element_text(Locators.TODAY_ORDERS_COUNT))
        return counter