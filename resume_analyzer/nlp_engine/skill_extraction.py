"""Dictionary-based skill extraction using spaCy's PhraseMatcher (regex fallback)."""
import re


def extract_skills(text, skills):
    """skills: iterable of (name, category, aliases). Returns {name: category}.

    When aliases are given they replace the name as the search phrases, so that
    ambiguous names such as "Go" or "R" do not match ordinary words.
    """
    phrases = {}
    for name, category, aliases in skills:
        for phrase in (aliases or [name]):
            phrases[phrase.lower()] = (name, category)
    normalised = re.sub(r"\s+", " ", text.lower())
    try:
        import spacy
        from spacy.matcher import PhraseMatcher
    except ImportError:
        hits = [p for p in phrases
                if re.search(rf"(?<![\w+#]){re.escape(p)}(?![\w+#])", normalised)]
    else:
        nlp = spacy.blank("en")  # tokenizer only, no model download needed
        nlp.max_length = max(len(normalised) + 1, nlp.max_length)
        matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
        matcher.add("SKILL", [nlp.make_doc(p) for p in phrases])
        doc = nlp(normalised)
        hits = [doc[start:end].text for _, start, end in matcher(doc)]
    return dict(phrases[h] for h in hits if h in phrases)
