from selenium.webdriver.common.by import By


class LandingPageLocators:

    FAQ_QUESTION_BY_INDEX = (By.ID, "accordion__heading-{}")
    FAQ_QUESTION_8 = (By.ID, 'accordion__heading-7')

    FAQ_ANSWER_BY_INDEX = (By.ID, "accordion__panel-{}")

    HEADER_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Header_Nav")]/button[text()="Заказать"]')
    MAIN_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Home_FinishButton")]/button[text()="Заказать"]')
    SCOOTER_LOGO = (By.XPATH, '//a[contains(@class, "Header_LogoScooter")]')
    YANDEX_LOGO = (By.CSS_SELECTOR, 'a[href*="yandex"]')