from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):
    # Khai báo locators
    FULLNAME = (By.ID, "fullName")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    PHONE = (By.ID, "mobile")
    SUBMIT = (By.ID, "btnSubmit")
    ERROR_MESSAGE = (By.XPATH, "//ul[contains(@class,'errors')]/li")
    SUCCESS_MESSAGE = (By.XPATH, "//h3[contains(text(),'Chúc mừng bạn đã đăng ký thành công')]")

    def register(self, fullname, email, password, phone):
        self.type_text(self.FULLNAME, fullname)
        self.type_text(self.EMAIL, email)
        self.type_text(self.PASSWORD, password)
        self.type_text(self.PHONE, phone)
        self.click(self.SUBMIT)

    def get_message(self):
            # Ưu tiên lấy success
        try:
            return self.get_text(self.SUCCESS_MESSAGE)
        except:
            # lấy tất cả error messages
            elements = self.driver.find_elements(*self.ERROR_MESSAGE)
            if elements:
                return "; ".join([el.text for el in elements if el.text.strip()])
            return "Unknown error"

