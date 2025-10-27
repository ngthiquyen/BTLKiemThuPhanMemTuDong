import os
from openpyxl.styles import Font
from openpyxl import Workbook, load_workbook
from datetime import datetime

class ReportWriter:
    def __init__(self, filename="reports/test_report.xlsx"):
        self.filename = filename
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        if not os.path.exists(filename):
            wb = Workbook()
            wb.remove(wb.active)  # xóa sheet mặc định
            wb.save(filename)

    def write_result(self, module, test_name, expected, actual, status, screenshot=""):
        wb = load_workbook(self.filename)

        # Nếu sheet chưa có → tạo mới và thêm header
        if module not in wb.sheetnames:
            ws = wb.create_sheet(module)
            ws.append(["Thời gian", "Tên test", "Expected", "Actual", "Kết quả", "Screenshot"])
        else:
            ws = wb[module]
        # Ghi kết quả test
        ws.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            str(test_name),
            str(expected),
            str(actual),
            str(status),
            ""
        ])

        # Nếu có ảnh thì gắn hyperlink tuyệt đối
        if screenshot and os.path.exists(screenshot):
            abs_path = os.path.abspath(screenshot)
            cell = ws.cell(row=ws.max_row, column=6)
            cell.value = "Xem ảnh"
            cell.hyperlink = abs_path
            cell.font = Font(color="0000FF", underline="single")

        wb.save(self.filename)
