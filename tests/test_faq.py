import allure
import pytest
from pages.main_page import MainPage
from locators.locator import MainPageLocators
from data import TestData


@allure.feature("Раздел 'Вопросы о важном'")
class TestFAQ:
    @allure.title("Проверка ответов на вопросы")
    @pytest.mark.parametrize("question_index, expected_answer", TestData.FAQ_DATA)
    def test_faq_answers(self, driver, question_index, expected_answer):
        main_page = MainPage(driver)
        main_page.open()
        
        # Скролл до вопроса
        locator = (MainPageLocators.QUESTION_BUTTONS[0], 
                   MainPageLocators.QUESTION_BUTTONS[1].format(question_index))
        main_page.click_element_js(locator)
        
        actual_answer = main_page.get_answer_text(question_index)
        assert actual_answer == expected_answer, \
            f"Неверный ответ на вопрос {question_index + 1}"