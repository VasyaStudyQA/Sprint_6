import allure
from data import QA_PAIRS
from pages.main_page import MainPage
import pytest


class TestFAQ:
    
    @allure.title('Проверка выпадающего списка в разделе «Вопросы о важном»')
    @allure.description('Нужно проверить: когда нажимаешь на стрелочку, открывается соответствующий текст.')
    @pytest.mark.parametrize("index, question, answer", QA_PAIRS)
    def test_faq_success(self, driver, index, question, answer):
        main_page = MainPage(driver)

        # Scroll to FAQ
        main_page.scroll_to_faq()        
        # Click question
        main_page.click_question(question)
        # Assertion: answer text
        assert main_page.assert_answer_text(index, answer)