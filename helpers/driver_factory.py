from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


class DriverFactory:

    @staticmethod
    def get_driver(browser: str):
        if browser == "chrome":
            options = ChromeOptions()
            return webdriver.Chrome(options=options)

        if browser == "firefox":
            options = FirefoxOptions()
            options.set_preference("network.cookie.sameSite.noneRequiresSecure", False)
            options.set_preference("network.cookie.sameSite.laxByDefault", False)
            driver = webdriver.Firefox(options=options)
            driver.maximize_window()
            return driver
