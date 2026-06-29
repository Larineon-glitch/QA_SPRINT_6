from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Найти элемент")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти видимый элемент")
    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Найти кликабельный элемент")
    def find_clickable_element(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Кликнуть по элементу")
    def click_element(self, locator):
        element = self.find_clickable_element(locator)
        element.click()

    @allure.step("Кликнуть по элементу через JavaScript")
    def click_element_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Переключиться на новое окно и дождаться загрузки")
    def switch_to_new_window_and_wait(self):
        # Сохраняем текущее окно
        main_window = self.driver.current_window_handle
        # Ждём появления нового окна
        self.wait.until(lambda d: len(d.window_handles) > 1)
        # Переключаемся на новое окно
        for window in self.driver.window_handles:
            if window != main_window:
                self.driver.switch_to.window(window)
                break
        # Ждём, пока URL не станет not about:blank
        self.wait.until(lambda d: d.current_url != "about:blank")

    @allure.step("Переключиться на окно по индексу")
    def switch_to_window(self, index=-1):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[index])

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        element = self.find_visible_element(locator)
        return element.text

    @allure.step("Проверить, что элемент отображается")
    def is_element_displayed(self, locator):
        try:
            return self.find_visible_element(locator).is_displayed()
        except:
            return False

    @allure.step("Отправить текст в поле")
    def send_keys(self, locator, text):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)