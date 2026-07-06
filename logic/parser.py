# logic/parser.py
# JOB: Take a PDF file and return its plain text.

import pdfplumber


def extract_text_from_pdf(file):
    """
    Takes a PDF (either a file path OR an uploaded file object)
    and returns all the text inside it as one big string.
    """
    all_text = []

    # pdfplumber opens the PDF and lets us walk through it page by page.
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            # Pull the text out of this page (or "" if the page is blank).
            page_text = page.extract_text() or ""
            all_text.append(page_text)

    # Glue all the pages together into one string, separated by newlines.
    return "\n".join(all_text)


# Private test lab.
if __name__ == "__main__":
    # Point this at any real PDF on your computer to test.
    sample_path = "sample_resume.pdf"
    text = extract_text_from_pdf(sample_path)
    print("----- EXTRACTED TEXT -----")
    print(text[:500])   # print just the first 500 characters
    print("--------------------------")