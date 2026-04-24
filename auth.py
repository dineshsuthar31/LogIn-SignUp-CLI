import sqlite3
from db import get_connection
from db import get_connection

def signup():
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM insta WHERE username=?", (username,))
    data = cur.fetchone()

    if data is None:
        cur.execute(
            "INSERT INTO insta (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        print("Signup Successful")
    else:
        print("Username already exists")

    conn.close()

def login():
    username = input("Enter username: ")
    # password = input("Enter password: ")

    conn = get_connection()
    cur = conn.cursor()

    # cur.execute(
    #     "SELECT * FROM insta WHERE username=? AND password=?",
    #     (username, password)
    # )
    cur.execute("SELECT * FROM insta WHERE username=?",(username))

    if username !=None:
        print('Username is correct')
        password = input("Enter password: ")
        password=cur.execute(cur.execute("SELECT * FROM insta WHERE  password=?",(password)))
        if password !=None:
            print("Login sucessfullt..........!")
        else:
            print('Password is incorrect!!')
    else:
        print('User already exits.....')
        
    # username=cur.fetchall()
    
    # if username == username:
    #     print("Login Successful")
    # else:
    #     print("Invalid Username or Password")

    conn.close()
