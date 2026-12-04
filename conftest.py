import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait

from data import Urls
from locators.base_page_locators import CookieLocators


@pytest.fixture
def driver():
    browser = webdriver.Firefox()

    yield browser

    browser.quit()


@pytest.fixture
def open_main_page(driver):
    driver.maximize_window()
    driver.get(Urls.BASE_URL)
    WebDriverWait(driver, 10).until(
        conditions.element_to_be_clickable(CookieLocators.COOKIE_BUTTON)
    ).click()
