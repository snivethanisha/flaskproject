from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def create_table():
    conn = sqlite3.connect('website.db')

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            course TEXT
        )
    """)

    conn.commit()
    conn.close()


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# About Page
@app.route('/about')
def about():
    return render_template('about.html')

#Contact page 
@app.route('/contact',methods=['GET','POST'])
def contact():
    
    if request.method=='POST':
        name=request.form['name']
        message=request.form['message']

        return f"""
        <h1>Message Sent Successfully</h1>
        <h3>Name:{name}</h3>
        <h3>Message:{message}</h3>
        """
    return render_template('contact.html')

# Register Student
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        conn = sqlite3.connect('website.db')

        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students(name, email, course) VALUES (?, ?, ?)",
            (name, email, course)
        )

        conn.commit()

        conn.close()

        return redirect('/students')

    return render_template('register.html')


# Students Page
@app.route('/students')
def students():

    conn = sqlite3.connect('website.db')
    cur=conn.cursor()
    cur.execute("SELECT * From students")
    data = cur.fetchall()
    conn.close()
    return render_template('students.html',students=data)

if __name__ == '__main__':
    create_table()
    app.run(debug=True)