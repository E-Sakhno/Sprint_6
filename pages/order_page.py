from datetime import date, timedelta

import allure

from locators.base_page_locators import HeaderLocators
from locators.order_page_locators import (
    Form_First_Step_Locators,
    Form_Modal_Confirm_Locators,
    Form_Modal_Locators,
    Form_Second_Step_Locators,
)
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Заполнить данные заказчика")
    def fill_customer_details(self, name, surname, address, metro, phone):
        self.send_keys(Form_First_Step_Locators.NAME_INPUT, name)
        self.send_keys(Form_First_Step_Locators.SURNAME_INPUT, surname)
        self.send_keys(Form_First_Step_Locators.ADDRESS_INPUT, address)
        self.click(Form_First_Step_Locators.METRO_STATION_SELECTOR)
        self.send_keys(Form_First_Step_Locators.METRO_STATION_INPUT, metro)
        self.click(Form_First_Step_Locators.METRO_STATION_OPTION)
        self.send_keys(Form_First_Step_Locators.PHONE_INPUT, phone)
        self.click(Form_First_Step_Locators.NEXT_BUTTON)

    @allure.step("Заполнить параметры аренды")
    def fill_rental_details(self, colour, comment):
        delivery_date = (date.today() + timedelta(days=7)).strftime("%d.%m.%Y")
        self.send_keys(Form_Second_Step_Locators.WHEN_INPUT, delivery_date)
        self.press_escape(Form_Second_Step_Locators.WHEN_INPUT)
        self.click(Form_Second_Step_Locators.DURING_DROPDOWN_ROOT)
        self.click(Form_Second_Step_Locators.DURING_DROPDOWN_FIRST_OPTION)
        if colour == "black":
            self.click(Form_Second_Step_Locators.COLOR_CHECKBOX_BLACK)
        else:
            self.click(Form_Second_Step_Locators.COLOR_CHECKBOX_GREY)
        self.send_keys(Form_Second_Step_Locators.COMMENT_INPUT, comment)
        self.click(Form_Second_Step_Locators.ORDER_BUTTON)

    @allure.step("Подтвердить оформление заказа")
    def confirm_order(self):
        self.click(Form_Modal_Locators.YES_BUTTON)

    @allure.step("Проверить успешное оформление заказа")
    def is_order_created(self):
        return "Заказ оформлен" in self.get_text(Form_Modal_Confirm_Locators.MODAL_HEADER)

    @allure.step("Нажать логотип Самоката")
    def click_scooter_logo(self):
        self.click(HeaderLocators.SCOOTER_LOGO)
