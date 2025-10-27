from socket import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from pages.base_page import BasePage
class SearchPage(BasePage):
    def __init__(self, driver):
        self.driver = driver
        # locator có thể chỉnh theo UI thật
        self.search_button = (By.XPATH, "//a[@data-toggle='dropdown']/i[@class='fa fa-search']")  
        self.search_input = (By.XPATH, "//input[@id='txtSearch']")  
        self.result_items = (By.XPATH, "//div[@class='product-info clearfix']//a//h2")
        self.ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".add-to-cart")
        self.CART_ICON = (By.XPATH, "(//li[@id='cart-target'])[1]")
        self.no_result_message = (By.XPATH, "//div[contains(@class,'no-result')]")
        self.error_message = (By.XPATH, "//div[contains(@class,'error')]")
        self.img_product = (By.CSS_SELECTOR, ".product-image img")

    def open(self, url):
        self.driver.get(url)

    def search(self, keyword):
        # 1. Bấm nút tìm kiếm để hiển thị ô input
        self.driver.find_element(*self.search_button).click()

        # 2. Chờ ô input hiện
        input_box = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.search_input)
        )

        # 3. Nhập từ khóa
        input_box.clear()
        input_box.send_keys(keyword)
        input_box.send_keys(Keys.ENTER)

    def get_results(self):
        """Trả về list kết quả sản phẩm nếu có, nếu không thì [].
        Có retry để tránh lỗi StaleElementReferenceException
        """
        attempts = 3
        for i in range(attempts):
            try:
                elements = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_all_elements_located(self.result_items)
                )
                results = [el.text.strip() for el in elements if el.text.strip()]
                if results:
                    return results
                else:
                    return []   # Không có sản phẩm
            except StaleElementReferenceException:
                if i == attempts - 1:
                    return []  # thử 3 lần vẫn fail → trả về []
            except Exception:
                return []  # fallback khi không tìm thấy
        return []
    
    def search_and_add_product(self, keyword, timeout=15):
        wait = WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException])

        # Mở ô tìm kiếm
        wait.until(EC.element_to_be_clickable(self.search_button)).click()

        # Nhập từ khóa
        search_box = wait.until(EC.visibility_of_element_located(self.search_input))
        search_box.clear()
        search_box.send_keys(keyword)
        search_box.send_keys(Keys.ENTER)

        # Chờ sản phẩm hiển thị
        wait.until(EC.presence_of_all_elements_located(self.img_product))

        try:
            # Đảm bảo phần tử đầu tiên có thể click
            first_item = wait.until(EC.element_to_be_clickable(self.img_product))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", first_item)
            self.driver.execute_script("arguments[0].click();", first_item)
        except Exception as e:
            print(f"[WARN] Không thể click sản phẩm đầu tiên: {e}")
            return

        # Chờ nút Add to cart xuất hiện & có thể click
        wait.until(EC.presence_of_element_located(self.ADD_TO_CART_BUTTON))
        add_btn = wait.until(EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON))
        self.driver.execute_script("arguments[0].click();", add_btn)

        # Cuối cùng, mở giỏ hàng
        cart_icon = wait.until(EC.element_to_be_clickable(self.CART_ICON))
        self.driver.execute_script("arguments[0].click();", cart_icon)

    def get_no_result_message(self):
        try:
            return self.driver.find_element(*self.no_result_message).text.strip()
        except:
            return ""

    def get_error_message(self):
        try:
            return self.driver.find_element(*self.error_message).text.strip()
        except:
            return ""
