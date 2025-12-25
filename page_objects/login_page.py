import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage
from locators.login_locators import LoginLocators

LOGIN_URL = "https://stellarburgers.education-services.ru/login"


class LoginPage(BasePage):

    @allure.step("Открытие страницы авторизации")
    def open(self):
        self.driver.get(LOGIN_URL)

    @allure.step("Авторизация пользователя с email: {email}")
    def login(self, email, password):
        self.open()

        self.find(LoginLocators.EMAIL_INPUT).clear()
        self.find(LoginLocators.EMAIL_INPUT).send_keys(email)

        self.find(LoginLocators.PASSWORD_INPUT).clear()
        self.find(LoginLocators.PASSWORD_INPUT).send_keys(password)

        login_btn = self.find(LoginLocators.LOGIN_BUTTON)
        self.driver.execute_script("arguments[0].click();", login_btn)

        self.wait.until(lambda d: "/login" not in d.current_url)
