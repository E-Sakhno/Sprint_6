import allure
import pytest

from data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage

pytestmark = pytest.mark.usefixtures("open_main_page")


@allure.feature("Оформление заказа")
class TestOrder:
    @allure.title("Заказ оформляется через кнопку {entry_point}")
    @pytest.mark.parametrize(
        "entry_point, name, surname, address, metro, phone, colour, comment",
        ORDER_DATA,
    )
    def test_order_can_be_created(
        self, driver, entry_point, name, surname, address, metro, phone, colour, comment
    ):
        main_page = MainPage(driver)
        main_page.click_order_button(entry_point)

        order_page = OrderPage(driver)
        order_page.fill_customer_details(name, surname, address, metro, phone)
        order_page.fill_rental_details(colour, comment)
        order_page.confirm_order()

        assert order_page.is_order_created()


@allure.feature("Навигация")
class TestNavigation:
    @allure.title("Логотип Самоката ведёт на главную страницу")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_button("top")
        order_page = OrderPage(driver)

        order_page.click_scooter_logo()

        assert main_page.is_opened()

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)

        main_page.open_yandex_logo()

        assert main_page.is_dzen_opened()
