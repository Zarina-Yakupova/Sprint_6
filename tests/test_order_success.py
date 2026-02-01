from pages.landing_page import LandingPage
from pages.order_page import OrderPage
from test_data import TestData
import allure
import pytest


@allure.epic("Тесты Яндекс.Самокат")
@allure.feature("Оформление заказа")
class TestOrderSuccess:
    
    @allure.title("Позитивный сценарий оформления заказа через {button_type}")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("user_data", TestData.get_fixed_test_users())
    @pytest.mark.parametrize("button_type", ["верхняя", "нижняя"])
    def test_order_complete_flow(self, driver, user_data, button_type):
       
        landing_page = LandingPage(driver)
        order_page = OrderPage(driver)
        
        with allure.step("Открыть главную страницу"):
            landing_page.open_url()
        
        with allure.step(f"Нажать {button_type} кнопку 'Заказать'"):
            if button_type == "верхняя":
                landing_page.click_on_top_order_button()
            else:
                landing_page.click_on_bottom_order_button()
        
        with allure.step("Заполнить первую страницу заказа"):
            order_page.fill_name_field(user_data['name'])
            order_page.fill_surname_field(user_data['surname'])
            order_page.fill_address_field(user_data['address'])
            order_page.select_metro_station(user_data['metro'])
            order_page.fill_phone_field(user_data['phone'])
            order_page.click_next_button()
        
        with allure.step("Заполнить вторую страницу заказа"):
            order_page.select_date(user_data['date'])
            order_page.select_rental_period(user_data['period'])
            order_page.select_color(user_data['color'])
            if user_data.get('comment'):
                order_page.fill_comment_field(user_data['comment'])
            order_page.click_order_button()
            order_page.confirm_order()