from flask import Flask, render_template, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Integer, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.exc import IntegrityError

from forms import RegisterForm, LoginForm
from flask_bootstrap import Bootstrap5

import shelve
from dotenv import load_dotenv
import os
import stripe

# ==== Create SQLAlchemy Base ==== #

class Base(DeclarativeBase):
    pass

# ==== Configure Settings ==== #

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"

login_manager = LoginManager(app)
Bootstrap5(app)

db = SQLAlchemy(model_class=Base)
db.init_app(app)

load_dotenv()

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

# ==== Create Users Table ==== #

class User(UserMixin, db.Model):
  __tablename__ = "users"

  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  name: Mapped[str] = mapped_column(String(100), nullable=False)
  email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
  password: Mapped[str] = mapped_column(String(100), nullable=False)

with app.app_context():
    db.create_all()

# ==== Items for Sale ==== #

items = [
    {
        "id": 1,
        "name": "Dolphin Stradivarius Violin",
        "img": "./static/images/dolphin_strad.jpeg",
        "price": 10,
        "year": 1714,
    },
    {
        "id": 2,
        "name": "Il Cannone Guarneri violin",
        "img": "./static/images/cannone_guarneri.jpeg",
        "price": 8,
        "year": 1743,
    },
]

# ==== Flask_Login Configure ==== #

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# ==== Routes ==== #

@app.route("/")
def home():
    return render_template("index.html")

# ==== Authenticated Paths ==== #

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", items=items)

@app.route("/cart")
@login_required
def cart():
    with shelve.open("cart") as cart_pg:
        user_cart = cart_pg.get(current_user.name, [])

    return render_template("cart.html", user_cart=user_cart)

@app.route("/purchase/id=<id_>")
@login_required
def purchase(id_):
    # Get item wanted
    user_selected = next((item for item in items if item["id"] == int(id_)), None)

    # Put item in cart
    with shelve.open("cart") as cart_pur:
        items_cart = cart_pur.get(current_user.name, [])
        items_cart.append(user_selected)
        cart_pur[current_user.name] = items_cart

    return redirect(url_for("dashboard"))

@app.route("/checkout", methods=["POST"])
@login_required
def checkout():
    with shelve.open("cart") as cart:
        user_cart = cart.get(current_user.name)

    if not user_cart:
        return redirect(url_for("cart"))

    line_items = []

    for item in user_cart:
        line_items.append({
            "price_data": {
                "currency": "usd",
                "product_data": {
                    "name": item["name"]
                },
                "unit_amount": int(item["price"] * 100)
            },
            "quantity": 1
        })

    checkout_session = stripe.checkout.Session.create(
        mode="payment",
        line_items=line_items,
        success_url=url_for(
            "payment_success",
            _external=True
        ),
        cancel_url=url_for(
            "cart",
            _external=True
        )
    )

    return redirect(checkout_session.url, code=303)

@app.route("/payment-success")
@login_required
def payment_success():
    return render_template("success.html")

@app.route("/remove/id=<id_>")
@login_required
def remove(id_):
    with shelve.open("cart") as cart_rem:
        user_cart = cart_rem.get(current_user.name)
        if user_cart is None:
            return redirect(url_for("dashboard"))

        for item in user_cart[:]:
            if item["id"] == int(id_):
                user_cart.remove(item)
                break

        cart_rem[current_user.name] = user_cart
    return redirect(url_for("cart"))

# ==== User Auth Paths ==== #

@app.route("/login", methods=["GET", "POST"])
def login():
    loginForm = LoginForm()

    if loginForm.validate_on_submit():
        email = loginForm.email.data
        password = loginForm.password.data

        # Find Hashed Password in Database
        user = db.session.execute(
            select(User).where(User.email == email)
        ).scalar()

        # If the user doesn't exist
        if user is None:
            flash("Account not found. Please try again")
            return redirect(url_for("login"))

        # Check if passwords same
        if check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("dashboard"))
        else:
            flash("Incorrect password. Please try again")
            return redirect(url_for("login"))

    return render_template("login.html", loginForm=loginForm)

@app.route("/register", methods=["GET", "POST"])
def register():
    registerForm = RegisterForm()

    if registerForm.validate_on_submit():
        name = registerForm.name.data
        email = registerForm.email.data
        password = registerForm.password.data
        password_match = registerForm.password_match.data

        # Passwords Do Not Match
        if password != password_match:
            flash("Passwords do not match. Please try again.")
            return redirect(url_for("register"))

        # Create New User
        try:
            new_user = User(
                name=name,
                email=email,
                password=generate_password_hash(password)
            )
            db.session.add(new_user)
            db.session.commit()
        # If new_user doesn't meet constraints (Unique)
        except IntegrityError:
            db.session.rollback()
            flash("Email is associated with account. Please try again.")
            return render_template("register.html", registerForm=registerForm)

        # Everything goes well
        login_user(new_user)
        return redirect(url_for("dashboard"))

    return render_template("register.html", registerForm=registerForm)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=0000)