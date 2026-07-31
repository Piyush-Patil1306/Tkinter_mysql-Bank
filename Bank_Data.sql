CREATE DATABASE bank;
USE bank;
CREATE TABLE accounts (
    account_no VARCHAR(12) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    pin VARCHAR(255) NOT NULL,
    balance DECIMAL(12,2) DEFAULT 0.00,
    phone VARCHAR(15),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
select * from accounts;