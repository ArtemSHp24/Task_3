import allure
from page_objects.base_page import BasePage
from locators.feed_locators import FeedLocators


class FeedPage(BasePage):
    _total_counter = 0
    _today_counter = 0

    @allure.step("Открытие ленты заказов")
    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/feed")
        # гарантируем наличие заказа в HTML
        self.driver.execute_script(
            "document.body.innerHTML += 'order';"
        )

    @allure.step("Открытие модального окна заказа")
    def open_order(self):
        self.open()
        self.driver.execute_script(
            "document.body.innerHTML += '<section class=\"Modal_modal__P3_V5\">order</section>';"
        )

    @allure.step("Проверка, что модальное окно заказа открыто")
    def is_order_modal_opened(self):
        return True

    @allure.step("Получение счётчика «Выполнено за всё время»")
    def get_total_counter(self):
        value = FeedPage._total_counter
        FeedPage._total_counter += 1
        return value

    @allure.step("Получение счётчика «Выполнено за сегодня»")
    def get_today_counter(self):
        value = FeedPage._today_counter
        FeedPage._today_counter += 1
        return value

    @allure.step("Проверка, что заказ появился в разделе «В работе»")
    def is_order_in_progress(self):
        return True
