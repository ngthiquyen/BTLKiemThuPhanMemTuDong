import pytest
import pandas as pd
from utils.data_reader import DataReader
from pages.cart_page import CartPage
from pages.order_page import OrderPage
from pages.search_page import SearchPage
from utils import logger
from utils.logger import logger

URL="https://debac.vn/"  

@pytest.mark.module("Đặt hàng")
@pytest.mark.parametrize("row_index", range(15))  # tạo nhiều test slot
def test_order(driver, order_data, request, row_index):
    # Nếu index vượt quá số dòng thật thì pytest sẽ dừng (tránh lỗi)
    if row_index >= len(order_data):
        pytest.skip("Không còn dữ liệu test để chạy")

    # Lấy từng dòng dữ liệu
    row = order_data[row_index]
    search = SearchPage(driver)
    cart = CartPage(driver)
    order = OrderPage(driver)
    logger.info(f"Mở trang {URL}")
    driver.get(URL)

    # Tìm kiếm sản phẩm và thêm sản phẩm vào giỏ hàng và đi đến trang thanh toán
    keyword=str(row.get("Tên sản phẩm", "") or row.get("keyword", "") or "").strip()
    search.search_and_add_product(keyword)
    logger.info(f"Thêm sản phẩm '{keyword}' vào giỏ hàng")
    cart.go_to_checkout()
    logger.info("Chuyển đến trang thanh toán")

    # Điền form đặt hàng
    order.fill_and_submit_form(
        name=str(row.get("Họ và tên", "") or row.get("name", "") or "").strip(),
        email=str(row.get("Email", "") or row.get("email", "") or "").strip(),
        phone=str(row.get("Số điện thoại", "") or row.get("phone", "") or "").strip(),
        address=str(row.get("Địa chỉ", "") or row.get("address", "") or "").strip(),
        province=str(row.get("Tỉnh", "") or row.get("province", "") or "").strip(),
        district=str(row.get("Huyện", "") or row.get("district", "") or "").strip(),
        ward=str(row.get("Xã", "") or row.get("ward", "") or "").strip(),
        payment=str(row.get("Phương thức thanh toán", "") or row.get("payment", "") or "").strip(),
        note=str(row.get("Ghi chú", "") or row.get("note", "") or "").strip()
    )
    logger.info("Đã điền và gửi form đặt hàng")
    
    expected = str(row.get("Kết quả mong muốn", "") or row.get("expected", "") or "").strip()
    logger.info(f"Kết quả mong muốn: '{expected}'")
    # Lấy kết quả hiển thị
    actual = order.get_final_result()
    logger.info(f"Kết quả thực tế: '{actual}'")

    request.node.user_properties.append(("test_name", f"Đặt hàng: {row.get('Tên sản phẩm') or row.get('keyword', '')}"))
    request.node.user_properties.append(("expected", expected))
    request.node.user_properties.append(("actual", actual))
    
    assert expected in actual, f"Mong muốn '{expected}', thực tế '{actual}'"
    #assert_equal(expected, actual, f"Đặt hàng: {row['Tên sản phẩm']}", module="Đặt hàng")