import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)
    
    def go_to_url(self, url):
        self.driver.get(url)

    def fill(self, locator, text, index=False):
        self.wait_visibility(locator, index)
        self.driver.find_element(*locator).send_keys(text)

    def click_element(self, locator, index=False):
        self.wait_clickable(locator, index)
        if index:
            self.driver.find_element(*(By.XPATH, locator.format(index))).click()
        else:
            self.driver.find_element(*locator).click()    

    def is_element_displayed(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    def scroll_to_element(self, locator, index=False): 
        if index:
            element = self.driver.find_element(By.XPATH, locator.format(index))
        else: 
            element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def get_text(self, locator, index=False):
        self.wait_visibility(locator, index)
        if index:
            return self.driver.find_element(By.XPATH, locator.format(index)).text
        else:
            return self.driver.find_element(*locator).text

    def wait_clickable(self, locator, index=False):    
        if index:    
            self.wait.until(expected_conditions.element_to_be_clickable((By.XPATH, locator.format(index))))
        else:
            self.wait.until(expected_conditions.element_to_be_clickable(locator))

    def wait_visibility(self, locator, index=False):  
        if index:      
            self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH, locator.format(index))))
        else:
            self.wait.until(expected_conditions.visibility_of_element_located(locator))

    @allure.step('Получаем URL страницы')
    def get_url(self):
        return self.driver.current_url
    
    @allure.step('Переходим на другую вкладку')
    def switch_tab(self, index):
        self.driver.switch_to.window(self.driver.window_handles[index])

    @allure.step('Дожидаемся загрузки страницы: {url}')
    def wait_url(self, url):
        WebDriverWait(self.driver, 10).until(lambda i: url in i.current_url)

    def set_dropdown(self, locator, locator_2, value=False):
        self.click_element(locator)
        self.click_element(locator_2, value)