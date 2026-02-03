import allure
from pages.base_page import BasePage
from locators.locators_landing_page import LandingPageLocators
from locators.locators_redirect_page import RedirectPageLocators


class RedirectPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Клик по логотипу Самоката в шапке сервиса')
    def click_on_scooter_logo(self):
        self.click_on_element(LandingPageLocators.SCOOTER_LOGO)
    
    @allure.step('Клик по логотипу Яндекса в шапке сервиса')
    def click_on_yandex_logo(self):
        self.click_on_element(LandingPageLocators.YANDEX_LOGO)
    
    @allure.step('Проверка перехода на главную Дзена')
    def find_element_search_button(self):
        self.find_element_with_wait(RedirectPageLocators.SEARCH_BUTTON)