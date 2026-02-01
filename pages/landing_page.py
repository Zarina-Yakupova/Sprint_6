from pages.base_page import BasePage
from locators.locators_landing_page import LandingPageLocators
import allure


class LandingPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Прокрутить страницу до блока вопросов')
    def scroll_to_questions(self):
        self.scroll_to_element(LandingPageLocators.FAQ_QUESTION_8)
    
    @allure.step('Кликнуть по вопросу {question_num}')
    def click_on_question(self, question_num):
        formatted_locator = self.format_locator(
            LandingPageLocators.FAQ_QUESTION_BY_INDEX, 
            question_num
        )
        self.click_on_element(formatted_locator)
    
    @allure.step('Получить текст ответа на вопрос {question_num}')
    def get_answer_text(self, question_num):
        formatted_locator = self.format_locator(
            LandingPageLocators.FAQ_ANSWER_BY_INDEX, 
            question_num
        )
        return self.get_text_from_element(formatted_locator)
    
    @allure.step('Кликнуть на верхнюю кнопку "Заказать"')
    def click_on_top_order_button(self):
        self.click_on_element(LandingPageLocators.HEADER_ORDER_BUTTON)
    
    @allure.step('Кликнуть на нижнюю кнопку "Заказать"')
    def click_on_bottom_order_button(self):
        self.scroll_to_element(LandingPageLocators.MAIN_ORDER_BUTTON)
        self.click_on_element(LandingPageLocators.MAIN_ORDER_BUTTON)
    
    @allure.step('Кликнуть на логотип Самоката')
    def click_on_scooter_logo(self):
        self.click_on_element(LandingPageLocators.SCOOTER_LOGO)
    
    @allure.step('Кликнуть на логотип Яндекса')
    def click_on_yandex_logo(self):
        self.click_on_element(LandingPageLocators.YANDEX_LOGO)