import smtplib, os

from flask import Flask, render_template, request
from datetime import datetime
import requests

from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()

MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

copyright_year = datetime.now().year
post_data = requests.get(url="https://api.npoint.io/1125424158e3df6ecf75").json()

@app.route("/")
def home_page():
    return render_template("index.html", year=copyright_year, post_data=post_data)

@app.route("/about")
def about_page():
    return render_template("about.html")

@app.route("/msg", methods=["POST"])
def form_contact():
    name = request.form["name"]
    email = request.form["email"]
    phone_num = request.form["phone"]
    message = request.form["message"]
    send_email(name, email, phone_num, message)

    return render_template("contact.html")

def send_email(name, email, phone, msg):
    connection = smtplib.SMTP(host="smtp.gmail.com", port=587)
    connection.starttls()
    connection.login(MY_EMAIL, MY_PASSWORD)
    connection.sendmail(
        from_addr=MY_EMAIL,
        to_addrs=MY_EMAIL,
        msg=f"60-[contact_page]\n\n{name} sent you an email through 60-[contact_page]!\n\nName: {name}\nEmail: {email}\nPhone: {phone}\n\nMessage: {msg}")

@app.route("/message")
def contact_page():
    return render_template("contact.html")

@app.route("/post/<num>")
def post_page(num):
    if num == "1":
        image = "https://plus.unsplash.com/premium_photo-1694475389087-23513666a51b?q=80&w=1732&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"
    elif num == "2":
        image = "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?q=80&w=1740&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"
    else:
        image = "https://images.unsplash.com/photo-1486427944299-d1955d23e34d?q=80&w=1740&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"

    post = post_data[int(num)-1]
    title = post["title"]
    subtitle = post["subtitle"]
    body = post["body"]

    return render_template("post.html", image_title=image, title=title, subtitle=subtitle, body=body)

if __name__ == "__main__":
    app.run(debug=True, port=5000)