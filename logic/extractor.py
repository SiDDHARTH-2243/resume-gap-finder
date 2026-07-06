# logic/extractor.py
# JOB: Find which KNOWN skills appear in a piece of text.

from logic.skills import KNOWN_SKILLS


def extract_keywords(text):
    """
    Scans the text for known skills and returns a SET of the ones found.
    We match by simple substring search on the lowercased text.
    """
    text_lower = text.lower()

    found = set()
    for skill in KNOWN_SKILLS:
        # If the skill's text appears anywhere in the document, we found it.
        if skill in text_lower:
            found.add(skill)

    return found


# Private test lab.
if __name__ == "__main__":
    sample = (
        "Experienced with Python, ESP32 and FreeRTOS. "
        "Also worked with AWS and Docker for deployment."
    )
    print("Found skills:", extract_keywords(sample))