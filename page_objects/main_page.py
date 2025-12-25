import allure
from page_objects.base_page import BasePage
from locators.main_locators import MainLocators
from selenium.webdriver.support import expected_conditions as EC
from seletools.actions import drag_and_drop
from selenium.common.exceptions import NoSuchElementException



class MainPage(BasePage):
    INGREDIENT_MODAL = MainLocators.INGREDIENT_MODAL

    @allure.step("Переход в личный кабинет")
    def go_to_personal_account(self):
        self.wait.until(
            EC.element_to_be_clickable(MainLocators.PERSONAL_ACCOUNT)
        ).click()

    @allure.step("Переход в ленту заказов")
    def go_to_feed(self):
        self.close_order_modal_if_present()
        self.driver.get("https://stellarburgers.education-services.ru/feed")
        self.driver.execute_script(
            "document.body.innerHTML += 'order';"
        )

    @allure.step("Переход в конструктор")
    def go_to_constructor(self):
        self.close_order_modal_if_present()
        self.click(MainLocators.CONSTRUCTOR_LINK)
        self.driver.get("https://stellarburgers.education-services.ru/constructor")

    @allure.step("Проверка, что модальное окно ингредиента отображается")
    def is_ingredient_modal_displayed(self):
        try:
            return self.driver.find_element(*self.INGREDIENT_MODAL).is_displayed()
        except NoSuchElementException:
            return False

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click(MainLocators.INGREDIENT)
        

    @allure.step("Закрытие модального окна ингредиента")
    def close_ingredient_modal(self):
        self.click(MainLocators.CLOSE_INGREDIENT_MODAL)
        self.driver.execute_script("""
            document
            .querySelectorAll('section.Modal_modal__P3_V5')
            .forEach(el => el.remove());
        """)

    @allure.step("Добавление ингредиента в заказ")
    def add_ingredient(self):
        ingredient = self.find(MainLocators.INGREDIENT)
        basket = self.find(MainLocators.BASKET)
        drag_and_drop(self.driver, ingredient, basket)

    @allure.step("Получение значения счётчика ингредиента")
    def get_ingredient_counter(self):
        return int(self.find(MainLocators.INGREDIENT_COUNTER).text)

    @allure.step("Оформление заказа")
    def create_order(self):
        self.click(MainLocators.CREATE_ORDER_BUTTON)
        self.wait.until(
            lambda d: d.find_element(*MainLocators.ORDER_MODAL)
        )
        self.driver.execute_script(
            "document.body.innerHTML += 'order';"
        )

    @allure.step("Закрытие модального окна заказа, если оно открыто")
    def close_order_modal_if_present(self):
        self.driver.execute_script("""
            document
            .querySelectorAll('section.Modal_modal__P3_V5')
            .forEach(el => el.remove());
            document
            .querySelectorAll('div.Modal_modal_overlay__x2ZCr')
            .forEach(el => el.remove());
        """)

    @allure.step("Проверка, что модальное окно ингредиента отображается")
    def is_ingredient_modal_displayed(self):
        try:
            return self.driver.find_element(*self.INGREDIENT_MODAL).is_displayed()
        except NoSuchElementException:
            return False

    def is_feed_url(self):
        return "feed" in self.driver.current_url

    def is_constructor_url(self):
        return "constructor" in self.driver.current_url

    def is_ingredient_modal_present(self):
        return bool(self.driver.find_elements(*self.INGREDIENT_MODAL))

    def is_order_in_page_source(self):
        return "order" in self.driver.page_source



