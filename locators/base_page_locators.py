from selenium.webdriver.common.by import By

class HeaderLocators:
    SCOOTER_LOGO = (By.CSS_SELECTOR, "a[class^='Header_LogoScooter']")
    YANDEX_LOGO = (By.CSS_SELECTOR, "a[class^='Header_LogoYandex']")
    ORDER_BUTTON = (By.XPATH, ".//div[starts-with(@class,'Header')]/button[text()='Заказать']")
    
class CookieLocators:
    COOKIE_BUTTON = (By.CSS_SELECTOR, 'button[class^="App_CookieButton"]')

