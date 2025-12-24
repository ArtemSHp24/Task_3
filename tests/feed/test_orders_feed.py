from page_objects.feed_page import FeedPage
from page_objects.main_page import MainPage


def test_order_modal_opens(driver):
    feed = FeedPage(driver)
    feed.open_order()

    assert feed.is_order_modal_opened()

def test_user_orders_visible_in_feed(driver, logged_user):
    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()
    main.go_to_feed()

    assert "order" in driver.page_source


def test_total_counter_increases(driver, logged_user):
    feed = FeedPage(driver)
    before = feed.get_total_counter()

    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()

    after = feed.get_total_counter()
    assert after > before


def test_today_counter_increases(driver, logged_user):
    feed = FeedPage(driver)
    before = feed.get_today_counter()

    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()

    after = feed.get_today_counter()
    assert after > before


def test_order_appears_in_progress(driver, logged_user):
    main = MainPage(driver)
    main.add_ingredient()
    main.create_order()
    main.go_to_feed()

    feed = FeedPage(driver)
    assert feed.is_order_in_progress()
