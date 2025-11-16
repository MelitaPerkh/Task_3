from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException 

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://stellarburgers.education-services.ru/"
    
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Can't find element by locator {locator}"
        )
    
    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Can't find elements by locator {locator}"
        )
    
    def go_to_site(self):
        return self.driver.get(self.base_url)
    
    def click_element(self, locator, timeout=10):
        """Улучшенный метод клика с обработкой перекрытых элементов"""
        element = self.find_element(locator)
        
        try:
            # Пробуем обычный клик
            element.click()
        except ElementClickInterceptedException:
            # Если элемент перекрыт, ждем и пробуем через JavaScript
            import time
            time.sleep(2)
            self.driver.execute_script("arguments[0].click();", element)
    
    def wait_for_element_clickable(self, locator, timeout=10):
        """Ожидание пока элемент станет кликабельным"""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def click_element_safe(self, locator, timeout=10):
        """Безопасный клик с ожиданием кликабельности"""
        element = self.wait_for_element_clickable(locator, timeout)
        self.click_element(locator, timeout)
    
    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def get_current_url(self):
        return self.driver.current_url