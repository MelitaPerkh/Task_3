import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By 

class FeedPage(BasePage):
    def go_to_feed(self):
        self.click_element(MainPageLocators.FEED_BUTTON)
    
    def click_on_order(self, order_index=0):
    # Используем более специфичные локаторы для заказов в ленте
        order_locators = [
            (By.XPATH, "//div[contains(@class, 'OrderHistory_listItem')]//a"),
            (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem')]"),
            (By.XPATH, "//div[contains(@class, 'Order_card')]"),
            (By.XPATH, "//a[contains(@href, '/feed/')]"),
        ]
    
        for locator in order_locators:
            try:
                orders = self.find_elements(locator)
                if orders and order_index < len(orders):
                    # Используем безопасный клик
                    self.click_element_safe(locator)
                    return True
            except:
                continue
        return False
    
    def is_feed_page(self):
        return "feed" in self.get_current_url()
    
    def get_orders_count(self):
        order_locator = (MainPageLocators.INGREDIENT_ITEM[0], "//div[contains(@class, 'OrderHistory_orderBox')]")
        return len(self.find_elements(order_locator))