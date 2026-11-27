from selenium.webdriver.common.by import By

class Form_First_Step_Locators:
    NAME_INPUT = (By.XPATH, './/input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, './/input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, './/input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_STATION_SELECTOR = (By.CSS_SELECTOR, 'div.select-search')
    METRO_STATION_INPUT = (By.CSS_SELECTOR, 'input.select-search__input')
    PHONE_INPUT = (By.XPATH, './/input[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (By.CSS_SELECTOR, 'div[class^="Order"] button')

class Form_Second_Step_Locators:
    pass