from selenium.webdriver.common.by import By


class MainPageLocators:
    ORDER_BUTTON_TOP = (By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//button[@class='Button_Button__ra12g Button_UltraBig__UU3Lp' and text()='Заказать']")
    QUESTION_BUTTONS = (By.ID, "accordion__heading-{}")
    ANSWER_TEXTS = (By.ID, "accordion__panel-{}")
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']")
    YANDEX_LOGO = (By.XPATH, "//img[@alt='Yandex']")


class OrderPageLocators:
    # Для кого самокат
    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    # Про аренду
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")

    RENTAL_PERIOD = (By.XPATH, "//div[@class='Dropdown-control']")
    RENTAL_PERIOD_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and text()='{}']")
    RENTAL_PERIOD_ARROW = (By.CSS_SELECTOR, ".Dropdown-arrow-wrapper")

    # Цвета 
    COLOR_BLACK = (By.XPATH, "//label[contains(text(), 'чёрный жемчуг')]")
    COLOR_GREY = (By.XPATH, "//label[contains(text(), 'серая безысходность')]")
    
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    
    # "Заказать" 
    ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    # Кнопка "Да" 
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")

    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Order_Modal__YZ-d3')]")
    
    # Заголовок "Заказ оформлен"
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ') and text()='Заказ оформлен']")
    
    # Кнопка "Посмотреть статус"
    STATUS_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']")



    