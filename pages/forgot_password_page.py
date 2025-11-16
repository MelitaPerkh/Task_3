import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from locators.login_locators import LoginLocators
from pages.base_page import BasePage

class ForgotPasswordPage(BasePage):
    def go_to_recover_password(self):
        self.click_element(LoginLocators.RECOVER_PASSWORD_LINK)
    
    def input_email_for_recovery(self, email):
        email_input = (LoginLocators.EMAIL_INPUT[0], LoginLocators.EMAIL_INPUT[1])
        self.input_text(email_input, email)
    
    def click_recover_button(self):
        recover_btn = (LoginLocators.LOGIN_BUTTON[0], "//button[contains(text(), 'Восстановить')]")
        self.click_element(recover_btn)
    
    def is_password_recovery_page(self):
        return "forgot-password" in self.get_current_url()