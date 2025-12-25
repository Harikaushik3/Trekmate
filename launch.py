from flask import Flask, render_template, request, redirect, url_for, flash
import subprocess
import openpyxl
from openpyxl import Workbook
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'your_secret_key'  # Needed for flashing messages

# Path to the Excel file
EXCEL_FILE = 'user_data.xlsx'

# Path to the external Python script
MAIN_SCRIPT_PATH = r'C:\Users\Laxmikanth\OneDrive\Desktop\MP - Copy\main.py'


# Ensure the Excel file exists
def setup_excel():
    if not os.path.exists(EXCEL_FILE):
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Users"
        sheet.append(["Username", "Password"])  # Headers
        workbook.save(EXCEL_FILE)


# Save a new user to the Excel file
def save_to_excel(username, hashed_password):
    workbook = openpyxl.load_workbook(EXCEL_FILE)
    sheet = workbook["Users"]
    sheet.append([username, hashed_password])
    workbook.save(EXCEL_FILE)


# Validate login credentials
def validate_login(username, password):
    workbook = openpyxl.load_workbook(EXCEL_FILE)
    sheet = workbook["Users"]
    for row in sheet.iter_rows(values_only=True):
        if row[0] == username and check_password_hash(row[1], password):
            return True
    return False


# Check for duplicate usernames
def is_duplicate_username(username):
    workbook = openpyxl.load_workbook(EXCEL_FILE)
    sheet = workbook["Users"]
    for row in sheet.iter_rows(values_only=True):
        if row[0] == username:
            return True
    return False


# Route: Home Page
@app.route('/')
def index():
    return render_template('index.html')


# Route: Signup Page
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if is_duplicate_username(username):
            flash(f'Username {username} is already taken. Please choose another.', 'danger')
            return redirect(url_for('signup'))

        hashed_password = generate_password_hash(password)
        save_to_excel(username, hashed_password)
        flash(f'User {username} signed up successfully!', 'success')
        return redirect(url_for('login'))
    return render_template('signup.html')


# Route: Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if validate_login(username, password):
            flash('Login successful! Redirecting to the main page...', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password!', 'danger')
    return render_template('login.html')


# Route: Execute External Script
@app.route('/run-script')
def run_script():
    try:
        result = subprocess.run(['python', MAIN_SCRIPT_PATH], capture_output=True, text=True)
        if result.returncode != 0:
            flash(f"Error executing script: {result.stderr}", 'danger')
            return redirect(url_for('index'))
        flash(f"Script executed successfully: {result.stdout}", 'success')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f"An error occurred: {str(e)}", 'danger')
        return redirect(url_for('index'))


if __name__ == '__main__':
    setup_excel()
    app.run(debug=True, port=3002)
