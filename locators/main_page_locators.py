from selenium.webdriver.common.by import By


class FAQLocators:
    HOW_MUCH_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-0) div.accordion__heading")
    HOW_MUCH_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-0")

    A_FEW_SCOOTER_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-1) div.accordion__heading")
    A_FEW_SCOOTER_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-1")

    RENT_TIME_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-2) div.accordion__heading")
    RENT_TIME_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-2")

    SCOOTER_RIGHT_NOW_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-3) div.accordion__heading")
    SCOOTER_RIGHT_NOW_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-3")

    EXTEND_RENT_OR_RETURN_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-4) div.accordion__heading")
    EXTEND_RENT_OR_RETURN_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-4")

    CHARGE_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-5) div.accordion__heading")
    CHARGE_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-5")

    CANCEL_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-6) div.accordion__heading")
    CANCEL_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-6")

    MKAD_QUESTION = (By.CSS_SELECTOR, "div.accordion__item:has(div#accordion__panel-7) div.accordion__heading")
    MKAD_ANSWER = (By.CSS_SELECTOR, "div#accordion__panel-7")

class OrderButtonsLocators:
    ORDER_HEADER_BUTTON = (By.XPATH, "//div[starts-with(@class,'Header')]/button[text()='Заказать']")
    ORDER_FINISH_BUTTON = (By.XPATH, "//div[starts-with(@class,'Home_Finish')]/button[text()='Заказать']")


