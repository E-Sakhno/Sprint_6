from selenium.webdriver.common.by import By


class Form_First_Step_Locators:
    NAME_INPUT = (By.XPATH, './/input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, './/input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, './/input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_STATION_SELECTOR = (By.CSS_SELECTOR, 'div.select-search')
    METRO_STATION_INPUT = (By.CSS_SELECTOR, 'input.select-search__input')
    METRO_STATION_OPTION = (By.CSS_SELECTOR, 'button.select-search__option')
    PHONE_INPUT = (By.XPATH, './/input[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (By.CSS_SELECTOR, 'div[class^="Order"] button')


class Form_Second_Step_Locators:
    WHEN_INPUT = (By.CSS_SELECTOR, '.react-datepicker__input-container input')
    DURING_DROPDOWN_ROOT = (By.CSS_SELECTOR, '.Dropdown-root')
    DURING_DROPDOWN_FIRST_OPTION = (By.CSS_SELECTOR, '.Dropdown-option:first-child')
    COLOR_CHECKBOX_BLACK = (By.CSS_SELECTOR, '#black')
    COLOR_CHECKBOX_GREY = (By.CSS_SELECTOR, '#grey')
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, ".//div[starts-with(@class, 'Order_Buttons')]/button[text()='Заказать']")


class Form_Modal_Locators:
    YES_BUTTON = (By.XPATH, ".//button[text()='Да']")
    NO_BUTTON = (By.XPATH, ".//button[text()='Нет']")


class Form_Modal_Confirm_Locators:
    MODAL_HEADER = (By.CSS_SELECTOR, 'div[class^="Order_Modal"] div[class^="Order_ModalHeader"]')
    MODAL_TEXT = (By.CSS_SELECTOR, 'div[class^="Order_Modal"] div[class^="Order_ModalHeader"] div[class^="Order_Text"]')
    CHECK_STATUS_BUTTON = (By.CSS_SELECTOR, 'div[class^="Order_Modal"] button')
