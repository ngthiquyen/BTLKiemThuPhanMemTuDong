from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


class LoginPage(BasePage):
    # Khai báo locators
    EMAIL = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "btnSubmit")
    ERROR_MESSAGE = (By.XPATH, "//ul[contains(@class,'errors')]/li")
    SUCCESS_MESSAGE = (By.XPATH, "//p[span[normalize-space(.)='Họ tên']]")
    ACCOUNT_ICON = (By.CSS_SELECTOR, "i.fa.fa-user-o")  # icon tài khoản

    def login(self, email, password):
        self.type_text(self.EMAIL, email)
        self.type_text(self.PASSWORD, password)
        self.click(self.SUBMIT)
    
    def account_icon_click(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.ACCOUNT_ICON)).click()
        except StaleElementReferenceException:
            self.wait.until(EC.element_to_be_clickable(self.ACCOUNT_ICON)).click()

    def get_message(self):
        wait = WebDriverWait(self.driver, 5)
        # 1. Ưu tiên bắt lỗi trước
        try:
            elements = wait.until(EC.presence_of_all_elements_located(self.ERROR_MESSAGE))
            if elements:
                return "; ".join([el.text for el in elements if el.text.strip()])
        except:
            pass

        # 2. Nếu không có lỗi thì mới check success
        try:
            account_icon = wait.until(EC.element_to_be_clickable(self.ACCOUNT_ICON))
            account_icon.click()
            success_msg = wait.until(EC.presence_of_element_located(self.SUCCESS_MESSAGE))
            return success_msg.text
        except Exception:
            return "Unknown error"