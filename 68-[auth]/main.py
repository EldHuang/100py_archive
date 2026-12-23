from flask import Flask, render_template, request, url_for, redirect, flash, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, select
from flask_login import UserMixin, login_user, LoginManager, login_required, current_user, logout_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'MyFavoriteViolin'

login_manager = LoginManager()
login_manager.init_app(app)

# CREATE DATABASE
class Base(DeclarativeBase):
    pass

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# CREATE TABLE IN DB
class User(db.Model, UserMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(100))
    name: Mapped[str] = mapped_column(String(1000))

with app.app_context():
    db.create_all()


@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except AttributeError:
        return None

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = str(request.form.get("name"))
        email = str(request.form.get("email"))
        password = str(request.form.get("password"))
        hashed_pwd = generate_password_hash(password=password, salt_length=8, method="pbkdf2:sha256")

        # If email already exists
        if email in db.session.execute(select(User.email)).scalars():
            flash("User already exists")
            return redirect(url_for("login"))

        new_user = User(
            email=email,
            password=hashed_pwd,
            name=name
        )

        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        return redirect(url_for("secrets"))
    return render_template("register.html")


@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = str(request.form.get("password"))

        user = db.session.execute(select(User).where(User.email == email)).scalar()

        try:
            is_valid = check_password_hash(user.password, password)
        except AttributeError:
            is_valid = False
            flash("Invalid Email")

        if is_valid:
            login_user(user)
            return redirect(url_for("secrets"))
        else:
            flash("Invalid Password")

    return render_template("login.html")


@app.route('/secrets')
@login_required
def secrets():
    return render_template("secrets.html", name=current_user.name)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for("home"))


@app.route('/download')
@login_required
def download():
    return send_from_directory(
        "./static/files", "cheat_sheet.pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)
