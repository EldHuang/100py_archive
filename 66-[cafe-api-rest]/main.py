from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, func, select
import random

app = Flask(__name__)

# CREATE DB
class Base(DeclarativeBase):
    pass
# Connect to Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# Cafe TABLE Configuration
class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)

    def to_dict(self):
        return {
            col.name: getattr(self, col.name) for col in self.__table__.columns
        }


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/random")
def random_cafe():
    total_rows = int(db.session.scalar(select(func.count()).select_from(Cafe)))
    random_num = random.randint(1, total_rows)
    random_entry = db.get_or_404(Cafe, random_num)
    return jsonify(cafe_data=random_entry.to_dict())


@app.route("/all")
def all_cafes():
    cafe_list = db.session.execute(db.select(Cafe)).scalars()
    cafe_json = {cafe.name: cafe.to_dict() for cafe in cafe_list}
    return jsonify(cafe_json)


@app.route("/search")
def search():
    location = request.args.get("location", type=str).title()

    cafe_list = db.session.execute(
        select(Cafe).where(Cafe.location == location)
    ).scalars()

    # Create json with cafe data
    cafe_json = {cafe.name: cafe.to_dict() for cafe in cafe_list}

    # Check for empty list, no such value in API
    if len(cafe_json) == 0:
        cafe_json = {
            "error": {
                "Error Message": "No such location found in database"
            }
        }
    return jsonify(cafe_json)


@app.route("/new", methods=["POST"])
def new():
    new_cafe = Cafe(
        name=request.form.get("name"),
        map_url=request.form.get("map_url"),
        img_url=request.form.get("img_url"),
        location=request.form.get("location"),
        has_sockets=bool(request.form.get("sockets")),
        has_toilet=bool(request.form.get("toilet")),
        has_wifi=bool(request.form.get("wifi")),
        can_take_calls=bool(request.form.get("calls")),
        seats=request.form.get("seats"),
        coffee_price=request.form.get("coffee_price"),
    )
    db.session.add(new_cafe)
    db.session.commit()
    return jsonify(response={"success": "Successfully added the new cafe."})


@app.route("/change_price/<identity>", methods=["PATCH"])
def change_price(identity):
    try:
        element = db.get_or_404(Cafe, identity)
    except AttributeError:
        return jsonify(
            {
                "error": "unknown id"
            }
        )

    new_price = str(request.args.get("new_price"))
    element.coffee_price = new_price
    db.session.commit()
    return jsonify(
        {
            "code": f"http 200: successfully updated price to {new_price} for cafe id of {identity}"
        }
    )


@app.route("/report_closed/<id_>", methods=["DELETE"])
def report_closed(id_):
    cafe_to_delete = db.session.get(Cafe, id_)
    if not cafe_to_delete:
        return jsonify(
            {
                "error": f"cafe not found with an id of {id_}"
            }
        )

    api_key = request.args.get("api-key")
    if api_key == "TOP_SECRET_API_KEY_ONLY_I_KNOW":
        db.session.delete(cafe_to_delete)
        db.session.commit()

        return jsonify(
            {
                "sucuess": f"deleted cafe with id of {id_} from cafe list. cafe is no longer in operation"
            }
        )

    return jsonify(
        {
            "api-token-error": "incorrect api key. please check key for correct syntax"
        }
    )


if __name__ == '__main__':
    app.run(debug=True, port=1234)
