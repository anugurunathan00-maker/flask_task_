import mysql.connector
from flask import Flask,render_template, request

app = Flask(__name__)

db = mysql.connector.connect(
   host="localhost",
   user="root",
   password="",
   database="contact_db"

)
cursor = db.cursor()


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/form")
def form():
    return render_template("form.html")

@app.route("/success",methods=["post"])
def success():
   name = request.form["name"]
   email = request.form["email"]
   phone = request.form["phone"]

   return f"""
   <h1>registration succesfull!</h1>
   <p>name: {name}</p>
   <p>email: {email}</p>
   <p>phone: {phone}</P>
   """
   
if __name__=="__main__":
 app.run(debug=True, use_reloader=False)