from pages.landing_page import LandingPage
from test_data import LandingAnswers
import allure
import pytest


@allure.epic("Тесты Яндекс.Самокат")
@allure.feature("Вопросы о важном")
class TestLandingPage:
    
    @allure.title("Тест вопросов и ответов на лендинге")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("question_num, expected_answer", 
                             [(i, LandingAnswers.ANSWERS[i]) for i in range(8)])
    def test_questions_and_answers(self, driver, question_num, expected_answer):
       
        landing_page = LandingPage(driver)
        
        with allure.step("Открыть главную страницу"):
            landing_page.open_url()
        
        with allure.step("Прокрутить к блоку вопросов"):
            landing_page.scroll_to_questions()
        
        with allure.step(f"Кликнуть на вопрос {question_num}"):
            landing_page.click_on_question(question_num)
        
        with allure.step(f"Получить текст ответа {question_num}"):
            actual_answer = landing_page.get_answer_text(question_num)
        
        with allure.step(f"Проверить корректность ответа {question_num}"):
            assert actual_answer == expected_answer, \
                f"Ожидался ответ: {expected_answer}\nПолучен: {actual_answer}"