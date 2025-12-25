from selenium.webdriver.common.by import By


class FeedLocators:
    ORDER = (By.CSS_SELECTOR, "a.OrderHistory_link__1iNby")
    ORDER_MODAL = (By.CSS_SELECTOR, "section.Modal_modal__P3_V5")

    TOTAL_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p"
    )

    TODAY_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p"
    )

    IN_PROGRESS = (By.XPATH, "//p[text()='В работе']")
