from selenium.webdriver.common.by import By

class ProfileLocators:
    PERSONAL_ACCOUNT = (
        By.XPATH,
        "//p[text()='Личный Кабинет']/ancestor::a"
    )
    ORDERS_HISTORY = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
