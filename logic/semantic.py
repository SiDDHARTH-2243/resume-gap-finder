# logic/semantic.py
# JOB: Measure how similar two pieces of text are in MEANING (not spelling).

from sentence_transformers import SentenceTransformer, util

# Load the model ONCE. First run downloads it (~a few hundred MB), then it's cached.
# "all-MiniLM-L6-v2" is small, fast, and surprisingly good — a great starting model.
print("Loading semantic model (first run downloads it)...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("Semantic model ready.")


def similarity(text_a, text_b):
    """
    Returns a number from 0.0 (unrelated) to 1.0 (nearly identical meaning).
    """
    # Turn both phrases into embeddings (their 'points on the meaning map').
    emb_a = model.encode(text_a, convert_to_tensor=True)
    emb_b = model.encode(text_b, convert_to_tensor=True)

    # Cosine similarity = how close those two points are.
    score = util.cos_sim(emb_a, emb_b).item()
    return score

def best_similarity(skill, resume_text):
    """
    Compares one skill against every line/phrase in the resume
    and returns the HIGHEST similarity score found.
    """
    # Break the resume into chunks (by line). Skip empty lines.
    chunks = [line.strip() for line in resume_text.split("\n") if line.strip()]

    if not chunks:
        return 0.0

    # Encode the skill once, and all resume chunks in one batch (faster).
    skill_emb = model.encode(skill, convert_to_tensor=True)
    chunk_embs = model.encode(chunks, convert_to_tensor=True)

    # Compare the skill against every chunk; take the best score.
    scores = util.cos_sim(skill_emb, chunk_embs)
    return scores.max().item()

# Private test lab.
if __name__ == "__main__":
    pairs = [
        ("team leadership", "led a group of engineers"),
        ("kubernetes", "container orchestration"),
        ("machine learning", "deep learning models"),
        ("python", "banana bread recipe"),
    ]
    for a, b in pairs:
        print(f"{a!r}  vs  {b!r}  ->  {similarity(a, b):.2f}")