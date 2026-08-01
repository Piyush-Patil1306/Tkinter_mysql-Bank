CREATE DATABASE bank;
USE bank;
CREATE TABLE accounts (
    account_no VARCHAR(12) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    pin VARCHAR(4) NOT NULL,
    balance DECIMAL(12,2) DEFAULT 0,
    phone VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);