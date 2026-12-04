import allure
import pytest

from data import FAQ_DATA
from pages.main_page import MainPage

pytestmark = pytest.mark.usefixtures("open_main_page")


@allure.feature("Вопросы о важном")
class TestFaq:
    @allure.title("Открывается ответ на вопрос: {question}")
    @pytest.mark.parametrize("question_number, question, expected_answer", FAQ_DATA)
    def test_faq_answer_is_displayed(self, driver, question_number, question, expected_answer):
        main_page = MainPage(driver)

        actual_question, actual_answer = main_page.open_faq_item(question_number)

        assert actual_question == question
        assert actual_answer == expected_answer
