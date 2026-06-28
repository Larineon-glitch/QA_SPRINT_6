import time
from pages.main_page import MainPage
from urls import Urls  


class TestNavigation:
    def test_scooter_logo_redirects_to_main(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        # Переход на другую страницу, чтобы проверить редирект
        main_page.click_order_button_top()
        main_page.click_scooter_logo()

        current_url = main_page.get_current_url()
        assert current_url == Urls.MAIN_URL or current_url == Urls.MAIN_URL + "/", \
            f"Клик на логотип Самоката не привел на главную. Текущий URL: {current_url}"

    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_yandex_logo()

        time.sleep(2) 
        main_page.switch_to_window(1) 

        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url.lower(), \
            f"Клик на логотип Яндекса не привел на Дзен. Текущий URL: {current_url}"