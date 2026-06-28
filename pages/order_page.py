from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locator import OrderPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def fill_personal_info(self, first_name, last_name, address, metro_station, phone):
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.FIRST_NAME)).send_keys(first_name)
        self.driver.find_element(*OrderPageLocators.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*OrderPageLocators.ADDRESS).send_keys(address)
        
        self.driver.find_element(*OrderPageLocators.METRO_STATION).send_keys(metro_station)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[text()='{metro_station}']"))).click()
        
        self.driver.find_element(*OrderPageLocators.PHONE).send_keys(phone)
        time.sleep(0.5)

    def click_next_button(self):
        next_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
        time.sleep(0.5)
        next_button.click()
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.DELIVERY_DATE))
        time.sleep(1)

    def fill_rental_info(self, delivery_date, rental_period, colors, comment):
        # ШАГ 1: ДАТА 
        date_field = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.DELIVERY_DATE))
        date_field.click()
        date_field.clear()
        date_field.send_keys(delivery_date)
        self.driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(1)

        # ШАГ 2: СРОК АРЕНДЫ 
        rental_period_element = self.wait.until(EC.presence_of_element_located(OrderPageLocators.RENTAL_PERIOD))
        
        # Скролл до поля
        self.driver.execute_script("arguments[0].scrollIntoView(true);", rental_period_element)
        time.sleep(0.5)
        
        # Нfdtltybt yf gjkt 
        actions = ActionChains(self.driver)
        actions.move_to_element(rental_period_element).perform()
        time.sleep(0.5)
        
        # ШАГ 3: Период аренды
        rental_period_element = self.wait.until(EC.presence_of_element_located(OrderPageLocators.RENTAL_PERIOD))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", rental_period_element)
        self.driver.execute_script("arguments[0].click();", rental_period_element)
        
        # Выбор периода
        period_locator = (OrderPageLocators.RENTAL_PERIOD_OPTION[0], 
                         OrderPageLocators.RENTAL_PERIOD_OPTION[1].format(rental_period))
        period_option = self.wait.until(EC.element_to_be_clickable(period_locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", period_option)
        self.driver.execute_script("arguments[0].click();", period_option)

        # ШАГ 4: ВЫБОР ЦВЕТА 
        for color in colors:
            try:
                if color == "чёрный жемчуг":
                    color_locator = OrderPageLocators.COLOR_BLACK
                elif color == "серая безысходность":
                    color_locator = OrderPageLocators.COLOR_GREY
                else:
                    color_locator = (By.XPATH, f"//label[contains(text(), '{color}')]")
                
                color_element = self.driver.find_element(*color_locator)
                self.driver.execute_script("arguments[0].scrollIntoView(true);", color_element)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", color_element)
                time.sleep(0.3)
            except:
                # Если label не работает, тогда через input
                if color == "чёрный жемчуг":
                    color_element = self.driver.find_element(*OrderPageLocators.COLOR_BLACK_INPUT)
                elif color == "серая безысходность":
                    color_element = self.driver.find_element(*OrderPageLocators.COLOR_GREY_INPUT)
                else:
                    raise
                self.driver.execute_script("arguments[0].scrollIntoView(true);", color_element)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", color_element)
                time.sleep(0.3)

        # ШАГ 5: КОММЕНТАРИЙ 
        comment_field = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.COMMENT))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", comment_field)
        time.sleep(0.5)
        comment_field.send_keys(comment)
        time.sleep(0.5)

    def click_order_button(self):
        order_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", order_button)
        time.sleep(1)
        self.driver.execute_script("arguments[0].click();", order_button)
        time.sleep(0.5)

    def confirm_order(self):
        yes_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.YES_BUTTON))
        time.sleep(0.5)
        self.driver.execute_script("arguments[0].click();", yes_button)

    def check_success_message(self):
        try:
            self.wait.until(EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MESSAGE))
            return True
        except:
            return False