import allure
from helpers import QA_PAIRS
from pages.main_page import MainPage
import pytest


class TestFAQ:
    
    @allure.title('Проверка выпадающего списка в разделе «Вопросы о важном»')
    @allure.description('Нужно проверить: когда нажимаешь на стрелочку, открывается соответствующий текст.')
    @pytest.mark.parametrize("question, answer", QA_PAIRS)
    def test_faq_success(self, driver, question, answer):
        main_page = MainPage(driver)

        # Scroll to FAQ
        main_page.scroll_to_faq()
        
        # Assertion: FAQ section
        main_page.assert_faq_section(question, answer)