from flask import Flask, render_template, request, redirect, session

import sqlite3
app = Flask(__name__)

app.secret_key = "secret123"

def init_db():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS food ( 
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurant TEXT, 
        food_type TEXT, 
        quantity TEXT,
        location TEXT
    )
    ''')
    
    conn.commit()
    conn.close()

init_db()

#Home Page
@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT, 
            role TEXT
        )
        ''')
        cur.execute("INSERT INTO users (name, email, password, role) VALUES(?, ?, ?, ?)", 
                    (name, email, password, role))
        
        conn.commit()
        conn.close()

        return redirect('/login')
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method  == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE email=? AND password=?", 
                    (email, password))
        
        user = cur.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['role'] = user[4]
            return redirect('/dashboard')
        
        else:
            return "Invalid Login"
        
    return render_template('login.html')


#Add Food Route
@app.route('/add', methods=['GET', 'POST'])
def add_food():
    if request.method == 'POST':
        restaurant = request.form['restaurant']
        food = request.form['food_type']
        quantity = request.form['quantity']
        location = request.form['location']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO food (restaurant, food_type, quantity, location) VALUES (?, ?, ?, ?)",
            (restaurant, food, quantity, location)
        )

        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('add_food.html')

@app.route('/food')
def view_food():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM food")
    foods = cur.fetchall()

    conn.close()

    return render_template('view_food.html', foods=foods)

if __name__ == '__main__':
    app.run(debug=True)