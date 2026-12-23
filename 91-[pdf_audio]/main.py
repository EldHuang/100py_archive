from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

from forms import PdfForm
from reader import Reader

app = Flask(__name__)
Bootstrap5(app)
app.config["SECRET_KEY"] = "∆∑£ˆJ({Q#)HRI®ˆπ˜øœ…∑´238h998r12[rnfjdvxj"

@app.route("/", methods=["GET", "POST"])
def home():
    pdfForm = PdfForm()
    audio_file = ""

    if pdfForm.validate_on_submit():
        pdf_file = pdfForm.pdf_file.data
        Reader(pdf_file)
        audio_file = "/audio/audiobook.mp3"

    return render_template("index.html", pdfForm=pdfForm, audio_file=audio_file)

if __name__ == "__main__":
    app.run(debug=True, port=1234)