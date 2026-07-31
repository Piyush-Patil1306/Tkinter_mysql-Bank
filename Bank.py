import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="PIYUSH",
    database="bank"
)

cursor = db.cursor()

print("Connected Successfully!")