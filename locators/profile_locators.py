from selenium.webdriver.common.by import By

class ProfileLocators:
    PROFILE_LINK = (By.XPATH, "//a[contains(text(), 'Профиль')]")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(text(), 'История заказов')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")
    SAVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Сохранить')]")