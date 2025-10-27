import pages
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class ProfilePage(BasePage):
    VIEW_PROFILE = (By.CSS_SELECTOR, "#view_address")
    FIELD_INPUT = (By.CSS_SELECTOR, "input[name='field_name']")
    EMAIL_VALUE=(By.XPATH,"//input[@value='tuyetmai99@gmail.com']")
    FULL_NAME=(By.XPATH,"//input[@name='fullName']")
    MOBILE_INPUT=(By.XPATH,"//input[@name='mobile']")
    CITY_SELECT=(By.XPATH,"//select[@name='cityId']")
    DISTRICT_SELECT=(By.XPATH,"//select[@name='districtId']")
    ADDRESS_INPUT=(By.XPATH,"//input[@name='address']")
    SUBMIT_BUTTON=(By.XPATH,"//button[contains(text(),'Xác nhận')]")
    SUCCESS_MESSAGE=(By.XPATH,"//p[span[normalize-space(.)='Họ tên']]")
        
    def open_profile(self):
            self.wait.until(EC.element_to_be_clickable(self.VIEW_PROFILE)).click()

    def get_username(self):
        """Trả về tên đăng nhập (readonly)"""
        return self.wait.until(EC.visibility_of_element_located(self.FIELD_INPUT)).get_attribute("value").strip()

    def get_email(self):
        """Trả về email (readonly)"""
        return self.wait.until(EC.visibility_of_element_located(self.EMAIL_VALUE)).get_attribute("value").strip()

    def set_full_name(self, full_name):
        elem = self.wait.until(EC.visibility_of_element_located(self.FULL_NAME))
        elem.clear()
        elem.send_keys(full_name)

    def set_mobile(self, mobile):
        elem = self.wait.until(EC.visibility_of_element_located(self.MOBILE_INPUT))
        elem.clear()
        elem.send_keys(mobile)

    def set_city(self, city_text):
        """Chọn tỉnh trước, nếu không có thì không làm gì"""
        city_elem = self.wait.until(EC.element_to_be_clickable(self.CITY_SELECT))
        if city_text:
            for option in city_elem.find_elements(By.TAG_NAME, "option"):
                if option.text.strip() == city_text:
                    option.click()
                    return True  # Đã chọn tỉnh thành công
        return False  # Không chọn được tỉnh

    def set_district(self, district_text, city_selected=False):
        """Tự kiểm tra nếu chưa chọn tỉnh thì bỏ qua"""
        # kiểm tra xem dropdown huyện có bị disable không
        district_elem = self.wait.until(EC.presence_of_element_located(self.DISTRICT_SELECT))
        if "disabled" in district_elem.get_attribute("outerHTML"):
            print("Dropdown huyện chưa sẵn sàng (chưa chọn tỉnh)")
            return
        if district_text:
            self.wait.until(EC.element_to_be_clickable(self.DISTRICT_SELECT))
            for option in district_elem.find_elements(By.TAG_NAME, "option"):
                if option.text.strip() == district_text:
                    option.click()
                    break

    def set_address(self, address):
        elem = self.wait.until(EC.visibility_of_element_located(self.ADDRESS_INPUT))
        elem.clear()
        elem.send_keys(address)

    def submit(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def get_success_message(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE)).text.strip()
        except:
            return ""