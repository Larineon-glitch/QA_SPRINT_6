import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import TestData


@allure.feature("Оформление заказа")
class TestOrder:
    @allure.title("Проверка оформления заказа с разными данными")
    @pytest.mark.parametrize("order_data", TestData.ORDER_DATA)
    @pytest.mark.parametrize("button_position", ["top", "bottom"])
    def test_order_flow(self, driver, order_data, button_position):
        main_page = MainPage(driver)
        main_page.open()
        
        # Вызов метода, который сам обрабатывает позицию кнопки
        main_page.click_order_button(button_position)
        
        order_page = OrderPage(driver)
        order_page.fill_personal_info(
            order_data["first_name"],
            order_data["last_name"],
            order_data["address"],
            order_data["metro_station"],
            order_data["phone"]
        )
        order_page.click_next_button()
        
        order_page.fill_rental_info(
            order_data["delivery_date"],
            order_data["rental_period"],
            order_data["color"],
            order_data["comment"]
        )
        order_page.click_order_button()
        order_page.confirm_order()
        
        assert order_page.check_success_message(), "Сообщение об успешном заказе не появилось"