# logic/cleaner.py
# JOB: Turn messy raw text into a clean list of meaningful root words.

import spacy

# Load spaCy's English brain ONCE when this file is first used.
# (Loading it is slow, so we do it a single time up here, not inside the function.)
nlp = spacy.load("en_core_web_sm")


def clean_text(text):
    """
    Takes a raw string (a resume or a job description)
    and returns a list of cleaned, lemmatized words.
    """
    # Step A: hand the text to spaCy so it can analyze every word.
    doc = nlp(text.lower())

    clean_words = []

    # Step B: walk through each word ("token") spaCy found.
    for token in doc:
        # Skip filler words (the, and, of...), punctuation, and blank space.
        if token.is_stop or token.is_punct or token.is_space:
            continue

        # Keep the ROOT form of the word (running -> run, managed -> manage).
        clean_words.append(token.lemma_)

    return clean_words


# This block ONLY runs when you execute this file directly.
# It's our private little test lab. Flask will never touch it.
if __name__ == "__main__":
    sample = "I managed a team of five engineers, running Agile projects with Python."
    print("Original:", sample)
    print("Cleaned :", clean_text(sample))