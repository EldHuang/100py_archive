from flask import Flask, render_template, request, url_for, redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, Integer

# Create sqlite database
class Base(DeclarativeBase):
  pass
db = SQLAlchemy(model_class=Base)

# SET UP SERVER
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///book-collection.db"
db.init_app(app)

# CREATE SQL TABLE
class Books(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float | int] = mapped_column(Float, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/', methods=["GET", "POST"])
def home():
    # Read sql records to pass onto homepage
    with app.app_context():
        records = db.session.execute(db.select(Books).order_by(Books.id))
        records = records.scalars().all()

    return render_template("index.html", book_list=records)


@app.route("/add", methods=["GET", "POST"])
def add():
    # Compile data
    if request.method == "POST":
        name = request.form.get("name")
        author = request.form.get("author")
        rating = request.form.get("rating")

        with app.app_context():
            # Add book to database
            add_book = Books(title=name, author=author, rating=rating)
            db.session.add(add_book)
            db.session.commit()

        return redirect(url_for("home"))

    return render_template("add.html")

@app.route("/edit/id=<int:identify>", methods=["GET", "POST"])
def edit(identify):
    element = db.session.execute(db.select(Books).where(Books.id == identify)).scalar()

    if request.method == "POST":
        # Update rating on POST request
        element.rating = request.form.get("new_rating")
        db.session.commit()
        return redirect(url_for("home"))

    # Render form on GET request
    return render_template(
        "edit.html",
        title=element.title,
        current_rating=element.rating,
        id=identify
    )

@app.route("/delete/id=<int:identity>", methods=["GET"])
def delete(identity):
    item_to_delete = db.session.execute(db.select(Books).where(Books.id == identity)).scalar()
    db.session.delete(item_to_delete)
    db.session.commit()

    return redirect(url_for("home"))

# RUN MAIN
if __name__ == "__main__":
    app.run(debug=True, port=1234)
