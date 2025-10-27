import pytest
from pages.search_page import SearchPage
from utils.data_reader import DataReader
from utils.logger import logger


URL="https://debac.vn/"

@pytest.mark.module("Tìm kiếm")
@pytest.mark.parametrize("row_index", range(7))  # tạo nhiều test slot
def test_search(driver, search_data, request, row_index):
    # Nếu index vượt quá số dòng thật thì pytest sẽ dừng (tránh lỗi)
    if row_index >= len(search_data):
        pytest.skip("Không còn dữ liệu test để chạy")

    # Lấy từng dòng dữ liệu
    row = search_data[row_index]
    page = SearchPage(driver)
    logger.info(f"Mở trang {URL}")
    page.open(URL)

    keyword = str(row.get("Từ khóa", "") or "").strip() or str(row.get("keyword", "") or "").strip()
    expected = str(row.get("Kết quả mong muốn") or row.get("expected") or "").strip()
    logger.info(f"Dữ liệu test dòng {row_index}: keyword='{keyword}', expected='{expected}'")
    
    # Thực hiện tìm kiếm
    logger.info("Thực hiện tìm kiếm...")
    page.search(keyword)

    # Lấy kết quả
    results = page.get_results()
    no_msg = page.get_no_result_message()
    err_msg = page.get_error_message()

    if results:
        actual = ", ".join(results)
        logger.info(f"Kết quả tìm kiếm: {actual}")
    elif no_msg:
        actual = no_msg
        logger.info(f"Thông báo không có kết quả: {actual}")
    elif err_msg:
        actual = err_msg
        logger.info(f"Thông báo lỗi: {actual}")
    else: # không có kết quả, không có thông báo lỗi
        actual = ""
        logger.info("Không có kết quả, không có thông báo lỗi.")

    test_name = f"Tìm kiếm: '{keyword}'"
    request.node.user_properties.append(("test_name", test_name))
    request.node.user_properties.append(("expected", expected))
    request.node.user_properties.append(("actual", actual))

    # So sánh
    assert expected in actual, f"Mong muốn '{expected}', thực tế '{actual}'"
    # So sánh: tất cả sản phẩm đều chứa keyword
    #assert all(keyword.lower() in item.lower() for item in results), \
        #f"Có sản phẩm không chứa từ khóa '{keyword}': {results}"
    #assert_match(expected, actual, test_name, module="Tìm kiếm")
