import tkinter as tk
from tkinter import messagebox
import openpyxl
from openpyxl import Workbook
import os
import webbrowser
class UserInterface:
    def __init__(self, master):  # Corrected from _init_ to __init__
        self.master = master
        master.title("Login page")
        master.config(bg="light slate gray")
        master.geometry("600x600")
        self.label = tk.Label(master, text="Login to Enter to Main page", font=("Arial", 30), bg="light slate gray", fg="snow")
        self.label.pack(pady=30)

        self.signup_button = tk.Button(master, text="Sign Up", command=self.signup, font=("Arial", 20), bg="sky blue", fg="white")
        self.signup_button.pack(pady=50)

        self.login_button = tk.Button(master, text="Login", command=self.login, font=("Arial", 20), bg="green", fg="white")
        self.login_button.pack(pady=10)

        # data storing
        self.excel_file = 'user_data.xlsx'
        self.setup_excel()
        
    def setup_excel(self):
        #storing usernames and passwords.
        if not os.path.exists(self.excel_file):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Users"
            sheet.append(["Username", "Password"])  #headers
            workbook.save(self.excel_file)

    def save_to_excel(self, username, password):
        #Saving  the username and password
        workbook = openpyxl.load_workbook(self.excel_file)
        sheet = workbook["Users"]
        sheet.append([username, password])
        workbook.save(self.excel_file)

#sign up dailog box for sign in
    def signup(self):
        self.signup_window = tk.Toplevel(self.master)
        self.signup_window.title("Sign Up")
        self.signup_window.geometry("600x500")  

        self.username_label = tk.Label(self.signup_window, text="Username", font=("Arial", 16))
        self.username_label.pack(pady=5)
        self.username_entry = tk.Entry(self.signup_window, font=("Arial", 14), width=16)
        self.username_entry.pack(pady=5)

        self.password_label = tk.Label(self.signup_window, text="Password", font=("Arial", 16))
        self.password_label.pack(pady=5)
        self.password_entry = tk.Entry(self.signup_window, show='*', font=("Arial", 14), width=25)
        self.password_entry.pack(pady=5)

        self.signup_submit = tk.Button(self.signup_window, text="Submit", command=self.submit_signup, font=("Arial", 16))
        self.signup_submit.pack(pady=20)

    def submit_signup(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        self.save_to_excel(username, password)
        messagebox.showinfo("Sign Up", "User {} signed up successfully!".format(username))

    def login(self):
        self.login_window = tk.Toplevel(self.master)
        self.login_window.title("Login")
        self.login_window.geometry("400x400")

        self.username_label = tk.Label(self.login_window, text="Username", font=("Arial", 16))
        self.username_label.pack(pady=5)
        self.username_entry = tk.Entry(self.login_window, font=("Arial", 14), width=25)
        self.username_entry.pack(pady=5)

        self.password_label = tk.Label(self.login_window, text="Password", font=("Arial", 16))
        self.password_label.pack(pady=5)
        self.password_entry = tk.Entry(self.login_window, show='*', font=("Arial", 14), width=25)
        self.password_entry.pack(pady=5)

        self.login_submit = tk.Button(self.login_window, text="Login", command=self.submit_login, font=("Arial", 16),bg="green", fg="white")
        self.login_submit.pack(pady=20)

    def submit_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if self.validate_login(username, password):
            #redirected to mainpage 
            webbrowser.open("http://127.0.0.1:3002")
        else:
            messagebox.showerror("Login Error", "Invalid username or password.")

    def validate_login(self, username, password):
        #checking login credentials by checking in Excel file
        workbook = openpyxl.load_workbook(self.excel_file)
        sheet = workbook["Users"]
        
        for row in sheet.iter_rows(values_only=True):
            if row[0] == username and row[1] == password:
                return True
        return False

if __name__ == "__main__":
    root = tk.Tk()
    ui = UserInterface(root)
    root.mainloop()