CREATE TABLE TestLoginData (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    password TEXT,
    expected TEXT
);
INSERT INTO TestLoginData (email, password, expected)
VALUES
('', '', 'Bạn chưa nhập email; Bạn chưa nhập Mật khẩu'),
('tuyetmai99@gmail.com', '', 'Bạn chưa nhập Mật khẩu'),
('', 'tuyetmai99', 'Bạn chưa nhập email'),
('tuyetmai99@gmail.com', 'tuyetmai', 'Tên đăng nhập hoặc mật khẩu không chính xác'),
('tuyetmai99@gmail', 'tuyetmai99', 'Tên đăng nhập hoặc mật khẩu không chính xác'),
('tuyetmai99gmail.com', 'tuyetmai99', 'Tên đăng nhập hoặc mật khẩu không chính xác'),
('tuyetmai99@.com', 'tuyetmai99', 'Tên đăng nhập hoặc mật khẩu không chính xác'),
('tuyetmai@gmail', 'tuyetmai99', 'Tên đăng nhập hoặc mật khẩu không chính xác'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Họ tên: Đinh Thị Tuyết Mai');

CREATE TABLE TestRegisterData (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT,
    email TEXT,
    password TEXT,
    phone TEXT,
    expected TEXT
);
INSERT INTO TestRegisterData (fullname, email, password, phone, expected)
VALUES
('', 'tuyetmai99@gmail.com', 'tuyetmai99', '0981485287', 'Bạn chưa nhập Tên đầy đủ'),
('Đinh Thị Tuyết Mai', '', 'tuyetmai99', '0981485287', 'Bạn chưa nhập Email'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', '', '0981485287', 'Bạn chưa nhập Mật khẩu'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyetmai99', '', 'Bạn chưa nhập số điện thoại'),
('1', 'tuyetmai99@gmail.com', 'tuyetmai99', '0981485287', 'Họ và tên không hợp lệ'),
('Tuyết Mai @', 'tuyetmai99@gmail.com', 'tuyetmai99', '0981485287', 'Họ và tên không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99gmail.com', 'tuyetmai99', '0981485287', 'Địa chỉ email không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@.com', 'tuyetmai99', '0981485287', 'is not a valid hostname for the email address'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail', 'tuyetmai99', '0981485287', 'is not a valid hostname for the email address'),
('Đinh Thị Tuyết Mai', '@gmail.com', 'tuyetmai99', '0981485287', 'Địa chỉ email không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyetmai99', '09814852', 'Số điện thoại không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyetmai99', '098148528778', 'Số điện thoại không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyetmai99', '09814852a', 'Số điện thoại không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyetmai99', '098148528@', 'Số điện thoại không hợp lệ'),
('Đinh Thị Tuyết Mai', 'tuyetmai99@gmail.com', 'tuyet', '0981485287', 'Mật khẩu phải có từ 6 kí tự trở lên');

CREATE TABLE TestSearchData (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword TEXT,
    expected TEXT
);
INSERT INTO TestSearchData (keyword, expected) VALUES
('Dây chuyền bạc cánh thiên thần tim vương miện BA', 'Dây chuyền bạc cánh thiên thần tim vương miện BA'),
('Dây chuyền', 'Dây chuyền'),
('Laptop', ''),
('', 'Vui lòng nhập từ khóa'),
('!', ''),
('KHUYÊN TAI NỤ BẠC 925 TRĂNG SAO TRƠN MINI Z33', 'Khuyên tai nụ bạc 925 trăng sao trơn mini Z33'),
('Lắc tay bạc đôi', 'Lắc tay bạc đôi');

CREATE TABLE TestProfileData (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    password TEXT,
    fullname TEXT,
    phone TEXT,
    province TEXT,
    district TEXT,
    address TEXT,
    expected TEXT
);

INSERT INTO TestProfileData (email, password, fullname, phone, province, district, address, expected) VALUES
('tuyetmai99@gmail.com', 'tuyetmai99', 'Lý Thị Tuyết Mai', '0392222a', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Số điện thoại sai'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Lý Thị Tuyết Mai', '', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Số điện thoại không được bỏ trống'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Lý Thị Tuyết Mai', '0932221278912', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Số điện thoại sai'),
('tuyetmai99@gmail.com', 'tuyetmai99', '', '0932221278912', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Họ và tên không được bỏ trống'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Lý Thị Tuyết Mai @', '0932221278912', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Họ tên: Lý Thị Tuyết Mai @'),
('tuyetmai99@gmail.com', 'tuyetmai99', '1', '0932221278912', 'Hưng Yên', 'Huyện Khoái Châu', 'Lãnh Điển', 'Họ tên: 1'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Lý Thị Tuyết Mai', '0932221278912', '', 'Huyện Khoái Châu', 'Lãnh Điển', 'Chưa chọn Tỉnh'),
('tuyetmai99@gmail.com', 'tuyetmai99', 'Hoàng Văn Minh', '0983188673', 'Bình Dương', 'Thành phố Thủ Dầu Một', 'Lãnh Điển', 'Họ tên: Hoàng Văn Minh');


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
