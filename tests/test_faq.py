import pytest
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page_locators import FAQLocators, OrderButtonsLocators
from data import Questions, Answers


class TestQuestiondAndAnswers:
    @pytest.mark.parametrize("question_locator, answer_locator, question_text, answer_text", zip(FAQLocators.questions_locators, FAQLocators.answers_locators, Questions.questions_texts, Answers.answers_texts))
    def test_answer_matches_question(self, driver, question_locator, answer_locator, question_text, answer_text):
        current_question = driver.find_element(*question_locator)
        button_order = driver.find_element(*OrderButtonsLocators.ORDER_FINISH_BUTTON) # для более плавного подскролла
        FAQ_parts = driver.find_element(*FAQLocators.FAQ_PART)
        # driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", button_order)
        # driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", FAQ_parts)
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", current_question)
        wait = WebDriverWait(driver, 10)
        wait.until(conditions.element_to_be_clickable(current_question))
        driver.execute_script("arguments[0].click();", current_question)
        assert current_question.text == question_text
        current_answer = wait.until(conditions.visibility_of_element_located(answer_locator)).text
        assert current_answer == answer_text