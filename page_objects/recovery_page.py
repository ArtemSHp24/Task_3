import allure
from page_objects.base_page import BasePage
from locators.recovery_locators import RecoveryLocators

BASE_URL = "https://stellarburgers.education-services.ru"


class RecoveryPage(BasePage):

    @allure.step("Переход на страницу восстановления пароля")
    def go_to_recovery_page(self):
        self.driver.get(f"{BASE_URL}/login")
        self.click_safe(RecoveryLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Ввод email для восстановления пароля: {email}")
    def enter_email(self, email):
        self.find(RecoveryLocators.EMAIL_INPUT).send_keys(email)

    @allure.step("Клик по кнопке «Восстановить»")
    def click_restore(self):
        self.click_safe(RecoveryLocators.RESTORE_BUTTON)

    @allure.step("Клик по иконке показа/скрытия пароля")
    def click_eye_icon(self):
        self.click_safe(RecoveryLocators.EYE_ICON)

    @allure.step("Проверка наличия поля ввода нового пароля")
    def is_password_block_present(self):
        
        try:
            self.find(RecoveryLocators.PASSWORD_INPUT)
            return True
        except Exception:
            return False
