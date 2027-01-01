from flask import Flask, request, jsonify, session
from flask_cors import CORS
import sqlite3  
import os

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'LoginData.db')

app = Flask(__name__)
    # __name__,
    # template_folder='../frontend/templates'
    # )
app.secret_key = os.urandom(24) #genrates random 

# Allow React frontend to communicate with Flask
CORS(app,
     origins=["http://localhost:5173"],
     supports_credentials=True) # Allows cookies to travel between diff ports

# Database connection
def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("RRAGMA foreign_keys = ON")
    return connection

# @app.route('/') #Home pg
# def login():
#     return render_template('login.html') #Takes to login pg

# @app.route('/login_validation', methods=['POST'])
# def login_validation():
#     email = request.form.get('email') #req for the email
#     password = request.form.get('password') # for pass

#     connection = get_db_connection()

#     user = cursor.execute("SELECT * FROM USERS WHERE email=? AND password=?",(email,password)).fetchall() # Checks if the both matches 
#     connection.close()
#     if len(user) > 0: # If the user exists in the database with the correct email and pass
#         return redirect(f'/home?fname={user[0][0]}&lname={user[0][1]}&email={user[0][2]}')
#     else:
#         return redirect('/')

@app.route('/login_validation', methods=['POST']) #Login API
def login_validation():
    data = request.get_json()

    connection = sqlite3.connect(DB_PATH) #connect to DB
    cursor = connection.cursor()

    email = data.get('email') #req for email
    password = data.get('password') #req for pass

    connection = get_db_connection()

    user = connection.execute( # Check email and pass 
        "SELECT * FROM USERS WHERE email=? AND password=?",
        (email,password)
    ).fetchone()
    connection.close()

    if user: # If registered user
        session['email'] = user['email'] # Stores the email in the seesions
        return jsonify({
            "success": True,
            "message": "Login successful",
            "user": {
                "fname": user['first_name'],
                "lname": user['last_name'],
                "email": user['email']
            }
        }), 200
    
    return jsonify({
        "success": False,
        "message": "Invalid email or password"
    }), 401

# @app.route('/signUp')
# def signUp():
#     return render_template('signUp.html')

# @app.route('/home')
# def home():
#     fname = request.args.get('fname')
#     lname = request.args.get('lname')
#     email = request.args.get('email')

#     return render_template('home.html', fname=fname, lname=lname, email=email) #Sending the data to frontend

# @app.route('/add_user', methods=['POST'])
# def add_user():
#     fname = request.form.get('fname')
#     lname = request.form.get('lname')
#     email = request.form.get('email')
#     password = request.form.get('password')

#     connection = get_db_connection()

#     ans = cursor.execute("select * from USERS where email=? AND password=?", (email, password)).fetchall()

#     if len(ans) > 0:
#         connection.close()
#         return render_template('login.html')
#     else:
#         cursor.execute("INSERT INTO USERS(first_name, last_name, email, password)values(?, ?, ?, ?)", (fname, lname, email, password))
#         connection.commit()
#         connection.close()
#         return render_template('login.html')

@app.route('/add_user', methods=['POST'])
def add_user():

    data = request.get_json()

    fname = data.get('fname')
    lname = data.get('lname')
    email = data.get('email')
    password = data.get('password')

    if not all([fname, lname, email, password]):
        return jsonify({
            "success": False,
            "message": "All fields are required"
        }), 400

    connection = get_db_connection()

    existing_user = connection.execute(
        "SELECT * FROM USERS WHERE email=?",
        (email,)
    ).fetchone()

    if existing_user:
        connection.close()
        
        return jsonify({
            "success": False,
            "message": "Email already registered"
        }), 409

    connection.execute(
        """INSERT INTO USERS
        (first_name, last_name, email, password)
        VALUES (?, ?, ?, ?)""",
        (fname, lname, email, password)
    )

    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Account created successfully"
    }), 201

# @app.route('/add_income', methods=['GET']) #When the user clicks on add income
# def add_income():
#     return render_template('addincome.html')

# @app.route('/add_expense') #When the user clicks on add expense
# def add_expense():
#     return render_template('addexpense.html')

# @app.route('/save_income', methods=['POST'])
# def save_income():
#     income_amount = request.form.get('income_amount')

#     connection = get_db_connection()

#     cursor.execute("INSERT INTO SAVE_INCOME(amount)values(?)", (income_amount,))
#     connection.commit()
#     connection.close()
#     return render_template('home.html')


@app.route('/save_income', methods=['POST'])
def save_income():
    user_email = session.get('email')
    data = request.get_json()

    if not user_email:
        return jsonify({
            "success": False,
            "message": "Please Login first"
        }), 401

    income_amount = data.get('income_amount')

    if income_amount is None:
        return jsonify({
            "success": False,
            "message": "Income amount required"
        }), 400

    try:
        income_amount = float(income_amount)

        if income_amount <= 0:
            raise ValueError

    except(ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Enter a valid number"
        }), 400

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO SAVE_INCOME(email, amount) VALUES(?, ?)",
        (user_email, income_amount)
    )

    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Income saved successfully"
    }), 201

if __name__ == '__main__':
    app.run(debug=True)
