import sqlite3
import hashlib

username = input("Enter Username: ")
password = input("Enter Password: ")

hashed_password = hashlib.sha256(
password.encode()
).hexdigest()

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

try:
    cursor.execute(
        "INSERT INTO users(username,password) VALUES(?,?)",
        (username, hashed_password)
    )

    conn.commit()
    print("Registration Successful")

except:
    print("Username Already Exists")

conn.close()

