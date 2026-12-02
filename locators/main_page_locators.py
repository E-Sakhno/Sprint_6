from selenium.webdriver.common.by import By


class FAQLocators:
    FAQ_PART = (By.CSS_SELECTOR, "div[class^='Home_FourPart']")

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

    questions_locators = [
        HOW_MUCH_QUESTION,
        A_FEW_SCOOTER_QUESTION,
        RENT_TIME_QUESTION,
        SCOOTER_RIGHT_NOW_QUESTION,
        EXTEND_RENT_OR_RETURN_QUESTION,
        CHARGE_QUESTION,
        CANCEL_QUESTION,
        MKAD_QUESTION,
    ]

    answers_locators = [
            HOW_MUCH_ANSWER,
            A_FEW_SCOOTER_ANSWER,
            RENT_TIME_ANSWER,
            SCOOTER_RIGHT_NOW_ANSWER,
            EXTEND_RENT_OR_RETURN_ANSWER,
            CHARGE_ANSWER,
            CANCEL_ANSWER,
            MKAD_ANSWER,
        ]

class OrderButtonsLocators:
    ORDER_FINISH_BUTTON = (By.XPATH, ".//div[starts-with(@class,'Home_Finish')]/button[text()='Заказать']")
