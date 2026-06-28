from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.locator import MainPageLocators
from urls import Urls
import time


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(Urls.MAIN_URL)
        return self

    def click_order_button_top(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_TOP)).click()

    def click_order_button_bottom(self):
        button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_BOTTOM))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
        button.click()

    # FAQ
    def click_question(self, index):
        question_locator = (By.ID, f"accordion__heading-{index}")
        question = self.wait.until(EC.element_to_be_clickable(question_locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question)
        time.sleep(0.5)
        question.click()

        time.sleep(0.3)

    def get_answer_text(self, index):
        answer_locator = (By.ID, f"accordion__panel-{index}")

        answer_element = self.wait.until(EC.visibility_of_element_located(answer_locator))

        time.sleep(0.5)
        return answer_element.text

    def click_scooter_logo(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.SCOOTER_LOGO)).click()

    def click_yandex_logo(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.YANDEX_LOGO)).click()

    def get_current_url(self):
        return self.driver.current_url

    def switch_to_window(self, window_index):
        windows = self.driver.window_handles
        if window_index < len(windows):
            self.driver.switch_to.window(windows[window_index])