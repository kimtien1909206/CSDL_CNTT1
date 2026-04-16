-- order_id → int → primary key, auto_increment → mã đơn hàng, không trùng
-- order_date → date → default current_date → nếu không nhập thì tự lấy ngày hiện tại
-- total_amount → decimal(10,2) → not null → lưu tổng tiền, bắt buộc nhập
-- customer_id → int → not null, foreign key → liên kết với bảng customers  
create database shop_db;
use shop_db;
create table customers (
    customer_id int auto_increment primary key,
    customer_name varchar(100) not null
);
create table orders (
    order_id int auto_increment primary key,
    order_date date,
    total_amount decimal(10,2) not null,
    customer_id int not null,
    foreign key (customer_id)
    references customers(customer_id)
);
