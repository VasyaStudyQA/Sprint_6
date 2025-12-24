import allure
from helpers import ORDER_DATA
from pages.main_page import MainPage
import pytest
from pages.order_page import OrderPage

class TestOrder:
    
    @allure.title('Заказ самоката')
    @allure.description('Нужно проверить: весь флоу позитивного сценария с двумя наборами данных.')
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_order_success(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Order scooter
        main_page.click_order_btn(order_data["order_button"])        
        order_page.fill_order_form_1(order_data)
        order_page.click_further_btn()
        order_page.fill_order_form_2(order_data)
        order_page.click_order_btn() 
        order_page.click_yes_btn() 
        order_page.assert_success_msg()
        order_page.click_status_btn()

        # Click on scooter logo and check URL
        main_page.click_logo_btn()
        main_page.assert_opened_main_page()

        # Click on Yandex logo and check URL
        main_page.click_yandex_btn()
        main_page.assert_opened_dzen_page()