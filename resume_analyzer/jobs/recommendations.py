from nlp_engine.job_matching import similarity_scores

from .models import Job, JobMatch


def refresh_matches(resume):
    jobs = list(Job.objects.prefetch_related("required_skills"))
    texts = [" ".join([j.title, j.description, *(s.name for s in j.required_skills.all())])
             for j in jobs]
    scores = similarity_scores(resume.extracted_text, texts)
    JobMatch.objects.filter(resume=resume).delete()
    JobMatch.objects.bulk_create(
        JobMatch(resume=resume, job=j, similarity_score=s) for j, s in zip(jobs, scores))
