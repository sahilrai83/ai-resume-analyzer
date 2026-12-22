"""Cleaning, tokenisation, stopword removal and lemmatisation.

Uses NLTK when it and its data are installed; otherwise falls back to
scikit-learn's stopword list without lemmatisation.
"""
import re
from functools import lru_cache

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def clean_text(text):
    text = re.sub(r"https?://\S+|\S+@\S+", " ", text.lower())
    text = re.sub(r"[^a-z0-9+#./\s-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text):
    tokens = re.findall(r"[a-z0-9][a-z0-9+#./-]*|\.net", clean_text(text))
    return [t.rstrip("./-") for t in tokens]


@lru_cache(maxsize=1)
def _nltk_tools():
    try:
        from nltk.corpus import stopwords
        from nltk.stem import WordNetLemmatizer
        lemmatizer = WordNetLemmatizer()
        lemmatizer.lemmatize("tests")  # fails early if wordnet is missing
        return set(stopwords.words("english")), lemmatizer
    except (ImportError, LookupError):
        return set(ENGLISH_STOP_WORDS), None


def preprocess(text):
    stop, lemmatizer = _nltk_tools()
    tokens = [t for t in tokenize(text) if t and t not in stop]
    if lemmatizer:
        tokens = [lemmatizer.lemmatize(lemmatizer.lemmatize(t, "v")) for t in tokens]
    return tokens
