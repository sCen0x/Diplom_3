from page_objects.primary_functions_page import PrimaryFunctionsPage
from page_objects.orders_list_page import OrdersListPage
import allure

class TestOrdersListPage:

    @allure.title("При создании нового заказа счётчик 'Выполнено за всё время' увеличивается")
    def test_all_orders_count_increases(self, authorized_driver):
        orders_list_page = OrdersListPage(authorized_driver)
        primary_functions_page = PrimaryFunctionsPage(authorized_driver)

        before_order = orders_list_page.get_all_time_counter_data()
        primary_functions_page.click_on_constructor_button()
        orders_list_page.assemble_burger_and_place_order()
        orders_list_page.close_order_popup()
        after_order = orders_list_page.get_all_time_counter_data()
        assert before_order < after_order

    @allure.title("при создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_today_orders_count_increases(self, authorized_driver):
        orders_list_page = OrdersListPage(authorized_driver)
        primary_functions_page = PrimaryFunctionsPage(authorized_driver)
        before_order = orders_list_page.get_today_counter_data()
        primary_functions_page.click_on_constructor_button()
        orders_list_page.assemble_burger_and_place_order()
        orders_list_page.close_order_popup()
        after_order = orders_list_page.get_today_counter_data()
        assert before_order < after_order


    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_order_number_appears_in_progress_section(self, authorized_driver):
        orders_list_page = OrdersListPage(authorized_driver)
        
        orders_list_page.assemble_burger_and_place_order()
        user_order_number = orders_list_page.get_order_number_from_popup()
        orders_list_page.close_order_popup()
        orders_list_page.navigate_to_orders_list()

        order_number = orders_list_page.get_order_number_from_in_progress_section()

        assert user_order_number == order_number




