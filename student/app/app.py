import os, pymysql
from flask import Flask, request, redirect, render_template

app = Flask(__name__)

def db():
    return pymysql.connect(host=os.environ["DB_HOST"], user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"], database=os.environ["DB_NAME"], autocommit=True)

def init_db():
    con = db()
    with con.cursor() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS students(
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL, email VARCHAR(100) NOT NULL,
            course VARCHAR(50) NOT NULL)""")
    con.close()

@app.route("/", methods=["GET", "POST"])
def home():
    con = db()
    try:
        with con.cursor() as c:
            if request.method == "POST":
                f = request.form
                c.execute("INSERT INTO students(name,email,course) VALUES(%s,%s,%s)",
                          (f["name"], f["email"], f["course"]))
                return redirect("/")
            c.execute("SELECT name,email,course FROM students ORDER BY id DESC")
            return render_template("index.html", students=c.fetchall())
    finally:
        con.close()

init_db()
