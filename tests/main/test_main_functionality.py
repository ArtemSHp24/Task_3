from page_objects.main_page import MainPage


def test_go_to_constructor(driver):
    main = MainPage(driver)
    main.go_to_feed()
    main.go_to_constructor()

    assert "constructor" in driver.current_url

def test_go_to_feed(driver):
    main = MainPage(driver)
    main.go_to_feed()

    assert "feed" in driver.current_url

def test_ingredient_modal_opens(driver):
    main = MainPage(driver)
    main.click_ingredient()

    assert main.driver.find_element(*main.INGREDIENT_MODAL).is_displayed()

def test_ingredient_modal_closes(driver):
    main = MainPage(driver)
    main.click_ingredient()
    main.close_ingredient_modal()

    assert not main.driver.find_elements(*main.INGREDIENT_MODAL)

def test_ingredient_counter_increases(driver):
    main = MainPage(driver)
    before = main.get_ingredient_counter()
    main.add_ingredient()
    after = main.get_ingredient_counter()

    assert after > before

def test_logged_user_can_create_order(driver, logged_user):
    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()

    assert "order" in driver.page_source
