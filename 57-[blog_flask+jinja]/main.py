import requests
from post import Post
from flask import Flask, render_template

app = Flask(__name__)
post = Post()

@app.route('/')
def home():
    posts = requests.get(url="https://api.npoint.io/c790b4d5cab58020d391").json()
    print(posts)
    return render_template("index.html", posts=posts)

@app.route("/post/<num>")
def get_post(num):
    text, title, subtitle = post.render(int(num))

    return render_template("post.html", text=text, title=title, subtitle=subtitle)

if __name__ == "__main__":
    app.run(debug=True, port=1900)
