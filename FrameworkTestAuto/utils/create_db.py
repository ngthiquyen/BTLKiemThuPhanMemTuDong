import sqlite3
import os



sql_file = "data/DataBase.sql"  # file script SQL 
db_file = "data/DataBase.db"    # file database SQLite sẽ tạo

# --- 1. Xóa DB cũ nếu tồn tại ---
if os.path.exists(db_file):
    os.remove(db_file)
    print(f"Database cũ đã xóa: {db_file}")

# --- 2. Kết nối SQLite ---
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# --- 3. Đọc file SQL ---
with open(sql_file, "r", encoding="utf-8") as f:
    sql_script = f.read()

# --- 4. Thực thi toàn bộ script tạo bảng & insert dữ liệu ---
try:
    cursor.executescript(sql_script)
    conn.commit()
    print("Đã tạo bảng và chèn dữ liệu từ DataBase.sql")
except sqlite3.Error as e:
    print("Lỗi khi tạo database:", e)

# --- 5. Đóng kết nối ---
conn.close()
print("Hoàn tất tạo database và cập nhật dữ liệu.")