from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure


class BasePage:
    BASE_URL = 'https://qa-scooter.praktikum-services.ru/'
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    @allure.step("Открыть страницу")
    def open_url(self):
        self.driver.get(self.BASE_URL)
    
    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    @allure.step("Найти элемент с ожиданием")
    def find_element_with_wait(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator):
        element = self.find_element_with_wait(locator)
        element.click()
    
    @allure.step("Получить текст элемента")
    def get_text_from_element(self, locator):
        element = self.find_element_with_wait(locator)
        return element.text
    
    @allure.step("Форматировать локатор")
    def format_locator(self, locator, num):
        method, locator_str = locator
        locator_str = locator_str.format(num)
        return (method, locator_str)
    
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Ввести текст в поле")
    def send_keys_to_element(self, locator, text):
        element = self.find_element_with_wait(locator)
        element.clear()
        element.send_keys(text)