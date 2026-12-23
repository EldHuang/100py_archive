from flask import Flask, render_template
from datetime import datetime
import requests

app = Flask(__name__)

@app.route("/")
def main():
    year = int(datetime.now().year)
    return render_template("index.html", copyright_year=year)

@app.route("/guess/<user_name>")
def guess(user_name):
    gender_response = requests.get("https://api.genderize.io", params={"name": user_name}).json()
    age_response = requests.get("https://api.agify.io", params={"name": user_name}).json()
    gender = gender_response["gender"]
    age = age_response["age"]
    name = age_response["name"].title()

    return render_template("guess.html", gender=gender, age=age, name=name)


@app.route("/blog")
def blog():
    posts = requests.get(url="https://api.npoint.io/c790b4d5cab58020d391").json()

    return render_template("blog.html", posts=posts)

if __name__ == "__main__":
    app.run(debug=True)