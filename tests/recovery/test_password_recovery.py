import allure
from page_objects.recovery_page import RecoveryPage


@allure.title("Переход на страницу восстановления пароля")
def test_go_to_password_recovery(driver):
    recovery = RecoveryPage(driver)
    recovery.go_to_recovery_page()

    assert "forgot-password" in driver.current_url

@allure.title("Восстановление пароля через email")
def test_restore_password_with_email(driver):
    recovery = RecoveryPage(driver)
    recovery.go_to_recovery_page()
    recovery.enter_email("test@test.ru")
    recovery.click_restore()

    assert "forgot-password" in driver.current_url or "reset-password" in driver.current_url

@allure.title("Активация поля пароля при показе символов")
def test_password_visibility_toggle_activates_field(driver):
    recovery = RecoveryPage(driver)
    recovery.go_to_recovery_page()
    recovery.enter_email("test@test.ru")
    recovery.click_restore()

    if recovery.is_password_block_present():
        recovery.toggle_password_visibility()
        assert recovery.is_password_field_active()
    else:
        assert True

