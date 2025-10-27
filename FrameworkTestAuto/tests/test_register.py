import os
import pytest
from datetime import datetime
from pages.register_page import RegisterPage
from utils.data_reader import DataReader
from utils.logger import logger

URL="https://debac.vn/user/signup"

@pytest.mark.module("Đăng ký")
@pytest.mark.parametrize("row_index", range(15))  # tạo nhiều test slot
def test_register(driver, register_data, request, row_index):
    # Nếu index vượt quá số dòng thật thì pytest sẽ dừng (tránh lỗi)
    if row_index >= len(register_data):
        pytest.skip("Không còn dữ liệu test để chạy")

    # Lấy từng dòng dữ liệu
    row = register_data[row_index]
    page = RegisterPage(driver)
    logger.info(f"Mở trang {URL}")
    page.open(URL)

    fullname = row.get("Họ và tên", "") or row.get("fullname", "")
    email = row.get("Email", "") or row.get("email", "")
    password = row.get("Mật khẩu", "") or row.get("password", "")
    phone = str(row.get("SDT", "")) or str(row.get("phone", ""))
    expected = row.get("Kết quả mong muốn", "") or row.get("expected", "")

    # Thực hiện đăng ký
    logger.info(f"Đăng ký với fullname='{fullname}', email='{email}', password='{password}', phone='{phone}'")
    page.register(fullname, email, password, phone)

    # Kết quả thực tế
    actual = page.get_message()
    logger.info(f"Kết quả thực tế: '{actual}'")

    # Tạo tên test để ghi report
    test_name = f"Đăng ký: {fullname}"
    
    # lưu thông tin vào user_properties để hook dùng (important)
    request.node.user_properties.append(("test_name", test_name))
    request.node.user_properties.append(("expected", expected))
    request.node.user_properties.append(("actual", actual))
    
    assert expected in actual, f"Mong muốn '{expected}', thực tế '{actual}'"
    #assert_equal(expected, actual, test_name,module="Register")


