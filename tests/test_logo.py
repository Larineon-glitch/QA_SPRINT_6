import allure
import pytest
from pages.main_page import MainPage
from urls import Urls


@allure.feature("Проверка логотипов")
class TestLogo:
    @allure.title("Проверка перехода на главную по логотипу 'Самоката'")
    def test_scooter_logo_redirects_to_main(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()
        
        # одгознач url
        main_page.wait.until(lambda d: d.current_url == Urls.MAIN_URL)
        current_url = main_page.get_current_url()
        assert current_url == Urls.MAIN_URL, \
            f"Текущий URL: {current_url}, ожидался: {Urls.MAIN_URL}"

    @allure.title("Проверка открытия Дзена по логотипу 'Яндекса'")
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_yandex_logo()
        
        # переключаемся на новое окно
        main_page.switch_to_new_window_and_wait()

        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url, \
            f"Текущий URL: {current_url}, ожидается Дзен"