from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and contains(@href, '/')]")
    FEED_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and contains(@href, '/feed')]")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(), 'Личный Кабинет')]")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    RECOVER_PASSWORD_BUTTON = (By.XPATH, "//a[contains(text(), 'Восстановить пароль')]")
    BUNS_SECTION = (By.XPATH, "//h2[contains(text(), 'Булки')]")
    SAUCES_SECTION = (By.XPATH, "//h2[contains(text(), 'Соусы')]")
    FILLINGS_SECTION = (By.XPATH, "//h2[contains(text(), 'Начинки')]")
    INGREDIENT_ITEM = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]")
    INGREDIENT_COUNTER = (By.XPATH, ".//div[contains(@class, 'counter_counter')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    INGREDIENT_DETAILS_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//h3[contains(@class, 'text_type_main-medium')]")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")