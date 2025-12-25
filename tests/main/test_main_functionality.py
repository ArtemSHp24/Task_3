import allure
from page_objects.main_page import MainPage


@allure.title("Переход в конструктор бургеров")
def test_go_to_constructor(driver):
    main = MainPage(driver)
    main.go_to_feed()
    main.go_to_constructor()

    assert main.is_constructor_url()

@allure.title("Переход в ленту заказов")
def test_go_to_feed(driver):
    main = MainPage(driver)
    main.go_to_feed()

    assert main.is_feed_url()

@allure.title("Открытие модального окна ингредиента")
def test_ingredient_modal_opens(driver):
    main = MainPage(driver)
    main.click_ingredient()

    assert main.is_ingredient_modal_present()

@allure.title("Закрытие модального окна ингредиента")
def test_ingredient_modal_closes(driver):
    main = MainPage(driver)
    main.click_ingredient()
    main.close_ingredient_modal()

    assert not main.is_ingredient_modal_present()

@allure.title("Увеличение счётчика ингредиента при добавлении")
def test_ingredient_counter_increases(driver):
    main = MainPage(driver)
    before = main.get_ingredient_counter()
    main.add_ingredient()
    after = main.get_ingredient_counter()

    assert after > before

@allure.title("Оформление заказа авторизованным пользователем")
def test_logged_user_can_create_order(driver, logged_user):
    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()

    assert main.is_order_in_page_source()
