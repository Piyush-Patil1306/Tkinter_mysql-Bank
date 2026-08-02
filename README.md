# 🏦 Bank Management System

A simple **Bank Management System** built using **Python, Tkinter, and MySQL**. This desktop application allows users to perform basic banking operations through an interactive graphical user interface while storing account data in a MySQL database.

---

## 📌 Features

- 🆕 Create a New Bank Account
- 🔢 Auto-Generated Account Number
- 🔐 Secure Login using Account Number & PIN
- 💰 Deposit Money
- 💸 Withdraw Money
- 🔄 Transfer Money Between Accounts
- 📊 Check Account Balance
- 👤 View Account Details
- 🚪 Logout Functionality
- 🗄️ MySQL Database Integration

---

## 🛠️ Tech Stack

- **Python**
- **Tkinter**
- **MySQL**
- **mysql-connector-python**
- **VS Code**
- **Git & GitHub**

---
<img width="499" height="472" alt="image" src="https://github.com/user-attachments/assets/012c5699-7f33-4436-b451-db4766a01a95" />
<img width="349" height="276" alt="image" src="https://github.com/user-attachments/assets/3ccb8319-748a-4715-8fc9-a1332dd5594e" />
<img width="445" height="528" alt="image" src="https://github.com/user-attachments/assets/4f0a5b18-eb3a-4a14-96fc-a783762e7a30" />


## 📂 Project Structure

```
Bank/
│── Bank.py
│── README.md
```

---

## 🗃️ Database

Create a database named:

```sql
CREATE DATABASE bank;
```

Use the database:

```sql
USE bank;
```

Create the accounts table:

```sql
CREATE TABLE accounts (
    account_no VARCHAR(10) PRIMARY KEY,
    customer_name VARCHAR(100),
    pin VARCHAR(10),
    balance DECIMAL(10,2),
    phone VARCHAR(15)
);
```

---

## ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/Piyush-Patil1306/Tkinter_mysql-Bank.git
```

### Move into the project

```bash
cd Tkinter_mysql-Bank
```

### Install MySQL Connector

```bash
pip install mysql-connector-python
```

### Update Database Credentials

Open **Bank.py** and change:

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="bank"
)
```

Replace `YOUR_PASSWORD` with your MySQL password.

---

## 🚀 Run the Project

```bash
python Bank.py
```

---

## 📷 Application Features

- Create Account
- Login
- Deposit Money
- Withdraw Money
- Transfer Money
- Check Balance
- View Account Details

---

## 📚 Concepts Used

- Python Functions
- Tkinter GUI
- MySQL Database Connectivity
- SQL CRUD Operations
- Event Driven Programming
- Database Transactions
- Git Version Control

---

## 🔮 Future Improvements

- Transaction History
- Change PIN
- Delete Account
- Password Hashing
- Admin Panel
- Account Statement
- Interest Calculator
- Dark Mode UI

---

## 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

Feel free to fork the repository and submit a pull request.

---

## 👨‍💻 Author

**Piyush Patil**

GitHub: https://github.com/Piyush-Patil1306


---

⭐ If you found this project useful, consider giving it a star!
