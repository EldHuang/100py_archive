from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Text, select
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import DataRequired, URL
from flask_ckeditor import CKEditor, CKEditorField
from datetime import date


app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)
ckeditor = CKEditor(app)

# CREATE DATABASE
class Base(DeclarativeBase):
    pass
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///posts.db'
app.config['CKEDITOR_PKG_TYPE'] = 'basic'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# CONFIGURE TABLE
class BlogPost(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    subtitle: Mapped[str] = mapped_column(String(250), nullable=False)
    date: Mapped[str] = mapped_column(String(250), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    img_url: Mapped[str] = mapped_column(String(250), nullable=False)


# Edit form
class EditForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    subtitle = StringField("Subtitle", validators=[DataRequired()])
    author = StringField("Author Name", validators=[DataRequired()])
    url_img = URLField("Image URL", validators=[DataRequired(), URL()])
    body = CKEditorField("Body", validators=[DataRequired()])
    submit = SubmitField("Submit")


with app.app_context():
    db.create_all()


@app.route('/')
def get_all_posts():
    posts = db.session.scalars(select(BlogPost)).all()
    return render_template("index.html", all_posts=posts)


@app.route('/post/<post_id>')
def show_post(post_id):
    requested_post = db.get_or_404(BlogPost, post_id)
    return render_template("post.html", post=requested_post)


@app.route("/add_post", methods=["GET", "POST"])
def add_post():
    editForm = EditForm()
    title = "Create Post"

    if editForm.validate_on_submit():
        today = date.today().strftime('%B %d, %Y')

        new_entry = BlogPost(
            title=editForm.title.data,
            subtitle=editForm.subtitle.data,
            author=editForm.author.data,
            img_url=editForm.url_img.data,
            body=editForm.body.data,
            date=today
        )
        db.session.add(new_entry)
        db.session.commit()

        return redirect("/")

    return render_template("make-post.html", edit_form=editForm, title=title)


@app.route("/edit_post/<id_>", methods=['GET', 'POST'])
def edit_post(id_):
    post = db.get_or_404(BlogPost, id_)
    editForm = EditForm(
        title=post.title,
        subtitle=post.subtitle,
        url_img=post.img_url,
        author=post.author,
        body=post.body
    )
    title = "Edit Post"

    if editForm.validate_on_submit():
        today = date.today().strftime('%B %d, %Y')

        post.title=editForm.title.data
        post.subtitle=editForm.subtitle.data
        post.author=editForm.author.data
        post.img_url=editForm.url_img.data
        post.body=editForm.body.data

        db.session.commit()
        return redirect(f"/post/{post.id}")

    return render_template("make-post.html", title=title, edit_form=editForm)


@app.route("/delete/<id_>")
def delete(id_):
    entry = db.get_or_404(BlogPost, id_)
    db.session.delete(entry)
    db.session.commit()

    return redirect("/")


# Below is the code from previous lessons. No changes needed.
@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True, port=5003)
