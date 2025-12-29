import allure
from data import ORDER_DATA
import pytest
from pages.order_page import OrderPage

class TestOrder:
    
    @allure.title('Заказ самоката')
    @allure.description('Нужно проверить: весь флоу позитивного сценария с двумя наборами данных.')
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_order_success(self, driver, order_data):
        order_page = OrderPage(driver)
        
        # Click order on main page
        order_page.click_main_order_btn(order_data)    
        # Fill 1st form    
        order_page.fill_order_form_1(order_data)
        # Click further button
        order_page.click_further_btn()
        # Fill 2nd form
        order_page.fill_order_form_2(order_data)
        # Click order button
        order_page.click_order_btn() 
        # Click yes button
        order_page.click_yes_btn() 
        # Assertion: success message displayed
        assert order_page.check_success_msg_displayed()