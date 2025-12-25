from selenium.webdriver.common.by import By


class MainLocators:
    PERSONAL_ACCOUNT = (
        By.XPATH,
        "//p[text()='Личный Кабинет']/ancestor::a"
    )

    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")

    INGREDIENT = (By.CSS_SELECTOR, "a.BurgerIngredient_ingredient__1TVf6")
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "p.counter_counter__num__3nue1")

    BASKET = (By.CSS_SELECTOR, "section.BurgerConstructor_basket__29Cd7")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    INGREDIENT_MODAL = (By.CSS_SELECTOR, "section.Modal_modal__P3_V5")
    CLOSE_INGREDIENT_MODAL = (By.CSS_SELECTOR, "button.Modal_modal__close_modified__3V5XS")

    ORDER_MODAL = (By.CSS_SELECTOR, "section.Modal_modal__P3_V5")
