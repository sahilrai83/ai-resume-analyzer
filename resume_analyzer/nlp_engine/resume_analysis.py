"""Section detection, keywords and improvement suggestions."""
import re
from collections import Counter

from .preprocessing import preprocess

HEADINGS = {
    "education": {"education", "academic background", "academic qualifications", "qualifications"},
    "experience": {"experience", "work experience", "professional experience", "internship",
                   "internships", "employment history"},
    "projects": {"projects", "academic projects", "personal projects"},
    "other": {"skills", "technical skills", "certifications", "achievements", "summary",
              "objective", "interests", "languages", "soft skills"},
}


def split_sections(text):
    sections, current = {}, None
    for line in text.splitlines():
        key = line.strip().strip(":").lower()
        found = next((name for name, names in HEADINGS.items() if key in names), None)
        if found:
            current = found
        elif current and line.strip():
            sections.setdefault(current, []).append(line.strip())
    return {k: "\n".join(v) for k, v in sections.items()}


def analyze(text, skills):
    sections = split_sections(text)
    tokens = [t for t in preprocess(text) if len(t) > 2 and t[0].isalpha()]
    words = len(text.split())
    tips = []
    if not re.search(r"\S+@\S+\.\w+", text):
        tips.append("Add an email address.")
    for key, label in (("education", "Education"), ("experience", "Experience or Internship"),
                       ("projects", "Projects")):
        if key not in sections:
            tips.append(f"Add a clearly headed {label} section.")
    if len(skills) < 5:
        tips.append("List the specific tools and languages you have used.")
    if not re.search(r"\d+\s*%|\b\d+\+?\s+(users|records|projects|students|clients)", text, re.I):
        tips.append("Quantify results, for example accuracy, users or time saved.")
    if words < 200:
        tips.append("The resume is short. Describe what you built and your role in it.")
    elif words > 900:
        tips.append("The resume is long. Trim it to the most relevant one or two pages.")
    return {
        "education": sections.get("education", ""),
        "experience": sections.get("experience", ""),
        "keywords": [w for w, _ in Counter(tokens).most_common(12)],
        "suggestions": tips,
        "word_count": words,
    }
