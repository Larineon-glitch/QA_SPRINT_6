from selenium.webdriver.common.by import By
from locators.locator import MainPageLocators
from urls import Urls
import allure
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(Urls.MAIN_URL)
        return self

    @allure.step("Кликнуть по кнопке 'Заказать' с позицией {position}")
    def click_order_button(self, position):
        """Универсальный метод для клика по кнопке заказа в зависимости от позиции"""
        if position == "top":
            self.click_element(MainPageLocators.ORDER_BUTTON_TOP)
        else:
            self.click_element_js(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Кликнуть по верхней кнопке 'Заказать'")
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Кликнуть по нижней кнопке 'Заказать'")
    def click_order_button_bottom(self):
        self.click_element_js(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Кликнуть по вопросу с индексом {index}")
    def click_question(self, index):
        question_locator = (By.ID, f"accordion__heading-{index}")
        self.click_element_js(question_locator)

    @allure.step("Получить текст ответа с индексом {index}")
    def get_answer_text(self, index):
        answer_locator = (By.ID, f"accordion__panel-{index}")
        return self.get_text(answer_locator)

    @allure.step("Кликнуть по логотипу 'Самоката'")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликнуть по логотипу 'Яндекса'")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)