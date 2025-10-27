import sys
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from datetime import datetime
import os
from utils.data_reader import DataReader
from utils.logger import logger
from utils.report_writer import ReportWriter
from pytest_html import extras 


reporter = ReportWriter()  # singleton writer

def pytest_addoption(parser):
    parser.addoption(
        "--data-file",
        action="store",
        default="data/data_test.xlsx",
        help="Đường dẫn file dữ liệu test (csv, xlsx, json)"
    )
    parser.addoption(
        "--sheet-name",
        action="store",
        default=None,
        help="Tên sheet cho file Excel (nếu có)"
    )
    parser.addoption(
        "--table-name",
        action="store",
        default=None,
        help="Tên bảng cho file SQL (nếu có)"
    )

@pytest.fixture(scope="session")
def login_data(request):
    file_path = request.config.getoption("--data-file")
    sheet_name = request.config.getoption("--sheet-name")
    # Nếu là SQLite database
    if file_path.endswith(".db"):
        query = "SELECT * FROM TestLoginData"
        return DataReader.read_db(file_path, query)
    else:
        return DataReader.read_file(file_path, sheet_name)

@pytest.fixture(scope="session")
def search_data(request):
    file_path = request.config.getoption("--data-file")
    sheet_name = request.config.getoption("--sheet-name")
    # Nếu là SQLite database
    if file_path.endswith(".db"):
        query = "SELECT * FROM TestSearchData"
        return DataReader.read_db(file_path, query)
    else:
        return DataReader.read_file(file_path, sheet_name)

@pytest.fixture(scope="session")
def register_data(request):
    file_path = request.config.getoption("--data-file")
    sheet_name = request.config.getoption("--sheet-name")
    # Nếu là SQLite database
    if file_path.endswith(".db"):
        query = "SELECT * FROM TestRegisterData"
        return DataReader.read_db(file_path, query)
    else:
        return DataReader.read_file(file_path, sheet_name)

@pytest.fixture(scope="session")
def profile_data(request):
    file_path = request.config.getoption("--data-file")
    sheet_name = request.config.getoption("--sheet-name")
    # Nếu là SQLite database
    if file_path.endswith(".db"):
        query = "SELECT * FROM TestProfileData"
        return DataReader.read_db(file_path, query)
    else:
        return DataReader.read_file(file_path, sheet_name)
    
@pytest.fixture(scope="session")
def order_data(request):
    file_path = request.config.getoption("--data-file")
    sheet_name = request.config.getoption("--sheet-name")
    # Nếu là SQLite database
    if file_path.endswith(".db"):
        query = "SELECT * FROM TestOrderData"
        return DataReader.read_db(file_path, query)
    else:
        return DataReader.read_file(file_path, sheet_name)

@pytest.fixture
def driver():
    # Setup
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver  # trả driver cho test case dùng
    # Teardown
    driver.quit()

# Hook để log và lưu screenshot khi fail
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Hook này sẽ được pytest gọi sau mỗi test case.
    Mục đích:
    - Nếu test FAIL → chụp screenshot, ghi link ảnh vào Excel
    - Nếu test PASS → chỉ ghi kết quả vào Excel
    """
    outcome = yield
    rep = outcome.get_result()

    # Đọc properties đã lưu trong test (key/value)
    props = dict(item.user_properties)
    test_name = props.get("test_name", item.name)
    expected = props.get("expected", "")
    actual = props.get("actual", "")
    screenshot_path = props.get("screenshot_path", "")
    # Lấy module từ marker (nếu có) hoặc "Default"
    module = "Default"
    for mark in item.iter_markers(name="module"):
        if mark.args:
            module = mark.args[0]

    # Nếu test bị FAIL → chụp ảnh màn hình
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            screenshot_dir = os.path.join("reports", "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)

            # Đặt tên file ảnh theo tên test + timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = os.path.join(screenshot_dir, f"{item.name}_{timestamp}.png")

            try:
                driver.save_screenshot(screenshot_path)
                logger.error(f"Đã lưu screenshot: {screenshot_path}")
            except Exception as e:
                logger.error(f"Lỗi khi chụp screenshot: {e}")
                screenshot_path = ""

            # Nhúng ảnh vào pytest-html report
            if screenshot_path:
                extra = getattr(rep, "extra", [])
                extra.append(extras.image(screenshot_path))
                rep.extra = extra

            # Lưu đường dẫn ảnh để chèn vào Excel
            item.user_properties.append(("screenshot_path", screenshot_path))

    # Ghi kết quả vào Excel (dù PASS hay FAIL)
    if rep.when == "call":
        status = "PASS" if rep.passed else "FAIL"
        reporter.write_result(module, test_name, expected, actual, status, screenshot_path)

        # Ghi log ra console
        if status == "PASS":
            logger.info(f"[{module}] Test PASSED: {test_name}")
        else:
            logger.error(
                f"[{module}] Test FAILED: {test_name}\n"
                f"Expected: {expected}\n"
                f"Actual:   {actual}\n"
                f"Screenshot: {screenshot_path}"
            )
#cách chạy FAIL thì pytest-html sẽ tự động nhúng screenshot ngay trong báo cáo.
#pytest -v --html=reports/report.html --self-contained-html
