create table customers (
    customerid int primary key,
    fullname varchar(100) not null
);
create table orders (
    orderid int primary key,
    orderdate date,
    totalamount decimal(10,2) not null,
    customerid int not null,
    foreign key (customerid) references customers(customerid)
);