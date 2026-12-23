from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import SubmitField
from flask_wtf import FlaskForm


class PdfForm(FlaskForm):
    pdf_file = FileField(
        "Upload a PDF",
        validators=[
            FileRequired(message="Upload a PDF File"),
            FileAllowed(["pdf"], message="Only PDF Allowed")
        ]
    )
    submit = SubmitField("Submit")