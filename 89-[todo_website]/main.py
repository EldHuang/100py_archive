from flask import Flask, render_template, url_for, redirect
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
import shelve

app = Flask(__name__)
app.config["SECRET_KEY"] = "8239hr98sdf223rnfjbv1290[u43hsdpa"

Bootstrap5(app)

class addTask(FlaskForm):
    task = StringField("Task")
    submit = SubmitField("Add")

@app.route("/", methods=["GET", "POST"])
def home():
    add_task = addTask()

    if add_task.validate_on_submit():
        task_data = add_task.task.data

        if len(task_data) != 0:
            with shelve.open("tasks") as db:
                curr_tasks = db.get("tasks", [])
                curr_tasks.append(task_data)
                db["tasks"] = curr_tasks
            return redirect(url_for("home"))

    with shelve.open("tasks") as db:
        data = db.get("tasks", [])

    return render_template("index.html", add_task=add_task, data=data)

@app.route("/delete", methods=["POST"])
def delete():
    with shelve.open("tasks") as db:
        db["tasks"] = []

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=9999)