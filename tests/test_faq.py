import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from locators.locator import MainPageLocators 
from data import TestData


class TestFAQ:
    @pytest.fixture
    def driver(self):
        options = Options()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)
        driver.maximize_window()
        yield driver
        driver.quit()

    @pytest.mark.parametrize("question_index, expected_answer", TestData.FAQ_DATA)
    def test_faq_answers(self, driver, question_index, expected_answer):
        main_page = MainPage(driver)
        main_page.open()
       
        question_locator = (MainPageLocators.QUESTION_BUTTONS[0], 
                           MainPageLocators.QUESTION_BUTTONS[1].format(question_index))
        driver.execute_script("arguments[0].scrollIntoView();", driver.find_element(*question_locator))
        
        main_page.click_question(question_index)
        actual_answer = main_page.get_answer_text(question_index)
        
        assert actual_answer == expected_answer, f"Неверный ответ на вопрос {question_index + 1}"