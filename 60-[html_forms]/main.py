from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home_page():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def receive_data():
    fname = request.form["fname"]
    lname = request.form["lname"]
    return f"<h1>{fname}, {lname}</h1>"

if __name__ == "__main__":
    app.run(debug=True, port=2343)