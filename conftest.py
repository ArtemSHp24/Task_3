import pytest

from helpers.driver_factory import DriverFactory
from helpers.api_user import create_user, delete_user
from page_objects.login_page import LoginPage

BASE_URL = "https://stellarburgers.education-services.ru"


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser name: chrome or firefox"
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    driver = DriverFactory.get_driver(browser)

    driver.maximize_window()
    driver.get(BASE_URL)

    yield driver
    driver.quit()


@pytest.fixture
def logged_user(driver):
    user = create_user()

    login_page = LoginPage(driver)
    login_page.login(user["email"], user["password"])

    yield user

    delete_user(user["accessToken"])
