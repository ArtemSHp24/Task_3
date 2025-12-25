from selenium.webdriver.common.by import By

class RecoveryLocators:
    RECOVERY_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    EMAIL_INPUT = (By.NAME, "name")
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_INPUT = (By.NAME, "password")

    SHOW_PASSWORD_BUTTON = (
    By.XPATH,
    "//input[@name='password']/ancestor::div[contains(@class,'input')]"
    "//div[contains(@class,'input__icon')]"
    )

    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(@href, 'forgot-password')]")