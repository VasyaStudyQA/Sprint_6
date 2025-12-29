from selenium.webdriver.common.by import By

# HeaderPage
class HeaderLocators:
    LOGO_SCOOTER = (By.XPATH, ".//img[@alt='Scooter']")
    LOGO_YANDEX = (By.XPATH, ".//img[@alt='Yandex']")

# MainPage
class MainLocators:
    QA_SECTION = (By.CLASS_NAME, "accordion")
    QA_LIST = ('.//*[text() ="{}"]')  
    ANSWER = "(.//*[@class='accordion__panel']/p)[{}]"
    BUTTON_ORDER = ("(.//button[text() = 'Заказать'])[{}]")

# OrderPage
class OrderLocators:
    INPUT_NAME = (By.XPATH, './/input[@placeholder="* Имя"]')
    INPUT_SURNAME = (By.XPATH, './/input[@placeholder="* Фамилия"]')
    INPUT_ADRESS = (By.XPATH, './/input[@placeholder="* Адрес: куда привезти заказ"]')
    INPUT_METRO = (By.XPATH, './/input[@placeholder="* Станция метро"]')
    SELECT_METRO = './/*[text()="{}"]'
    INPUT_PHONE = (By.XPATH, './/input[@placeholder="* Телефон: на него позвонит курьер"]')
    BUTTON_FURTHER = (By.XPATH, ".//button[text() = 'Далее']")

    INPUT_DATE = (By.XPATH, './/input[@placeholder="* Когда привезти самокат"]')
    INPUT_PERIOD = (By.CSS_SELECTOR, 'span.Dropdown-arrow')
    SELECT_PERIOD = './/*[text() ="{}"]'
    COLOR = ".//label[text() ='{}']"
    COMMENT = (By.XPATH, './/input[@placeholder="Комментарий для курьера"]')    
    BUTTON_ORDER2 = (By.XPATH, "(.//button[text() = 'Заказать'])[2]")
    BUTTON_YES = (By.XPATH, ".//button[text() = 'Да']")
    SUCCESS_MSG = (By.XPATH, ".//div[text()='Заказ оформлен']")