from selenium.webdriver.common.by import By
from locators.locator import OrderPageLocators
from urls import Urls
import allure
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Открыть страницу заказа")
    def open(self):
        self.driver.get(Urls.ORDER_URL)
        return self

    @allure.step("Заполнить личные данные")
    def fill_personal_info(self, first_name, last_name, address, metro_station, phone):
        self.send_keys(OrderPageLocators.FIRST_NAME, first_name)
        self.send_keys(OrderPageLocators.LAST_NAME, last_name)
        self.send_keys(OrderPageLocators.ADDRESS, address)
        
        self.send_keys(OrderPageLocators.METRO_STATION, metro_station)
        station_locator = (By.XPATH, f"//div[text()='{metro_station}']")
        self.click_element(station_locator)
        
        self.send_keys(OrderPageLocators.PHONE, phone)

    @allure.step("Кликнуть по кнопке 'Далее'")
    def click_next_button(self):
        self.click_element_js(OrderPageLocators.NEXT_BUTTON)
        # Ждём загрузки формы "Про аренду"
        self.find_visible_element(OrderPageLocators.DELIVERY_DATE)

    @allure.step("Заполнить данные об аренде")
    def fill_rental_info(self, delivery_date, rental_period, colors, comment):
        # Дата
        self.send_keys(OrderPageLocators.DELIVERY_DATE, delivery_date)
        self.driver.find_element(By.TAG_NAME, "body").click()
        
        # Срок аренды
        self.click_element_js(OrderPageLocators.RENTAL_PERIOD)
        
        # Выбор периода
        period_locator = (OrderPageLocators.RENTAL_PERIOD_OPTION[0], 
                         OrderPageLocators.RENTAL_PERIOD_OPTION[1].format(rental_period))
        self.click_element_js(period_locator)
        
        # Цвета
        for color in colors:
            if color == "чёрный жемчуг":
                locator = OrderPageLocators.COLOR_BLACK
            elif color == "серая безысходность":
                locator = OrderPageLocators.COLOR_GREY
            else:
                continue
            self.click_element_js(locator)
        
        # Комментарий
        self.send_keys(OrderPageLocators.COMMENT, comment)

    @allure.step("Кликнуть по кнопке 'Заказать'")
    def click_order_button(self):
        self.click_element_js(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element_js(OrderPageLocators.YES_BUTTON)

    @allure.step("Проверить успешное создание заказа")
    def check_success_message(self):
        return self.is_element_displayed(OrderPageLocators.SUCCESS_MESSAGE)