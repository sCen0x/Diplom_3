from page_objects.base_page import BasePage
from helpers.locators import Locators
import allure

class PrimaryFunctionsPage(BasePage):

    @allure.step("Кликнуть на кнопку 'Личный кабинет'")
    def click_on_personal_account_button(self):
        self.click_element(Locators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть на кнопку 'Конструктор'")
    def click_on_constructor_button(self):
        self.click_element(Locators.CONSTRUCTOR_BUTTON)

    @allure.step("Проверить видимость панели конструктора")
    def is_constructor_panel_visible(self):
        return self.is_element_visible(Locators.CONSTRUCTOR_TITLE)
    
    @allure.step("Кликнуть на кнопку 'Лента заказов'")
    def click_on_order_list_button(self):
        self.click_element(Locators.ORDERS_LIST_BUTTON)

    @allure.step("Проверить видимость списка заказов")
    def is_order_list_visible(self):
        return self.is_element_visible(Locators.ORDER_LIST_TITLE)

    @allure.step("Кликнуть на ингредиент бургера")
    def click_on_burger_item(self):
        self.click_element(Locators.BURGER_ITEM)
        self.wait_until_element_visible(Locators.INGREDIENT_POPUP)

    @allure.step("Закрыть попап ингредиента")
    def close_ingredient_popup(self):
        self.click_element(Locators.CLOSE_CROSS_BUTTON)
        self.wait_until_element_invisible(Locators.INGREDIENT_POPUP)

    @allure.step("Проверить видимость попапа ингредиента")
    def is_ingredient_popup_visible(self):
        return self.is_element_visible(Locators.INGREDIENT_POPUP)

    @allure.step("Положить соус в корзину")
    def put_sauce_in_basket(self):
        self.drag_and_drop(Locators.SPICY_SAUCE_ITEM, Locators.BASKET)

    @allure.step("Получить данные счетчика соуса")
    def get_sauce_counter_data(self):
        return self.get_element_text(Locators.SPICY_SAUCE_COUNTER)


