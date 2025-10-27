# pages/order_page.py
from socket import timeout
from time import time
from venv import logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import StaleElementReferenceException
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoAlertPresentException, TimeoutException


class OrderPage(BasePage):
    NAME = (By.NAME, "customerName")
    EMAIL = (By.NAME, "customerEmail")
    MOBILE= (By.NAME, "customerMobile")
    ADDRESS = (By.NAME, "customerAddress")
    CITY= (By.CSS_SELECTOR, "#customerCityId")
    DISTRICT= (By.CSS_SELECTOR, "#customerDistrictId")
    WARD= (By.CSS_SELECTOR, "#customerWardId")
    COUPON= (By.ID, "coupon")
    GET_COUPON= (By.ID, "getCoupon")
    PAYMENT = (By.ID, "rdPaymentMethodCod")
    DESCRIPTION= (By.XPATH, "//textarea[@name='description']")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MSG = (By.XPATH, "//h3[contains(text(), 'Chúc mừng quý khách đã đặt hàng thành công đơn hàng')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".formErrorContent")

    def fill_and_submit_form(self, name, email, phone, address, province, district, ward, payment, note):
        try:
            self.type_text(self.NAME, name)
            self.type_text(self.EMAIL, email)
            self.type_text(self.MOBILE, phone)
            self.type_text(self.ADDRESS, address)

            # --- Xử lý dropdown có load lại ---
            # --- Dropdown Tỉnh ---
            province_selected = False
            if province:
                self.select_dropdown_with_retry(self.CITY, province)
                province_selected = True
            else:
                logger.info("[INFO] Không chọn tỉnh, bỏ qua huyện và xã")

            # --- Dropdown Huyện ---
            district_selected = False
            if district and province_selected:
                self.select_dropdown_with_retry(self.DISTRICT, district, parent_locator=self.CITY)
                district_selected = True
            elif district:
                logger.info("[INFO] Có giá trị huyện nhưng không có tỉnh, bỏ qua huyện")

            # --- Dropdown Xã ---
            if ward and district_selected:
                self.select_dropdown_with_retry(self.WARD, ward, parent_locator=self.DISTRICT)
            elif ward:
                logger.info("[INFO] Có giá trị xã nhưng không chọn huyện, bỏ qua xã")

            # --- Radio button ---
            self.select_radio_button(payment)
            self.wait.until(EC.element_to_be_clickable(self.DESCRIPTION))

            # --- Ghi chú ---
            if note:
                self.type_text(self.DESCRIPTION, note)

            # --- Gửi đơn ---
            self.wait.until(EC.element_to_be_clickable(self.SUBMIT)).click()

        except Exception as e:
            logger.error(f"[ERROR] Lỗi khi điền form: {e}")
            raise e
        logger.info(f"--- Điền form: {name}, {email}, {phone}, {address}")
        logger.info(f"--- Chọn tỉnh: {province}, huyện: {district}, xã: {ward}")
        logger.info(f"--- Chọn phương thức: {payment}, ghi chú: {note}")

    # --- Dropdown với retry và kiểm tra parent ---
    def select_dropdown_with_retry(self, locator, text, parent_locator=None, retries=3):
        if not text:
            logger.info(f"[INFO] Không chọn {locator}, bỏ qua")
            return

        # Nếu có parent, kiểm tra parent đã được chọn chưa
        if parent_locator:
            try:
                parent_dropdown = self.wait.until(EC.presence_of_element_located(parent_locator))
                selected_option = Select(parent_dropdown).first_selected_option.text
                if not selected_option.strip():  # bỏ khoảng trắng
                    logger.info(f"[INFO] Bỏ qua {locator} vì parent chưa chọn")
                    return
            except Exception:
                logger.info(f"[INFO] Không thể đọc parent {parent_locator}, bỏ qua {locator}")
                return

        for i in range(retries):
            try:
                dropdown = self.wait.until(EC.element_to_be_clickable(locator))
                Select(dropdown).select_by_visible_text(text)
                return
            except StaleElementReferenceException:
                logger.info(f"[WARN] Stale element ở {locator}, thử lại lần {i+1}")
        raise Exception(f"Không thể chọn giá trị '{text}' trong {locator}")

    # --- Xử lý radio button (ẩn hoặc bị che) ---
    def select_radio_button(self, payment_text):
        # Lấy tất cả các label chứa radio
        labels = self.driver.find_elements(By.CSS_SELECTOR, "label")
        for label in labels:
            if payment_text.lower() in label.text.strip().lower():
                # Tìm input radio bên trong label
                radio = label.find_element(By.CSS_SELECTOR, "input[type='radio']")
                self.driver.execute_script("arguments[0].click();", radio)
                logger.info(f"Đã chọn radio: {payment_text}")
                return
        raise Exception(f"Không tìm thấy radio có text: {payment_text}")

    def type_text(self, locator, text, retries=3):
        for i in range(retries):
            try:
                el = self.wait.until(EC.element_to_be_clickable(locator))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", el)
                el.clear()
                el.send_keys(text)
                return
            except Exception as e:
                logger.info(f"[WARN] Không thể nhập {text} vào {locator}, thử lại lần {i+1}: {e}")
        raise Exception(f"Không thể nhập vào trường {locator}")
    
    def get_result(self):
        wait = WebDriverWait(self.driver, 5)
        try:
            elements = wait.until(EC.presence_of_all_elements_located(self.ERROR_MESSAGE))
            if elements:
                return "; ".join([el.text for el in elements if el.text.strip()])
        except:
            pass

        try:
            el = self.find(self.SUCCESS_MSG)
            return el.text.strip() if el else ""
        except:
            return ""
        
    def get_final_result(self):
        # Thiết lập thời gian chờ ngắn để kiểm tra alert (vd: 3 giây)
        short_wait = WebDriverWait(self.driver, 3) 
        
        try:
            # Chờ alert xuất hiện
            alert = short_wait.until(EC.alert_is_present())
            
            # Lấy text của alert
            alert_text = alert.text
            
            # Chấp nhận alert
            alert.accept()
            
            # Trả về text của alert
            return alert_text
            
        except TimeoutException:
            # Không có alert sau 3s, tiếp tục lấy text từ trang
            
            # Kiểm tra thông báo lỗi trước
            try:
                elements = self.wait.until(EC.presence_of_all_elements_located(self.ERROR_MESSAGE))
                if elements:
                    return "; ".join([el.text for el in elements if el.text.strip()])
            except TimeoutException:
                pass # Không có lỗi, tiếp tục tìm thông báo thành công
                
            # Kiểm tra thông báo thành công
            try:
                el = self.wait.until(EC.presence_of_element_located(self.SUCCESS_MSG))
                return el.text.strip() if el else ""
            except TimeoutException:
                return "Không tìm thấy kết quả hoặc thông báo" 