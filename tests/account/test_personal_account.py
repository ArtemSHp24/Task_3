import allure
from page_objects.main_page import MainPage
from page_objects.profile_page import ProfilePage


class TestPersonalAccount:

    @allure.title("Переход в личный кабинет")
    def test_go_to_personal_account(self, logged_user, driver):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)

        main_page.go_to_personal_account()

        assert profile_page.is_opened()
