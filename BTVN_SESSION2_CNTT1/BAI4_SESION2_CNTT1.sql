-- giải pháp 1: sửa trực tiếp → nhanh, đơn giản
-- giải pháp 2: tạo cột mới → an toàn hơn, nhiều bước
-- giải pháp 1: modify column → ưu điểm: nhanh, đơn giản, ít code → nhược điểm: có thể khóa bảng lâu với 2 triệu bản ghi
-- giải pháp 2: add column mới → ưu điểm: an toàn hơn, giảm rủi ro khi thay đổi dữ liệu → nhược điểm: nhiều bước, tốn thời gian và dung lượng lưu trữ
-- câu lệnh SQL (DDL) duy nhất mà bạn chọn để giải quyết dứt điểm vấn đề này mà không làm sập ứng dụng.
alter table users
modify column phone varchar(15);
