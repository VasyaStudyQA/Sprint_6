import allure
from selenium.webdriver.support import expected_conditions
from locators.locators import OrderLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполнить поле "Имя"')    
    def set_name(self, name):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(OrderLocators.INPUT_NAME))
        self.driver.find_element(*OrderLocators.INPUT_NAME).send_keys(name)

    @allure.step('Заполнить поле "Фамилия"')
    def set_surname(self, surname):
        self.driver.find_element(*OrderLocators.INPUT_SURNAME).send_keys(surname)

    @allure.step('Заполнить поле "Адрес"')
    def set_address(self, address):
        self.driver.find_element(*OrderLocators.INPUT_ADRESS).send_keys(address)

    @allure.step('Заполнить поле "Метро"')
    def set_metro(self, metro):
        self.driver.find_element(*OrderLocators.INPUT_METRO).click()
        self.driver.find_element(By.XPATH, OrderLocators.SELECT_METRO.format(value=metro)).click()

    @allure.step('Заполнить поле "Телефон"')
    def set_phone(self, phone):
        self.driver.find_element(*OrderLocators.INPUT_PHONE).send_keys(phone)
    
    @allure.step('Нажать кнопку "Далее"')
    def click_further_btn(self):
        self.driver.find_element(*OrderLocators.BUTTON_FURTHER).click()

    @allure.step('Заполнить поле "Когда привезти самокат"')
    def set_date(self, date):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(OrderLocators.INPUT_DATE))
        self.driver.find_element(*OrderLocators.INPUT_DATE).send_keys(date)

    @allure.step('Заполнить поле "Срок аренды"')
    def set_period(self, period):
        self.driver.find_element(*OrderLocators.INPUT_PERIOD).click()
        self.driver.find_element(By.XPATH, OrderLocators.SELECT_PERIOD.format(value=period)).click()

    @allure.step('Выбрать цвет самоката')
    def set_color(self, color):
        self.driver.find_element(By.XPATH, OrderLocators.COLOR.format(value=color)).click()

    @allure.step('Заполнить поле "Комментарий"')
    def set_comment(self, comment):
        self.driver.find_element(*OrderLocators.COMMENT).send_keys(comment)

    @allure.step('Нажать кнопку "Заказать"')
    def click_order_btn(self):
        self.driver.find_element(*OrderLocators.BUTTON_ORDER2).click()

    @allure.step('Нажать кнопку "Да"')
    def click_yes_btn(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(OrderLocators.BUTTON_YES))
        self.driver.find_element(*OrderLocators.BUTTON_YES).click()

    @allure.step('Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа')
    def assert_success_msg(self):
        is_msg_visible = self.driver.find_element(*OrderLocators.SUCCESS_MSG).is_displayed()
        assert is_msg_visible == True
    
    @allure.step('Нажать кнопку "Посмотреть статус"')
    def click_status_btn(self):
        self.driver.find_element(*OrderLocators.BUTTON_STATUS).click()    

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