import pytest
from selenium import webdriver

from data import Urls
from locators.base_page_locators import CookieLocators
from pages.base_page import BasePage


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    base_page = BasePage(browser)
    base_page.maximize_window()
    base_page.open_url(Urls.BASE_URL)
    base_page.click(CookieLocators.COOKIE_BUTTON)

    yield browser

    base_page.close_browser()
