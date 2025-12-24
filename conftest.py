import allure
from selenium import webdriver
from helpers import BASE_URL
import pytest


@pytest.fixture(scope='function')
def driver():
    with allure.step('Открываем браузер Firefox'):
        driver = webdriver.Firefox()
        driver.maximize_window()

    with allure.step('Переходим на страницу: {BASE_URL}'):
        driver.get(BASE_URL)
    yield driver
    
    with allure.step('Закрываем браузер'):
        driver.quit()