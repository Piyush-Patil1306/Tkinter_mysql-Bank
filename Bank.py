import tkinter as tk
from tkinter import messagebox
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="PIYUSH",
    database="bank"
)

cursor = db.cursor()

root = tk.Tk()
root.title("Bank Management System")
root.geometry("500x450")
root.resizable(False, False)


def create_account():

    window = tk.Toplevel(root)
    window.title("Create Account")
    window.geometry("400x420")
    window.resizable(False, False)

    tk.Label(window, text="CREATE ACCOUNT", font=("Arial", 16, "bold")).pack(pady=15)

    tk.Label(window, text="Name").pack()
    name_entry = tk.Entry(window, width=30)
    name_entry.pack()

    tk.Label(window, text="Phone Number").pack()
    phone_entry = tk.Entry(window, width=30)
    phone_entry.pack()

    tk.Label(window, text="Create PIN").pack()
    pin_entry = tk.Entry(window, show="*", width=30)
    pin_entry.pack()

    tk.Label(window, text="Confirm PIN").pack()
    confirm_entry = tk.Entry(window, show="*", width=30)
    confirm_entry.pack()

    tk.Label(window, text="Initial Deposit").pack()
    balance_entry = tk.Entry(window, width=30)
    balance_entry.pack()

    def save():

        name = name_entry.get()
        phone = phone_entry.get()
        pin = pin_entry.get()
        confirm = confirm_entry.get()
        balance = balance_entry.get()

        if name == "" or phone == "" or pin == "" or confirm == "" or balance == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        if pin != confirm:
            messagebox.showerror("Error", "PINs do not match")
            return

        try:
            balance = float(balance)
        except:
            messagebox.showerror("Error", "Invalid Balance")
            return

        cursor.execute("SELECT MAX(account_no) FROM accounts")
        result = cursor.fetchone()

        if result[0] is None:
            account_no = "100001"
        else:
            account_no = str(int(result[0]) + 1)

        sql = """
        INSERT INTO accounts
        (account_no, customer_name, pin, balance, phone)
        VALUES (%s,%s,%s,%s,%s)
        """

        values = (
            account_no,
            name,
            pin,
            balance,
            phone
        )

        cursor.execute(sql, values)
        db.commit()

        messagebox.showinfo(
            "Success",
            f"Account Created Successfully!\n\nYour Account Number : {account_no}"
        )

        window.destroy()

    tk.Button(
        window,
        text="Create Account",
        width=20,
        command=save
    ).pack(pady=20)


def login():

    window = tk.Toplevel(root)
    window.title("Login")
    window.geometry("350x250")
    window.resizable(False, False)

    tk.Label(window, text="LOGIN", font=("Arial", 16, "bold")).pack(pady=20)

    tk.Label(window, text="Account Number").pack()
    account_entry = tk.Entry(window, width=30)
    account_entry.pack()

    tk.Label(window, text="PIN").pack()
    pin_entry = tk.Entry(window, show="*", width=30)
    pin_entry.pack()



    def verify():

        account = account_entry.get()
        pin = pin_entry.get()

        cursor.execute(
            """
            SELECT customer_name
            FROM accounts
            WHERE account_no=%s AND pin=%s
            """,
            (account, pin)
        )

        user = cursor.fetchone()

        if user:
            messagebox.showinfo("Success", f"Welcome {user[0]}")
            window.destroy()
            dashboard(account, user[0])

        else:
            messagebox.showerror(
                "Error",
                "Invalid Account Number or PIN"
                
            )
    tk.Button(
    window,
    text="Login",
    width=20,
    command=verify).pack(pady=20)

