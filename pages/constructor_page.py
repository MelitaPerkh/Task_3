import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ConstructorPage(BasePage):
    def click_ingredient(self, ingredient_index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        if ingredients:
            ingredients[ingredient_index].click()
    
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
    
    def is_ingredient_modal_visible(self):
        try:
            # Проверяем разные возможные локаторы модального окна
            modal_selectors = [
                "//div[contains(@class, 'Modal_modal')]",
                "//div[contains(@class, 'modal')]",
                "//div[role='dialog']"
            ]
            for selector in modal_selectors:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements and elements[0].is_displayed():
                    return True
            return False
        except:
            return False
    
    def get_ingredient_counter(self, ingredient_index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        if ingredients and ingredient_index < len(ingredients):
            counters = ingredients[ingredient_index].find_elements(*MainPageLocators.INGREDIENT_COUNTER)
            return len(counters) > 0
        return False
    
    def make_order(self):
        self.click_element(MainPageLocators.ORDER_BUTTON)