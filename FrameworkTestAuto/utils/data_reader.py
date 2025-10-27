import os
import pandas as pd
import json
import numpy as np
import sqlite3
from openpyxl import load_workbook

class DataReader:
    def read_file(file_path, sheet_name=None, table_name=None):
        """Tự động đọc file Excel, CSV hoặc JSON"""
        ext = os.path.splitext(file_path)[-1].lower()

        if ext in [".xlsx", ".xls"]:
            return DataReader.read_excel(file_path, sheet_name)
        elif ext == ".csv":
            return DataReader.read_csv(file_path)
        elif ext == ".json":
            return DataReader.read_json(file_path)
        elif ext == ".sql":
            return DataReader.read_sql(file_path, table_name)
        else:
            raise ValueError(f"Định dạng file không được hỗ trợ: {ext}")
        
    @staticmethod
    def read_csv(file_path):
        df = pd.read_csv(file_path, dtype=str)  # đọc tất cả cột là chuỗi
        df = df.replace({np.nan: ""})           # thay NaN bằng chuỗi rỗng
        return df.to_dict(orient="records")

    @staticmethod
    def read_excel(filepath, sheet_name=0):
        wb = load_workbook(filepath, data_only=True)
        ws = wb[wb.sheetnames[sheet_name] if isinstance(sheet_name, int) else sheet_name]

        data = list(ws.values)
        headers = [str(h).strip() for h in data[0]]
        records = []

        for row in data[1:]:
            record = {}
            for i, cell in enumerate(row):
                if cell is None or str(cell).strip().lower() in ["nan", "none"]:
                    record[headers[i]] = ""
                else:
                    record[headers[i]] = str(cell).strip()
            records.append(record)

        return records

    @staticmethod
    def read_txt(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f.readlines()]

    @staticmethod
    def read_json(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    
    @staticmethod
    def read_sql(sql_file_path, table_name=None):
        # Tạo database tạm trong RAM
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()

        # Đọc toàn bộ nội dung file .sql
        with open(sql_file_path, "r", encoding="utf-8") as f:
            sql_script = f.read()

        # Thực thi script (tạo bảng và chèn dữ liệu)
        cursor.executescript(sql_script)

        # Nếu không chỉ định bảng, tự động lấy bảng đầu tiên
        if not table_name:
            tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
            if tables.empty:
                conn.close()
                raise ValueError("Không có bảng nào trong file SQL.")
            table_name = tables["name"][0]

        # Đọc dữ liệu từ bảng được chọn
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

        conn.close()
        return df
    @staticmethod
    def read_db(db_path, query):
        """
        Đọc dữ liệu từ SQLite database.
        db_path: đường dẫn file .db hoặc .sql đã được sqlite3 tạo.
        query: câu SQL SELECT
        Trả về: list of dict
        """
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query(query, conn)
        df.columns = df.columns.str.strip().str.lower()
        conn.close()
        return df.to_dict(orient="records")
