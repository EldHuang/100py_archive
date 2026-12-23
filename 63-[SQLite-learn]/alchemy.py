from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float

# Create sqlite database
class Base(DeclarativeBase):
  pass
db = SQLAlchemy(model_class=Base)

# Configure flask
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///new-books-collection.db"
db.init_app(app)

# Create table
class Books(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)

# Do things with data
with app.app_context():
    db.create_all()

    # # ==== CREATE RECORD ==== #
    # # primary_key is OPTIONAL
    # book = Books(title="Atomic Habits", author="James Clear", rating=7.5)
    # db.session.add(book)
    # db.session.commit()

    # # ==== READ ALL RECORDS ==== #
    # result = db.session.execute(db.select(Books).order_by(Books.title))
    # all_books = result.scalars()
    # print(all_books.all())
    # # scalars --> get all

    # # ==== READ SPECIFIC ==== #
    # single_book = db.session.execute(db.select(Books).where(Books.title == "Atomic Habits")).scalar()
    # print(single_book)
    # # scalar --> get single

    # # ==== UPDATE BY QUERY ==== #
    # update = db.session.execute(db.select(Books).where(Books.title == "James and the Giant Peach")).scalar()
    # update.title = "X Y Z"
    # db.session.commit()

    # # ==== UPDATE BY PRIMARY KEY ==== #
    # prim_key = db.session.execute(db.select(Books).where(Books.id == 1)).scalar()
    # prim_key.title = "XYZ"
    # db.session.commit()

    # # ==== DELETE BY ID ==== #
    # delete = db.session.execute(db.select(Books).where(Books.id == 2)).scalar()
    # db.session.delete(delete)
    # db.session.commit()

    # ==== NOTES ==== #
    """
    1) Select element 
    |--> db.session.execute(db.select(<TABLE_NAME>).where(<TABLE_NAME>.id == X)),scalar()
    2) Perform operation
    3) COMMIT CHANGES
    """

