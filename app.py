# app.py
# JOB: Run the web server and connect the browser to our logic brain.

from flask import Flask, render_template, request
from logic.matcher import find_gap
from logic.parser import extract_text_from_pdf

app = Flask(__name__)


def get_text(pasted_text, uploaded_file):
    """
    Decide where the text comes from:
    if a PDF was uploaded, read it; otherwise use the pasted text.
    """
    # request.files gives an empty filename when nothing was chosen.
    if uploaded_file and uploaded_file.filename.lower().endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    return pasted_text


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        # Pasted text from the boxes.
        resume_pasted = request.form.get("resume", "")
        job_pasted = request.form.get("job", "")

        # Uploaded files (if any).
        resume_file = request.files.get("resume_file")
        job_file = request.files.get("job_file")

        # For each side, prefer the uploaded PDF, else fall back to pasted text.
        resume_text = get_text(resume_pasted, resume_file)
        job_text = get_text(job_pasted, job_file)

        result = find_gap(resume_text, job_text)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)