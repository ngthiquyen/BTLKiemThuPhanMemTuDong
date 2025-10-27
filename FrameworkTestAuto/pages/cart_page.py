# pages/cart_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class CartPage(BasePage):
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, ".btn-checkout")

    def go_to_checkout(self):
        self.wait = WebDriverWait(self.driver, 10)
        self.wait.until(EC.presence_of_element_located(self.CHECKOUT_BUTTON)).click()
