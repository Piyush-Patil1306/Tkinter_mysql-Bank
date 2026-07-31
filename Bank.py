import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="PIYUSH",
    database="bank"
)

cursor = db.cursor()

def create_account():

    print("\n========== CREATE ACCOUNT ==========\n")

    name = input("Enter Name            : ")
    phone = input("Enter Phone Number    : ")

    while True:
        pin = input("Create 4-digit PIN    : ")
        confirm_pin = input("Confirm PIN           : ")

        if pin == confirm_pin:
            break
        else:
            print("\nPINs do not match! Please try again.\n")

    balance = float(input("Initial Deposit       : "))

    
    cursor.execute("SELECT MAX(account_no) FROM accounts")
    result = cursor.fetchone()

    if result[0] is None:
        account_no = "100000"
    else:
        account_no = str(int(result[0]) + 1)

    sql = """
    INSERT INTO accounts
    (account_no, customer_name, pin, balance, phone)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (account_no, name, pin, balance, phone)

    cursor.execute(sql, values)
    db.commit()

    print("\n===================================")
    print(" Account Created Successfully!")
    print(f" Your New Account Number : {account_no}")
    print(" Keep this account number safe.")
    print("===================================\n")

