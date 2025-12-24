import allure
from selenium.webdriver.support import expected_conditions
from helpers import BASE_URL, QA_PAIRS
from locators.locators import BaseLocators, MainLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class MainPage:
    def __init__(self, driver):
        self.driver = driver    

    @allure.step('Прокручиваем страницу до раздела "Вопросы о важном"')
    def scroll_to_faq(self):  
        driver = self.driver  
        element = driver.find_element(*MainLocators.QA_SECTION)
        driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Нажимаем на кнопку "Заказать"')
    def click_order_btn(self, number):
        driver = self.driver  
        element = driver.find_element(By.XPATH, BaseLocators.BUTTON_ORDER.format(value=number))
        driver.execute_script("arguments[0].scrollIntoView();", element)
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable((By.XPATH, BaseLocators.BUTTON_ORDER.format(value=number))))
        driver.find_element(By.XPATH, BaseLocators.BUTTON_ORDER.format(value=number)).click()

    @allure.step('Нажать на логотип «Самоката»')
    def click_logo_btn(self):
        self.driver.find_element(*BaseLocators.BUTTON_SCOOTER).click()    

    @allure.step('Проверить, что попали на главную страницу «Самоката»')
    def assert_opened_main_page(self):
        current_url = self.driver.current_url
        assert current_url == BASE_URL 

    @allure.step('Нажать на логотип Яндекса')
    def click_yandex_btn(self):
        self.driver.find_element(*BaseLocators.BUTTON_YANDEX).click()

    @allure.step('Проверить, что попали на главную страницу Дзена')
    def assert_opened_dzen_page(self):
        driver = self.driver
        driver.switch_to.window(driver.window_handles[1])        
        WebDriverWait(driver, 10).until(lambda i: "dzen.ru" in i.current_url)
        current_url = driver.current_url        
        assert 'dzen.ru' in current_url 
            
    @allure.step('Проверяем пары "вопрос - ответ" при нажатии на стрелочку')
    def assert_faq_section(self, question, answer):
        driver = self.driver

        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable((By.XPATH, MainLocators.QA_LIST.format(value=QA_PAIRS[0][0]))))
        driver.find_element(By.XPATH, MainLocators.QA_LIST.format(value=question)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, MainLocators.QA_LIST.format(value=answer))))
        expected_result = driver.find_element(By.XPATH, MainLocators.QA_LIST.format(value=answer)).text
        assert expected_result == answer