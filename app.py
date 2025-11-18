from flask import Flask, render_template, request
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'system'   # your MySQL password (leave empty if none)
app.config['MYSQL_DB'] = 'student_portal'

mysql = MySQL(app)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM students WHERE username=%s AND password=%s", (username, password))
    result = cur.fetchone()

    if result:
        return "Login Successful! Welcome " + username
    else:
        return "Invalid Username or Password"

if __name__ == '__main__':
    app.run(debug=True)