def dashboard(account_no, name):

    dash = tk.Toplevel(root)
    dash.title("Dashboard")
    dash.geometry("450x500")
    dash.resizable(False, False)

    tk.Label(
        dash,
        text="BANK DASHBOARD",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Label(
        dash,
        text=f"Welcome, {name}",
        font=("Arial", 12)
    ).pack()

    tk.Label(
        dash,
        text=f"Account Number : {account_no}",
        font=("Arial", 11)
    ).pack(pady=5)

    def check_balance():

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_no=%s",
            (account_no,)
        )

        balance = cursor.fetchone()[0]

        messagebox.showinfo(
            "Balance",
            f"Current Balance : ₹{balance}"
        )

    def deposit():

        window = tk.Toplevel(dash)
        window.title("Deposit")
        window.geometry("300x200")

        tk.Label(window, text="Enter Amount").pack(pady=10)

        amount_entry = tk.Entry(window)
        amount_entry.pack()

        def save():

            try:
                amount = float(amount_entry.get())

                if amount <= 0:
                    raise ValueError

            except:
                messagebox.showerror("Error", "Invalid Amount")
                return

            cursor.execute(
                """
                UPDATE accounts
                SET balance=balance+%s
                WHERE account_no=%s
                """,
                (amount, account_no)
            )

            db.commit()

            messagebox.showinfo(
                "Success",
                "Money Deposited Successfully"
            )

            window.destroy()

        tk.Button(
            window,
            text="Deposit",
            width=15,
            command=save
        ).pack(pady=20)

    def withdraw():

        window = tk.Toplevel(dash)
        window.title("Withdraw")
        window.geometry("300x200")

        tk.Label(window, text="Enter Amount").pack(pady=10)

        amount_entry = tk.Entry(window)
        amount_entry.pack()

        def save():

            try:
                amount = float(amount_entry.get())

                if amount <= 0:
                    raise ValueError

            except:
                messagebox.showerror("Error", "Invalid Amount")
                return

            cursor.execute(
                "SELECT balance FROM accounts WHERE account_no=%s",
                (account_no,)
            )

            balance = cursor.fetchone()[0]

            if amount > balance:
                messagebox.showerror(
                    "Error",
                    "Insufficient Balance"
                )
                return

            cursor.execute(
                """
                UPDATE accounts
                SET balance=balance-%s
                WHERE account_no=%s
                """,
                (amount, account_no)
            )

            db.commit()

            messagebox.showinfo(
                "Success",
                "Withdrawal Successful"
            )

            window.destroy()

    tk.Button(
        dash,
        text="Check Balance",
        width=25,
        command=check_balance
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Deposit",
        width=25,
        command=deposit
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Withdraw",
        width=25,
        command=withdraw
    ).pack(pady=6)




    tk.Button(
        dash,
        text="Logout",
        width=25,
        command=dash.destroy
    ).pack(pady=20)

    def transfer():

        window = tk.Toplevel(dash)
        window.title("Transfer Money")
        window.geometry("320x250")

        tk.Label(window, text="Receiver Account Number").pack(pady=5)
        receiver_entry = tk.Entry(window)
        receiver_entry.pack()

        tk.Label(window, text="Amount").pack(pady=5)
        amount_entry = tk.Entry(window)
        amount_entry.pack()

        def send():

            receiver = receiver_entry.get()

            try:
                amount = float(amount_entry.get())

                if amount <= 0:
                    raise ValueError

            except:
                messagebox.showerror("Error", "Invalid Amount")
                return

            if receiver == account_no:
                messagebox.showerror(
                    "Error",
                    "Cannot transfer to same account"
                )
                return

            cursor.execute(
                "SELECT balance FROM accounts WHERE account_no=%s",
                (account_no,)
            )

            balance = cursor.fetchone()[0]

            if amount > balance:
                messagebox.showerror(
                    "Error",
                    "Insufficient Balance"
                )
                return

            cursor.execute(
                "SELECT * FROM accounts WHERE account_no=%s",
                (receiver,)
            )

            if cursor.fetchone() is None:
                messagebox.showerror(
                    "Error",
                    "Receiver Account Not Found"
                )
                return

            try:

                cursor.execute(
                    """
                    UPDATE accounts
                    SET balance=balance-%s
                    WHERE account_no=%s
                    """,
                    (amount, account_no)
                )

                cursor.execute(
                    """
                    UPDATE accounts
                    SET balance=balance+%s
                    WHERE account_no=%s
                    """,
                    (amount, receiver)
                )

                db.commit()

                messagebox.showinfo(
                    "Success",
                    "Transfer Successful"
                )

                window.destroy()

            except:

                db.rollback()

                messagebox.showerror(
                    "Error",
                    "Transfer Failed"
                )

        tk.Button(
            window,
            text="Transfer",
            width=15,
            command=send
        ).pack(pady=20)


    def account_details():

        cursor.execute(
            """
            SELECT account_no,
                   customer_name,
                   phone,
                   balance
            FROM accounts
            WHERE account_no=%s
            """,
            (account_no,)
        )

        user = cursor.fetchone()

        details = f"""
Account Number : {user[0]}

Name : {user[1]}

Phone : {user[2]}

Balance : ₹{user[3]}
"""

        messagebox.showinfo(
            "Account Details",
            details
        )

    for widget in dash.winfo_children():
        if isinstance(widget, tk.Button):
            widget.destroy()

    tk.Button(
        dash,
        text="Check Balance",
        width=25,
        command=check_balance
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Deposit",
        width=25,
        command=deposit
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Withdraw",
        width=25,
        command=withdraw
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Transfer",
        width=25,
        command=transfer
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Account Details",
        width=25,
        command=account_details
    ).pack(pady=6)

    tk.Button(
        dash,
        text="Logout",
        width=25,
        command=dash.destroy
    ).pack(pady=20)


tk.Label(
    root,
    text="BANK MANAGEMENT SYSTEM",
    font=("Arial", 20, "bold")
).pack(pady=40)

tk.Button(
    root,
    text="Create Account",
    width=25,
    height=2,
    command=create_account
).pack(pady=10)

tk.Button(
    root,
    text="Login",
    width=25,
    height=2,
    command=login
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    width=25,
    height=2,
    command=root.destroy
).pack(pady=10)

root.mainloop()