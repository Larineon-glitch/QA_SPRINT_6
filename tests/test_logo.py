import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from urls import Urls 

class TestLogo:
    @pytest.fixture
    def driver(self):
        options = Options()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)
        driver.maximize_window()
        yield driver
        driver.quit()

    def test_scooter_logo_redirects_to_main(self, driver):  #Проверка возвращения на главную страницу
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()
        assert driver.current_url == Urls.MAIN_URL or driver.current_url == Urls.MAIN_URL + "/"

    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_yandex_logo()
        driver.switch_to.window(driver.window_handles[-1])
        assert "dzen.ru" in driver.current_url, "Логотип Яндекса не открыл Дзен"