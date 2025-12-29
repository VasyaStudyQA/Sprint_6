import allure
from locators.locators import MainLocators, OrderLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    
    @allure.step('Нажать на кнопку "Заказать"')
    def click_main_order_btn(self, data):
        self.scroll_to_element(MainLocators.BUTTON_ORDER, data["order_button"])
        self.click_element(MainLocators.BUTTON_ORDER, data["order_button"])

    @allure.step('Заполнить поле "Имя"')    
    def set_name(self, name):
        self.fill(OrderLocators.INPUT_NAME, name)

    @allure.step('Заполнить поле "Фамилия"')
    def set_surname(self, surname):
        self.fill(OrderLocators.INPUT_SURNAME, surname)

    @allure.step('Заполнить поле "Адрес"')
    def set_address(self, address):
        self.fill(OrderLocators.INPUT_ADRESS, address)

    @allure.step('Заполнить поле "Метро"')
    def set_metro(self, metro):
        self.set_dropdown(OrderLocators.INPUT_METRO, OrderLocators.SELECT_METRO, metro)
        # self.click_element(OrderLocators.INPUT_METRO)
        # self.click_element(OrderLocators.SELECT_METRO, metro)

    @allure.step('Заполнить поле "Телефон"')
    def set_phone(self, phone):
        self.fill(OrderLocators.INPUT_PHONE, phone)
    
    @allure.step('Нажать кнопку "Далее"')
    def click_further_btn(self):
        self.click_element(OrderLocators.BUTTON_FURTHER)

    @allure.step('Заполнить поле "Когда привезти самокат"')
    def set_date(self, date):
        self.fill(OrderLocators.INPUT_DATE, date)

    @allure.step('Заполнить поле "Срок аренды"')
    def set_period(self, period):
        self.set_dropdown(OrderLocators.INPUT_PERIOD, OrderLocators.SELECT_PERIOD, period)
        # self.click_element(OrderLocators.INPUT_PERIOD)
        # self.click_element(OrderLocators.SELECT_PERIOD, period)

    @allure.step('Выбрать цвет самоката')
    def set_color(self, color):
        self.click_element(OrderLocators.COLOR, color)

    @allure.step('Заполнить поле "Комментарий"')
    def set_comment(self, comment):
        self.fill(OrderLocators.COMMENT, comment)

    @allure.step('Нажать кнопку "Заказать"')
    def click_order_btn(self):
        self.click_element(OrderLocators.BUTTON_ORDER2)

    @allure.step('Нажать кнопку "Да"')
    def click_yes_btn(self):
        self.click_element(OrderLocators.BUTTON_YES)          

    @allure.step('Заполнить форму "Для кого самокат"')
    def fill_order_form_1(self, data):
        self.set_name(data["name"])
        self.set_surname(data["surname"])
        self.set_address(data["address"])
        self.set_metro(data["metro"])
        self.set_phone(data["phone"])

    @allure.step('Заполнить форму "Про аренду"')
    def fill_order_form_2(self, data):
        self.set_date(data["date"])
        self.set_period(data["period"])
        self.set_color(data["color"])
        self.set_comment(data["comment"])

    @allure.step('Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа')
    def check_success_msg_displayed(self):
        is_msg_displayed = self.is_element_displayed(OrderLocators.SUCCESS_MSG)
        return is_msg_displayed == True