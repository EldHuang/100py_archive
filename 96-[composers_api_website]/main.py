from flask import Flask, render_template, url_for, redirect
from flask_wtf import FlaskForm
from wtforms.fields import StringField, SubmitField
from wtforms.validators import DataRequired
from flask_bootstrap import Bootstrap5
import requests

app = Flask(__name__)
app.config["SECRET_KEY"] = "%ARA6j9Jm^YcXo3WRZ22qpYI96FoQl"
Bootstrap5(app)

BASE_URI = "https://api.openopus.org"
composers_response: list = []

class ComposerForm(FlaskForm):
	composer = StringField("Composer", validators=[DataRequired()])
	submit = SubmitField()


@app.route("/")
def home():
	composerForm = ComposerForm()

	print(composers_response)

	return render_template(
		"index.html",
		composerForm=composerForm,
		composers_response=composers_response
	)

@app.route("/composer_search", methods=["POST"])
def composer_search():
	global composers_response
	composerForm = ComposerForm()

	if composerForm.validate_on_submit():
		name = composerForm.composer.data

		composers_response = requests.get(
			f"{BASE_URI}/composer/list/search/{name}.json"
		).json().get("composers", [])

	return redirect(url_for("home"))


if __name__ == "__main__":
	app.run(debug=True, port=0000)