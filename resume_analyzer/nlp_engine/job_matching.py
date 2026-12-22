"""TF-IDF vectorisation and cosine similarity."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .preprocessing import preprocess


def similarity_scores(resume_text, job_texts):
    """Return one 0-100 text-similarity score per job text."""
    if not job_texts:
        return []
    docs = [" ".join(preprocess(t)) for t in [resume_text, *job_texts]]
    if not any(docs):
        return [0.0] * len(job_texts)
    vectors = TfidfVectorizer(token_pattern=r"\S+").fit_transform(docs)
    return [round(float(s) * 100, 2) for s in cosine_similarity(vectors[:1], vectors[1:])[0]]
