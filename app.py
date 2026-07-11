import mysql.connector
from flask import Flask, render_template, request

app = Flask(__name__)

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="contact_db"
)

cursor = db.cursor()

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Registration Form
@app.route("/form")
def form():
    return render_template("form.html")

# Save Data to MySQL
@app.route("/success", methods=["POST"])
def success():

    name = request.form["name"]
    email = request.form["email"]
    number = request.form["number"]

    sql = "INSERT INTO contact (name, email, number) VALUES (%s, %s, %s)"

    values = (name, email, number)

    cursor.execute(sql, values)

    db.commit()

    return f"""
    <h1>Registration Successful!</h1>

    <p>Name : {name}</p>

    <p>Email : {email}</p>

    <p>Phone Number : {number}</p>

    <a href="/form">Register Another User</a>
    """

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)