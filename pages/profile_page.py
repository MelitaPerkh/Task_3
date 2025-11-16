import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from locators.profile_locators import ProfileLocators
from pages.base_page import BasePage

class ProfilePage(BasePage):
    def go_to_order_history(self):
        self.click_element(ProfileLocators.ORDER_HISTORY_LINK)
    
    def logout(self):
        self.click_element(ProfileLocators.LOGOUT_BUTTON)
    
    def is_profile_page(self):
        current_url = self.get_current_url()
        return current_url.endswith("/account") or "account/profile" in current_url
    
    def is_order_history_page(self):
        current_url = self.get_current_url()
        return "account/order-history" in current_url or "account/orders" in current_url