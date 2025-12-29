import allure
from pages.header_page import HeaderPage


class TestURL:

    @allure.title('Проверка URL после клика на логотип «Самоката»')
    @allure.description('Нужно проверить: когда нажимаешь на логотип «Самоката», открывается главная страница «Самоката».')
    def test_scooter_url_success(self, driver):
        header_page = HeaderPage(driver)

        # Open order page
        header_page.go_to_order_page()
        # Click Scooter logo
        header_page.click_scooter_logo()
        # Check URL  
        assert header_page.assert_opened_main_page()
        

    @allure.title('Проверка URL после клика на логотип «Яндекс»')
    @allure.description('Нужно проверить: когда нажимаешь на логотип «Яндекс», открывается главная страница «Дзен».')
    def test_yandex_url_success(self, driver):
        header_page = HeaderPage(driver)

        # Click Yandex logo
        header_page.click_yandex_logo()
        # Check opened tab's URL       
        assert header_page.assert_opened_dzen_page()