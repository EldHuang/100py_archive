import sqlalchemy
from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, inspect
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DecimalField
from wtforms.validators import DataRequired
import requests

api_url = "https://api.themoviedb.org/3/search/movie"
headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIzNTFhN2ZjNDM1ODY3ZGU0MDAwNmM4ZWNmYzFjZTAyNCIsIm5iZiI6MTc5MDI5Nzc2Ni4xMjYwMDAyLCJzdWIiOiI2YWI1YzZhNjBlOTlkYWRiMGY0OGU0OGIiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.Jt3KOJUEcOaXOIiGTwL96mW_9AG9MgBl6MaewAV6yfs"
}
all_results = None

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"
Bootstrap5(app)

# CREATE DB
class Base(DeclarativeBase):
    pass
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# CREATE TABLE
class Movies(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, unique=True)
    year: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(String)
    rating: Mapped[float] = mapped_column(Integer, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String, nullable=True)
    img_url: Mapped[str] = mapped_column(String)

class editForm(FlaskForm):
    new_rating = DecimalField("New Rating | Out of 10", validators=[DataRequired()])
    new_review = StringField("New Review", validators=[DataRequired()])
    submit = SubmitField("Done")

class addForm(FlaskForm):
    new_movie = StringField("Movie Title", validators=[DataRequired()])
    submit = SubmitField("Next")

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    ranking = 1
    ordering = sqlalchemy.select(Movies).order_by(Movies.rating.desc())
    all_movies = db.session.scalars(ordering).all()
    for ranking, movie in enumerate(all_movies, start=1):
        movie.ranking = ranking

    db.session.commit()

    return render_template("index.html", movies=all_movies)


@app.route("/edit/id=<index>", methods=["GET", "POST"])
def edit(index):
    edit_form = editForm()
    movie = db.get_or_404(Movies, index)
    title = movie.title

    if edit_form.validate_on_submit():
        new_rating = request.form.get("new_rating")
        new_review = request.form.get("new_review")

        movie.description = new_review
        movie.rating = new_rating

        db.session.commit()

        return redirect("/")
    return render_template("edit.html", edit_form=edit_form, title=title)


@app.route("/delete/id=<index>")
def delete(index):
    movie_to_delete = db.get_or_404(Movies, index)
    db.session.delete(movie_to_delete)
    db.session.commit()

    return redirect("/")


@app.route("/add", methods=["POST", "GET"])
def add():
    global all_results
    add_form = addForm()

    # Post request
    if add_form.validate_on_submit():
        # Ge movie data + set variables
        movie = request.form.get("new_movie")
        all_pages = 1
        current_page = 1
        next_page = 2
        all_results = []

        # Check each page for results
        while current_page <= all_pages:
            response = requests.get(
                api_url,
                headers=headers,
                params={"query": movie, "page": next_page}
            ).json()

            all_pages = response["total_pages"]
            current_page = int(response["page"])
            next_page = current_page + 1
            all_results += response["results"]

        # Redirect to new page
        return redirect("/select")

    return render_template("add.html", add_form=add_form)


@app.route("/select/", methods=["GET", "POST"])
def select():
    return render_template("select.html", movie_list=all_results)


@app.route("/add_movie/_id=<_id>")
def add_movie(_id):
    response = requests.get(
        url=f"https://api.themoviedb.org/3/movie/{_id}",
        headers=headers
    ).json()

    movie_title = response["original_title"]
    overview = response["overview"]
    poster_img = f"https://image.tmdb.org/t/p/original{response['poster_path']}"
    year = response["release_date"][:4]

    new_movie = Movies(
        title=movie_title,
        description=overview,
        img_url=poster_img,
        year=year
    )

    db.session.add(new_movie)
    db.session.commit()

    primary_key = inspect(db.first_or_404(db.select(Movies).filter_by(title=movie_title))).identity[0]

    return redirect(f"/edit/id={primary_key}")


if __name__ == '__main__':
    app.run(debug=True, port=1234)
