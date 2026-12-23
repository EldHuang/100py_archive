from doctest import debug

from flask import Flask

app = Flask(__name__)

def bold(function):
    def wrapper():
        return f"<strong>{function()}</strong>"
    return wrapper

def em(function):
    def wrapper():
        return f"<em>{function()}</em>"
    return wrapper

def underline(function):
    def wrapper():
        return f"<u>{function()}</u>"
    return wrapper


@app.route("/")
@bold
@underline
@em
def hello_world():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(debug=True)