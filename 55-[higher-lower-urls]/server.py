from constants import *
from flask import Flask
import random

RAND_NUM = random.randint(0, 9)

app = Flask(__name__)

"""
Precondition: URL contains /number
Postcondition: Generated img + h1 tags onto screen with logical images + titles
"""
def render_material(func):
    def wrapper(**kwargs):
        direction = func(kwargs["number"])
        picture = f"<img src={globals().get(f'{direction.upper()}_GIF', HOMEPAGE_GIF)} />"
        return f"<h1 style='color:{random.choice(COLORS)}'>{direction}</h1>{picture}"
    return wrapper


@app.route("/")
def home():
    return (f"<h1>Guess a number between 0 and 9</h1>"
            f"<img src={HOMEPAGE_GIF} />")


@app.route("/<int:number>")
@render_material
def guess_page(number):
    if number < RAND_NUM:
        return "Low"
    elif number > RAND_NUM:
        return "High"
    else:
        return "You Got It!"

if __name__ == "__main__":
    app.run(debug=True)