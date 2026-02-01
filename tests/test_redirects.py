from pages.landing_page import LandingPage
from pages.redirect_page import RedirectPage
from constants import TestData
import allure


@allure.epic("Тесты Яндекс.Самокат")
@allure.feature("Редиректы")
class TestRedirects:
    
    @allure.title("Переход на главную страницу через логотип Самоката")
    @allure.severity(allure.severity_level.NORMAL)
    def test_scooter_logo_redirect(self, driver):
        
        landing_page = LandingPage(driver)
        
        with allure.step("Открыть страницу заказа"):
            driver.get("https://qa-scooter.praktikum-services.ru/order")
        
        with allure.step("Кликнуть на логотип Самоката"):
            landing_page.click_on_scooter_logo()
        
        with allure.step("Проверить переход на главную страницу"):
            current_url = landing_page.get_current_url()
            assert current_url == TestData.EXPECTED_SCOOTER_URL, \
                f"Ожидался URL: {TestData.EXPECTED_SCOOTER_URL}, получен: {current_url}"
    
    @allure.title("Переход на Дзен через логотип Яндекса")
    @allure.severity(allure.severity_level.NORMAL)
    def test_yandex_logo_redirect_to_dzen(self, driver):
        
        landing_page = LandingPage(driver)
        redirect_page = RedirectPage(driver)
        
        with allure.step("Открыть главную страницу"):
            landing_page.open_url()
        
        with allure.step("Кликнуть на логотип Яндекса"):
            landing_page.click_on_yandex_logo()
        
        with allure.step("Переключиться на новую вкладку"):
            handles = driver.window_handles
            assert len(handles) == 2, "Новая вкладка не открылась"
            driver.switch_to.window(handles[1])
        
        with allure.step("Проверить, что открыт Дзен"):
            redirect_page.find_element_search_button()
            current_url = driver.current_url
            assert TestData.EXPECTED_DZEN_URL_CONTAINS in current_url, \
                f"Ожидался переход на {TestData.EXPECTED_DZEN_URL_CONTAINS}, получен URL: {current_url}"
        
        with allure.step("Закрыть вкладку Дзена и вернуться обратно"):
            driver.close()
            driver.switch_to.window(handles[0])