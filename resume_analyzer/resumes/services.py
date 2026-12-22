from jobs.models import Skill
from jobs.recommendations import refresh_matches
from nlp_engine.resume_analysis import analyze
from nlp_engine.skill_extraction import extract_skills


def process_resume(resume):
    catalogue = {s.name: s for s in Skill.objects.all()}
    found = extract_skills(resume.extracted_text,
                           [(s.name, s.category, s.alias_list()) for s in catalogue.values()])
    resume.skills.set([catalogue[name] for name in found])
    resume.analysis = analyze(resume.extracted_text, found)
    resume.save(update_fields=["analysis"])
    refresh_matches(resume)
