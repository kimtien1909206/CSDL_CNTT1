CREATE TABLE CUSTOMERS (
    CustomerID INT PRIMARY KEY,
    FullName VARCHAR(100),
    Email VARCHAR(100),
    Age INT
);
alter table CUSTOMERS
modify column FullName varchar(100) not null;
alter table CUSTOMERS
modify column Email varchar(100) not null;
alter table CUSTOMERS
modify column Age int check(Age > 0)