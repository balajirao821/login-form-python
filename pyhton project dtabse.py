import tkinter as tk
from tkinter import messagebox
import mysql.connector


# DATABASE

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = db.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS boat")
cursor.execute("USE boat")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    age INT,
    password VARCHAR(100)
)
""")

db.commit()

cursor.close()
db.close()


# databse connection 

def connect_database():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="boat"
    )


# ithu vanthu clear screen kan command

def clear_screen():

    for widget in root.winfo_children():
        widget.destroy()


# ithu vanthu login page

def login_page():

    clear_screen()

    title = tk.Label(
        root,
        text="LOGIN",
        font=("Arial", 25, "bold")
    )
    title.pack(pady=30)


    tk.Label(
        root,
        text="Email"
    ).pack()

    email_entry = tk.Entry(
        root,
        width=30
    )
    email_entry.pack(pady=10)


    tk.Label(
        root,
        text="Password"
    ).pack()

    password_entry = tk.Entry(
        root,
        width=30,
        show="*"
    )
    password_entry.pack(pady=10)


    def login():

        email = email_entry.get()
        password = password_entry.get()

        if email == "" or password == "":
            messagebox.showwarning(
                "Warning",
                "Fill all details"
            )
            return


        db = connect_database()
        cursor = db.cursor()

        cursor.execute(
            """
            SELECT name
            FROM bots
            WHERE email = %s AND password = %s
            """,
            (email, password)
        )

        result = cursor.fetchone()


        if result:

            messagebox.showinfo(
                "Success",
                "Welcome " + result[0]
            )

        else:

            messagebox.showerror(
                "Error",
                "Wrong email or password"
            )


        cursor.close()
        db.close()


    tk.Button(
        root,
        text="LOGIN",
        width=20,
        command=login
    ).pack(pady=20)


    tk.Button(
        root,
        text="Create Account",
        width=20,
        command=signup_page
    ).pack()


#  ithu vanthu signup page
def signup_page():

    clear_screen()

    title = tk.Label(
        root,
        text="CREATE ACCOUNT",
        font=("Arial", 25, "bold")
    )
    title.pack(pady=20)


    tk.Label(root, text="Name").pack()

    name_entry = tk.Entry(root, width=30)
    name_entry.pack(pady=5)


    tk.Label(root, text="Email").pack()

    email_entry = tk.Entry(root, width=30)
    email_entry.pack(pady=5)


    tk.Label(root, text="Age").pack()

    age_entry = tk.Entry(root, width=30)
    age_entry.pack(pady=5)


    tk.Label(root, text="Password").pack()

    password_entry = tk.Entry(
        root,
        width=30,
        show="*"
    )
    password_entry.pack(pady=5)


    tk.Label(root, text="Confirm Password").pack()

    confirm_entry = tk.Entry(
        root,
        width=30,
        show="*"
    )
    confirm_entry.pack(pady=5)


    def signup():

        name = name_entry.get()
        email = email_entry.get()
        age = age_entry.get()
        password = password_entry.get()
        confirm_password = confirm_entry.get()


        if (
            name == ""
            or email == ""
            or age == ""
            or password == ""
            or confirm_password == ""
        ):

            messagebox.showwarning(
                "Warning",
                "Fill all details"
            )

            return


        if password != confirm_password:

            messagebox.showerror(
                "Error",
                "Password does not match"
            )

            return


        db = connect_database()
        cursor = db.cursor()


        cursor.execute(
            "SELECT * FROM bots WHERE email = %s",
            (email,)
        )

        result = cursor.fetchone()


        if result:

            messagebox.showerror(
                "Error",
                "Email already exists"
            )

        else:

            cursor.execute(
                """
                INSERT INTO bots
                (name, email, age, password)
                VALUES (%s, %s, %s, %s)
                """,
                (name, email, age, password)
            )

            db.commit()

            messagebox.showinfo(
                "Success",
                "Account created"
            )

            login_page()


        cursor.close()
        db.close()


    tk.Button(
        root,
        text="CREATE ACCOUNT",
        width=20,
        command=signup
    ).pack(pady=15)


    tk.Button(
        root,
        text="Go to Login",
        width=20,
        command=login_page
    ).pack()




root = tk.Tk()

root.title("Login & Signup")

root.geometry("450x600")

root.resizable(False, False)

login_page()

root.mainloop()
