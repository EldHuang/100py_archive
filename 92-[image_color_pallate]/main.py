from flask import Flask, render_template

from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import FileField, SubmitField

import numpy as np
from PIL import Image
from sklearn.cluster import KMeans

app = Flask(__name__)
app.config["SECRET_KEY"] = "nOhc7AK7PAjk4j1GIuMiLBQw4iWoIOTj"
Bootstrap5(app)

class ImageForm(FlaskForm):
    file = FileField("Insert File Here")
    submit = SubmitField("Submit")

@app.route("/", methods=["GET", "POST"])
def home():
    imageForm = ImageForm()
    rgb_colors = []
    hex_colors = []

    if imageForm.validate_on_submit():
        img_file = imageForm.file.data

        img = Image.open(img_file).convert("RGB")
        pixels = np.array(img).reshape(-1, 3)

        kmeans = KMeans(n_clusters=10, random_state=42)
        kmeans.fit(pixels)

        # Get cluster centers (RGB) and sort by frequency
        colors = kmeans.cluster_centers_.astype(int)
        counts = np.bincount(kmeans.labels_)
        sorted_idx = np.argsort(-counts)

        for color, count in zip(colors[sorted_idx], counts[sorted_idx]):
            tup_color = tuple(color)

            rgb_colors.append(f"{tup_color[0]}, {tup_color[1]}, {tup_color[2]}")
            hex_colors.append(f"#{tup_color[0]:02x}{tup_color[1]:02x}{tup_color[2]:02x}")


    return render_template("index.html", imageForm=imageForm, rgb_colors=rgb_colors, hex_colors=hex_colors)

if __name__ == "__main__":
    app.run(debug=True, port=0000)