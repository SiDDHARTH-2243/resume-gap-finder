# logic/extractor.py
# JOB: Find which KNOWN skills appear in a piece of text.

import re
from logic.skills import KNOWN_SKILLS


def extract_keywords(text):
    """
    Scans the text for known skills and returns a SET of the ones found.
    Uses strict Regex lookarounds to prevent substring hallucinations 
    while safely supporting special characters like C++ or C#.
    """
    found = set()
    
    for skill in KNOWN_SKILLS:
        # (?<!\w) ensures no letter/number precedes the skill
        # (?!\w) ensures no letter/number follows the skill
        # re.escape() protects characters like +, #, or . in tech skills
        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'
        
        if re.search(pattern, text, re.IGNORECASE):
            found.add(skill)

    return found


# Private test lab.
if __name__ == "__main__":
    sample = (
        "Experienced with Python, C++, ESP32 and FreeRTOS. "
        "Also worked with AWS and Docker for cross-referencing."
    )
    print("Found skills:", extract_keywords(sample))