from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if not present
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# Skill-Based Question Bank
QUESTION_BANK = {
    "python": [
        "What are Python decorators?",
        "Explain List vs Tuple.",
        "What is OOP in Python?",
        "Explain Exception Handling."
    ],

    "sql": [
        "What is a Primary Key?",
        "Difference between DELETE and TRUNCATE?",
        "What are Joins in SQL?"
    ],

    "machine learning": [
        "What is Overfitting?",
        "Difference between Classification and Regression?",
        "Explain Cross Validation."
    ],

    "flask": [
        "What is Flask?",
        "Explain Routing in Flask.",
        "Difference between Flask and Django?"
    ]
}


def extract_text(pdf_path):
    text = ""

    reader = PdfReader(pdf_path)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text.lower()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    resume_text = extract_text(filepath)

    questions = []

    for skill in QUESTION_BANK:
        if skill in resume_text:
            questions.extend(
                QUESTION_BANK[skill]
            )

    if len(questions) == 0:
        questions = [
            "Tell me about yourself.",
            "What are your strengths?",
            "Why should we hire you?"
        ]

    return render_template(
        "questions.html",
        questions=questions
    )


if __name__ == "__main__":
    app.run(debug=True)
