import allure
from locators.locators import MainLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Прокручиваем страницу до раздела "Вопросы о важном"')
    def scroll_to_faq(self):
        self.scroll_to_element(MainLocators.QA_SECTION)

    @allure.step('Нажимаем на вопрос: {question}')
    def click_question(self, question):
        self.click_element(MainLocators.QA_LIST, question)
    
    def get_answer(self, index):
        return self.get_text(MainLocators.ANSWER, index)

    @allure.step('Получаем и проверяем ответ')
    def assert_answer_text(self, index, answer): 
        result = self.get_answer(index)
        return result == answer