# logic/semantic.py
# JOB: Measure meaning-similarity. Safe to import even if the library is absent.

# Try to load the heavy library. If it's not installed (e.g. on the free host),
# we don't crash — we just disable semantic features gracefully.
try:
    from sentence_transformers import SentenceTransformer, util
    _AVAILABLE = True
except ImportError:
    _AVAILABLE = False

model = None


def _load_model():
    """Load the model once, only when actually needed."""
    global model
    if model is None and _AVAILABLE:
        print("Loading semantic model...")
        model = SentenceTransformer("all-MiniLM-L6-v2")
        print("Semantic model ready.")
    return model


def similarity(text_a, text_b):
    if not _AVAILABLE:
        return 0.0
    m = _load_model()
    emb_a = m.encode(text_a, convert_to_tensor=True)
    emb_b = m.encode(text_b, convert_to_tensor=True)
    return util.cos_sim(emb_a, emb_b).item()


def best_similarity(skill, resume_text):
    # If the library isn't installed, semantics are simply off.
    if not _AVAILABLE:
        return 0.0

    m = _load_model()
    chunks = [line.strip() for line in resume_text.split("\n") if line.strip()]
    if not chunks:
        return 0.0

    skill_emb = m.encode(skill, convert_to_tensor=True)
    chunk_embs = m.encode(chunks, convert_to_tensor=True)
    scores = util.cos_sim(skill_emb, chunk_embs)
    return scores.max().item()


if __name__ == "__main__":
    print("Semantic available?", _AVAILABLE)
    if _AVAILABLE:
        print(similarity("kubernetes", "container orchestration"))