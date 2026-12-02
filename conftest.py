import pytest
import allure
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait
from locators.base_page_locators import CookieLocators
from data import Urls


@pytest.fixture
def driver():
    options = Options()

    browser = webdriver.Firefox(options=options)
    browser.maximize_window()

    browser.get(Urls.BASE_URLS)

    # wait = WebDriverWait(browser, 10)
    # wait.until(expected_conditions.element_to_be_clickable(CookieLocators.COOKIE_BUTTON)).click()

    yield browser

    browser.quit()
