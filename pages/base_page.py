from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def maximize_window(self):
        self.driver.maximize_window()

    def close_browser(self):
        self.driver.quit()

    def click(self, locator):
        self.wait.until(conditions.element_to_be_clickable(locator)).click()

    def send_keys(self, locator, text):
        self.wait.until(conditions.visibility_of_element_located(locator)).send_keys(text)

    def get_text(self, locator):
        return self.wait.until(conditions.visibility_of_element_located(locator)).text

    def scroll_home_page(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_element(self, locator):
        element = self.wait.until(conditions.visibility_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def click_by_javascript(self, locator):
        element = self.wait.until(conditions.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def press_escape(self, locator):
        self.wait.until(conditions.visibility_of_element_located(locator)).send_keys(Keys.ESCAPE)

    def get_window_handles(self):
        return self.driver.window_handles

    def switch_to_new_window(self, old_windows):
        self.wait.until(conditions.number_of_windows_to_be(len(old_windows) + 1))
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def wait_url_contains(self, url_part):
        self.wait.until(conditions.url_contains(url_part))

    def get_current_url(self):
        return self.driver.current_url
