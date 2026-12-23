from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, URLField, IntegerField
from wtforms.validators import DataRequired, NumberRange

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cafes.db"
app.config['SECRET_KEY'] = '2389rhfpeuidfnvjlxdnfj21h[9resjfdn'
Bootstrap5(app)
db = SQLAlchemy(app)

with app.app_context():
    db.reflect()
    cafes = db.metadata.tables["cafe"]

class AddCafe(FlaskForm):
    name = StringField("Cafe Name", validators=[DataRequired()])
    map_url = URLField("Map URL", validators=[DataRequired()])
    img_url = URLField("Title Image URL")
    location = StringField("Location", validators=[DataRequired()])
    has_sockets = IntegerField("Has Sockets? 1 (yes) / 0 (no)", validators=[NumberRange(min=0, max=1, message="Enter 0 or 1")])
    has_toilet = IntegerField("Has Toilet? 1 (yes) / 0 (no)", validators=[NumberRange(min=0, max=1, message="Enter 0 or 1")])
    has_wifi = IntegerField("Has Wifi? 1 (yes) / 0 (no)", validators=[NumberRange(min=0, max=1, message="Enter 0 or 1")])
    can_take_calls = IntegerField("Can Take Calls? 1 (yes) / 0 (no)", validators=[NumberRange(min=0, max=1, message="Enter 0 or 1")])
    seats = StringField("Estimate Number Seats xx-xx / xx+", validators=[DataRequired()])
    coffee_price = StringField("Coffee Price £xx.xx", validators=[DataRequired()])

    submit = SubmitField("Submit")


@app.route("/")
def home():
    cafe_data = db.session.execute(db.select(cafes)).all()
    cafe_columns = [column.name for column in cafes.columns]

    return render_template(
        "index.html",
        cafe_data=cafe_data,
        cafe_columns=cafe_columns
    )

@app.route("/delete/<id>")
def delete(id):
    cafe_delete = db.delete(cafes).where(cafes.c.id == id)
    db.session.execute(cafe_delete)
    db.session.commit()

    return redirect(url_for("home"))

@app.route("/add_cafe", methods=["GET", "POST"])
def add_cafe():
    # Create a form
    # render it if get request + return add_cafe.html
    # form.validate_on_submit() if submitted + return index.html, should have new cafe
    addCafe_form = AddCafe()

    if addCafe_form.validate_on_submit():
        toAdd_cafe = db.insert(cafes).values(
            name=addCafe_form.name.data,
            map_url=addCafe_form.map_url.data,
            img_url=addCafe_form.img_url.data,
            location=addCafe_form.location.data,
            has_sockets=addCafe_form.has_sockets.data,
            has_toilet=addCafe_form.has_toilet.data,
            has_wifi=addCafe_form.has_wifi.data,
            can_take_calls=addCafe_form.can_take_calls.data,
            seats=addCafe_form.seats.data,
            coffee_price=addCafe_form.coffee_price.data
        )

        db.session.execute(toAdd_cafe)
        db.session.commit()

        return redirect(url_for("home"))
    return render_template("add_cafe.html", addCafe_form=addCafe_form)


if __name__ == "__main__":
    app.run(debug=True, port=1234)