import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from locators.login_locators import LoginLocators
from pages.base_page import BasePage

class LoginPage(BasePage):
    def login(self, email, password):
        self.input_text(LoginLocators.EMAIL_INPUT, email)
        self.input_text(LoginLocators.PASSWORD_INPUT, password)
        self.click_element(LoginLocators.LOGIN_BUTTON)
    
    def is_login_page(self):
        return "login" in self.get_current_url()
    
    def go_to_login_from_main(self):
        login_button = ('xpath', "//button[contains(text(), 'Войти в аккаунт')]")
        self.click_element(login_button)