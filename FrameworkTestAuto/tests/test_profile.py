import pytest
import pandas as pd
from pages.profile_page import ProfilePage
from utils.data_reader import DataReader
from pages.login_page import LoginPage
from utils.logger import logger

URL = "https://debac.vn/user/signin"  

@pytest.mark.module("Hồ sơ")
@pytest.mark.parametrize("row_index", range(8))  # tạo nhiều test slot
def test_profile(driver, profile_data, request, row_index):
    # Nếu index vượt quá số dòng thật thì pytest sẽ dừng (tránh lỗi)
    if row_index >= len(profile_data):
        pytest.skip("Không còn dữ liệu test để chạy")

    # Lấy từng dòng dữ liệu
    row = profile_data[row_index]
    # Đăng nhập tài khoản
    login = LoginPage(driver)
    profile = ProfilePage(driver)
    logger.info(f"Mở trang {URL}")
    driver.get(URL)
    
    login.login(row["email"], row["password"])
    logger.info("Đăng nhập thành công, mở trang hồ sơ")
    login.account_icon_click()

    # Cập nhật hồ sơ
    fullname = row.get("Họ và tên", "") or row.get("fullname", "")
    mobile = row.get("Số điện thoại", "") or row.get("phone", "")
    city = row.get("Tỉnh", "") or row.get("city", "")
    district = row.get("Huyện", "") or row.get("district", "")
    address = row.get("Địa chỉ", "") or row.get("address", "")
    expected = row.get("Kết quả mong muốn", "") or row.get("expected", "")

    profile.open_profile()
    profile.set_full_name(str(fullname).strip())
    profile.set_mobile(str(mobile).strip())
    profile.set_city(str(city).strip())
    profile.set_district(str(district).strip())
    profile.set_address(str(address).strip())
    profile.submit()
    logger.info("Cập nhật hồ sơ thành công")

    actual = profile.get_success_message()
    logger.info(f"Kết quả thực tế: '{actual}'")
    expected = str(row.get("Kết quả mong muốn") or row.get("expected") or "").strip() 

    # Ghi thông tin vào user_properties
    request.node.user_properties.append(("test_name", f"Profile: {row.get('Họ và tên')}"))
    request.node.user_properties.append(("expected", expected))
    request.node.user_properties.append(("actual", actual))

    assert expected in actual, f"Mong muốn '{expected}', thực tế '{actual}'"
    #assert_equal(expected, actual, f"Profile update: {row.get('Họ và tên')}", module="Hồ sơ")
