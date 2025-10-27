import pytest
from pages.login_page import LoginPage
from tests.conftest import login_data
from utils.data_reader import DataReader
from utils.logger import logger


URL="https://debac.vn/user/signin"

@pytest.mark.module("Đăng nhập")
@pytest.mark.parametrize("row_index", range(9))  # tạo nhiều test slot, sẽ cắt sau
def test_login(driver, login_data, request, row_index):
    # Nếu index vượt quá số dòng thật thì pytest sẽ dừng (tránh lỗi)
    if row_index >= len(login_data):
        pytest.skip("Không còn dữ liệu test để chạy")

    # Lấy từng dòng dữ liệu
    row = login_data[row_index]
    page = LoginPage(driver)
    logger.info(f"Mở trang {URL}")
    page.open(URL)  # link login

    email = row.get("Email", "") or row.get("email", "")
    password = row.get("Mật khẩu", "") or row.get("password", "")
    expected = row.get("Kết quả mong muốn", "") or row.get("expected", "")

    # thực hiện login
    logger.info(f"Đăng nhập với email='{email}' và password='{password}'")
    page.login(email, password)

    # lấy kết quả thực tế
    actual = page.get_message()
    logger.info(f"Kết quả thực tế: '{actual}'")

    # tạo tên test
    test_name = f"Đăng nhập: {email}"

    # lưu thông tin cho report
    request.node.user_properties.append(("test_name", test_name))
    request.node.user_properties.append(("expected", expected))
    request.node.user_properties.append(("actual", actual))

    assert expected in actual, f"Mong muốn '{expected}', thực tế '{actual}'"
            
