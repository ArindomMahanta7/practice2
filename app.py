
from flask import Flask, request, redirect
import psycopg2

app = Flask(__name__)

def connect_db():
    return psycopg2.connect(
        host="db",
        database="studentdb",
        user="admin",
        password="admin"
    )

@app.route('/')
def home():
    return """
    <h1>Student Management System</h1>
    <form action="/add" method="post">
        Name: <input name="name"><br>
        Department: <input name="department"><br>
        <button type="submit">Add Student</button>
    </form>
    <a href="/students">View Students</a>
    """

@app.route('/add', methods=['POST'])
def add():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (name, department) VALUES (%s, %s)",
        (request.form['name'], request.form['department'])
    )

    conn.commit()
    cur.close()
    conn.close()

    return redirect('/students')

@app.route('/students')
def students():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return str(data)

if __name__ == '__main__':
    import time

    for i in range(10):
        try:
            conn = connect_db()
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100),
                    department VARCHAR(100)
                )
            """)
            conn.commit()
            cur.close()
            conn.close()
            break
        except psycopg2.OperationalError:
            time.sleep(3)

    app.run(host='0.0.0.0', port=5000)

