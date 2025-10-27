import sqlite3

db_file = "data/DataBase.db"

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# --- 1. Xóa bảng cũ nếu đã tồn tại ---
cursor.execute("DROP TABLE IF EXISTS TestOrderData;")

# --- 2. Tạo lại bảng mới (bản bạn muốn cập nhật) ---
cursor.executescript("""
CREATE TABLE TestOrderData( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword TEXT,
    name TEXT,
    email TEXT,
    phone TEXT,
    address TEXT,
    province TEXT,
    district TEXT,
    ward TEXT,
    payment TEXT,
    discount TEXT,
    note TEXT,
    expected TEXT
);

INSERT INTO TestOrderData (keyword, name, email, phone, address, province, district, ward, payment, discount, note, expected) VALUES
('Khuyên nụ','', 'tuyetmai99@gmail.com', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', 'fffff', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '0981485287', '', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '0981485287', 'Thôn Nhân Hòa', '', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', '', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', '', 'Thanh toán tại nhà', '', '', 'Trường này bắt buộc'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Địa chỉ email không hợp lệ'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@.com', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Địa chỉ email không hợp lệ'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99gmail.com', '0981485287', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Địa chỉ email không hợp lệ'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '09814852a', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Số điện thoại sai'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '0981485287@', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Số điện thoại sai'),
('Khuyên nụ','Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '098148528777', 'Thôn Nhân Hòa', 'Bắc Cạn', 'Huyện Ba Bể', 'Xã Quảng Khê', 'Thanh toán tại nhà', '', '', 'Số điện thoại sai');
""")

conn.commit()
conn.close()

print("Bảng TestOrderData đã được cập nhật lại thành công.")
