from selenium.webdriver.common.by import By


class OrderPageLocators:

    NAME_INPUT = (By.XPATH, '//input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_INPUT = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    PHONE_INPUT = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (By.XPATH, '//button[text()="Далее"]')

    DATE_INPUT = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, '//div[text()="* Срок аренды"]')
    RENTAL_PERIOD_OPTION = (By.XPATH, '//div[@class="Dropdown-option"]')

    BLACK_CHECKBOX = (By.ID, 'black')
    GREY_CHECKBOX = (By.ID, 'grey')

    COMMENT_INPUT = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    ORDER_BUTTON = (By.XPATH, '//button[text()="Заказать" and contains(@class, "Button_Middle")]')

    CONFIRM_YES_BUTTON = (By.XPATH, '//button[text()="Да"]')
    SUCCESS_MODAL = (By.XPATH, '//div[contains(@class, "Order_ModalHeader")]')
    ORDER_NUMBER_TEXT = (By.XPATH, '//div[contains(@class, "Order_Text")]')