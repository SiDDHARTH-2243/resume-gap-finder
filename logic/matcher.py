# logic/matcher.py
# JOB: Find the TRUE gap — exact matching first, then semantic rescue.

from logic.extractor import extract_keywords
from logic.semantic import best_similarity

# The cutoff: if a "missing" skill is at least this similar to something
# in the resume, we decide the person effectively HAS it. Tunable.
SEMANTIC_THRESHOLD = 0.40


def find_gap(resume_text, job_text):
    """
    Returns a dict describing the keyword gap, using a two-layer approach:
    1. Exact keyword matching (fast, precise)
    2. Semantic rescue for skills phrased differently (smart)
    """
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_text)

    # Layer 1: exact matching, just like before.
    matched = job_keywords & resume_keywords
    exact_missing = job_keywords - resume_keywords

    # Layer 2: give each "missing" skill a second chance via meaning.
    truly_missing = set()
    rescued = set()  # skills saved by semantics (nice to show off!)

    for skill in exact_missing:
        score = best_similarity(skill, resume_text)
        if score >= SEMANTIC_THRESHOLD:
            rescued.add(skill)          # resume effectively HAS this
        else:
            truly_missing.add(skill)    # a real gap

    # Rescued skills count as matches for the score.
    all_matched = matched | rescued

    if len(job_keywords) > 0:
        score = round(len(all_matched) / len(job_keywords) * 100)
    else:
        score = 0

    return {
        "score": score,
        "matched": sorted(all_matched),
        "missing": sorted(truly_missing),
        "rescued": sorted(rescued),  # for our own curiosity / display
    }


# Private test lab.
if __name__ == "__main__":
    resume = (
        "Experienced engineer skilled in Python and ESP32.\n"
        "Built container orchestration pipelines on the cloud.\n"
        "Strong background in deep learning models."
    )
    job = "We need Python, kubernetes, machine learning, and Docker experience."

    result = find_gap(resume, job)
    print("Score  :", result["score"], "%")
    print("Matched:", result["matched"])
    print("Rescued:", result["rescued"])
    print("Missing:", result["missing"])