import allure
from data import BASE_URL, ORDER_URL
from locators.locators import HeaderLocators, MainLocators, OrderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):

    @allure.step('Переходим на страницу заказа "Самоката"')
    def go_to_order_page(self):
        self.go_to_url(ORDER_URL)
        self.wait_visibility(OrderLocators.INPUT_NAME)

    @allure.step('Нажимаем на логотип "Самоката"')
    def click_scooter_logo(self):
        self.click_element(HeaderLocators.LOGO_SCOOTER)

    @allure.step('Сравниваем URL открывшейся страницы с URL главной страницы «Самоката»')
    def assert_opened_main_page(self):
        self.wait_visibility(MainLocators.QA_SECTION)
        current_url = self.get_url()
        return current_url == BASE_URL 

    @allure.step('Нажимаем на логотип "Яндекс"')
    def click_yandex_logo(self):
        self.click_element(HeaderLocators.LOGO_YANDEX)    

    @allure.step('Проверяем, что попали на главную страницу Дзен')
    def assert_opened_dzen_page(self):
        self.switch_tab(1)        
        self.wait_url('dzen.ru')
        current_url = self.get_url()        
        return 'dzen.ru' in current_url 