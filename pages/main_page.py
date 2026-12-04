import allure

from data import Urls
from locators.base_page_locators import HeaderLocators
from locators.main_page_locators import FAQLocators, OrderButtonsLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self, entry_point):
        if entry_point == "top":
            self.click(HeaderLocators.ORDER_BUTTON)
        else:
            self.scroll_home_page()
            self.click(OrderButtonsLocators.ORDER_FINISH_BUTTON)

    @allure.step("Открыть вопрос из блока FAQ")
    def open_faq_item(self, number):
        self.scroll_home_page()
        question_locator = FAQLocators.questions_locators[number]
        answer_locator = FAQLocators.answers_locators[number]
        self.click_by_javascript(question_locator)
        return self.get_text(question_locator), self.get_text(answer_locator)

    @allure.step("Нажать логотип Яндекса")
    def open_yandex_logo(self):
        old_windows = self.get_window_handles()
        self.click(HeaderLocators.YANDEX_LOGO)
        self.switch_to_new_window(old_windows)
        self.wait_url_contains(Urls.ZEN_DOMAIN)

    @allure.step("Проверить, что открыта главная страница")
    def is_opened(self):
        return self.get_current_url() == Urls.BASE_URL

    @allure.step("Проверить, что открыт Дзен/Яндекс") # по ТЗ должен быть редирект на дзен, но вручную тоже открывается ya.ru
    def is_dzen_opened(self):
        return Urls.ZEN_DOMAIN in self.get_current_url()
