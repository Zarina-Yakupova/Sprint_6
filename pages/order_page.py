from pages.base_page import BasePage
from locators.locators_order_page import OrderPageLocators
import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC



class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Заполнить поле "Имя" значением {name}')
    def fill_name_field(self, name):
        self.send_keys_to_element(OrderPageLocators.NAME_INPUT, name)
    
    @allure.step('Заполнить поле "Фамилия" значением {surname}')
    def fill_surname_field(self, surname):
        self.send_keys_to_element(OrderPageLocators.SURNAME_INPUT, surname)
    
    @allure.step('Заполнить поле "Адрес" значением {address}')
    def fill_address_field(self, address):
        self.send_keys_to_element(OrderPageLocators.ADDRESS_INPUT, address)
    
    @allure.step('Выбрать станцию метро {station}')
    def select_metro_station(self, station):
        self.click_on_element(OrderPageLocators.METRO_INPUT)
        self.send_keys_to_element(OrderPageLocators.METRO_INPUT, station)
        element = self.find_element_with_wait(OrderPageLocators.METRO_INPUT)
        element.send_keys(Keys.ARROW_DOWN)
        element.send_keys(Keys.ENTER)
    
    @allure.step('Заполнить поле "Телефон" значением {phone}')
    def fill_phone_field(self, phone):
        self.scroll_to_element(OrderPageLocators.PHONE_INPUT)
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.PHONE_INPUT))
        self.send_keys_to_element(OrderPageLocators.PHONE_INPUT, phone)
    
    @allure.step('Нажать кнопку "Далее"')
    def click_next_button(self):
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)
    
    @allure.step('Выбрать дату {date}')
    def select_date(self, date):
        self.send_keys_to_element(OrderPageLocators.DATE_INPUT, date)
        element = self.find_element_with_wait(OrderPageLocators.DATE_INPUT)
        element.send_keys(Keys.ENTER)
    
    @allure.step('Выбрать срок аренды {period}')
    def select_rental_period(self, period):
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_locator = (OrderPageLocators.RENTAL_PERIOD_OPTION[0], 
                         f'{OrderPageLocators.RENTAL_PERIOD_OPTION[1]}[text()="{period}"]')
        self.click_on_element(period_locator)
    
    @allure.step('Выбрать цвет самоката {color}')
    def select_color(self, color):
        if color == 'black':
            self.click_on_element(OrderPageLocators.BLACK_CHECKBOX)
        elif color == 'grey':
            self.click_on_element(OrderPageLocators.GREY_CHECKBOX)
        elif color == 'both':
            self.click_on_element(OrderPageLocators.BLACK_CHECKBOX)
            self.click_on_element(OrderPageLocators.GREY_CHECKBOX)
    
    @allure.step('Заполнить поле "Комментарий" значением {comment}')
    def fill_comment_field(self, comment):
        if comment:
            self.send_keys_to_element(OrderPageLocators.COMMENT_INPUT, comment)
    
    @allure.step('Нажать кнопку "Заказать"')
    def click_order_button(self):
        self.click_on_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step('Подтвердить заказ')
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.CONFIRM_YES_BUTTON)