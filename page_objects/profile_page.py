import allure
from page_objects.base_page import BasePage
from locators.profile_locators import ProfileLocators
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage(BasePage):

    @allure.step("Переход в историю заказов")
    def go_to_orders_history(self):
        self.click(ProfileLocators.ORDERS_HISTORY)

    @allure.step("Выход из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT_BUTTON)

    @allure.step("Проверка, что страница профиля открыта")
    def is_opened(self):
        self.wait.until(
            EC.visibility_of_element_located(ProfileLocators.LOGOUT_BUTTON)
        )
        return True
