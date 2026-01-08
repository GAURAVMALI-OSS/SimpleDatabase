from flask import Flask, render_template, request, jsonify, redirect
import sqlite3
import os

app = Flask(__name__)

# ---------- DATABASE CONFIG ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'users.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# ---------- ROUTES ----------

@app.route('/')
def home():
    # Login page dakhvanyasathi
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    # Form madhun data ghenyasathi
    name = request.form.get('name')
    password = request.form.get('password')

    if not name or not password:
        return "Username and Password are required!", 400

    # DB madhe store karne
    conn = get_db_connection()
    conn.execute('INSERT INTO users (name, password) VALUES (?, ?)', (name, password))
    conn.commit()
    conn.close()

    return redirect('/users') # Data save zalyavar users list var pathva

@app.route('/users', methods=['GET'])
def get_users():
    conn = get_db_connection()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    
    # Simple list dakhvnyasathi
    user_list = "<h1>Registered Users</h1><ul>"
    for user in users:
        user_list += f"<li>ID: {user['id']} | Name: {user['name']}</li>"
    user_list += "</ul><br><a href='/'>Go Back</a>"
    
    return user_list

if __name__ == '__main__':
    init_db()
    app.run(debug=True)