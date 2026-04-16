-- Sai lệch tiền bạc: Dùng DECIMAL(18,2) quá lớn so với giá trị thực tế, làm tăng chi phí xử lý và có thể gây sai lệch khi tính toán tổng tiền.
-- Lãng phí tài nguyên: Dùng VARCHAR(255) cho tên sản phẩm rất ngắn khiến tốn bộ nhớ và làm máy chủ đầy nhanh không cần thiết.
CREATE TABLE Products (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    ProductName VARCHAR(100) NOT NULL,
    Price DECIMAL(10,2) NOT NULL,
    Description VARCHAR(500)
);