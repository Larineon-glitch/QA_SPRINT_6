import pytest
import time
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.locator import MainPageLocators
from data import TestData


class TestOrder:
    @pytest.fixture
    def driver(self):
        options = Options()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)
        driver.maximize_window()
        yield driver
        driver.quit()

    @pytest.mark.parametrize("order_data", TestData.ORDER_DATA)
    @pytest.mark.parametrize("button_position", ["top", "bottom"])
    def test_order_flow(self, driver, order_data, button_position):
        main_page = MainPage(driver)
        main_page.open()
        
        if button_position == "top":
            main_page.click_order_button_top()
        else:
            driver.execute_script("arguments[0].scrollIntoView();", 
                                 driver.find_element(*MainPageLocators.ORDER_BUTTON_BOTTOM))
            time.sleep(1)
            main_page.click_order_button_bottom()
        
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