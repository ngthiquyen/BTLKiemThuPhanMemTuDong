from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from .base_page import BasePage

class HomePage(BasePage):
    SEARCH_BUTTON = (By.XPATH, "//a[@data-toggle='dropdown']/i[@class='fa fa-search']")
    SEARCH_BOX = (By.ID, "txtSearch")
    PRODUCT_ITEM = (By.CSS_SELECTOR, ".product-item")
    PROFILE= (By.CSS_SELECTOR, "i.fa.fa-user-o")  # icon tài khoản
    CART= (By.XPATH, "(//li[@id='cart-target'])")  # icon giỏ hàng
    
