from collections import Counter

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from jobs.models import Job

from .forms import UploadForm
from .models import Resume
from .services import process_resume


def _owned(request, pk):
    return get_object_or_404(Resume, pk=pk, user=request.user)


@login_required
def dashboard(request):
    resumes = Resume.objects.filter(user=request.user).prefetch_related("skills")
    latest = resumes.first()
    skills = list(latest.skills.all()) if latest else []
    counts = Counter(s.get_category_display() for s in skills)
    return render(request, "dashboard.html", {
        "resumes": resumes, "latest": latest, "skill_count": len(skills),
        "matches": latest.jobmatch_set.select_related("job")[:5] if latest else [],
        "chart": {"labels": list(counts), "values": list(counts.values())},
    })


@login_required
def upload(request):
    form = UploadForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        f = form.cleaned_data["file"]
        with transaction.atomic():
            resume = Resume.objects.create(user=request.user, file=f, original_name=f.name,
                                           extracted_text=form.text)
            process_resume(resume)
        return redirect("analysis", pk=resume.pk)
    return render(request, "form.html", {"title": "Upload resume", "forms": [form],
                                         "action": "Analyze resume", "multipart": True})


@login_required
def analysis(request, pk):
    resume = _owned(request, pk)
    return render(request, "analysis.html", {"resume": resume, "skills": resume.skills.all()})


@login_required
def recommendations(request, pk):
    resume = _owned(request, pk)
    have = set(resume.skills.all())
    rows = []
    for match in resume.jobmatch_set.select_related("job").prefetch_related("job__required_skills"):
        need = set(match.job.required_skills.all())
        rows.append({"match": match, "have": sorted(need & have, key=str),
                     "missing": sorted(need - have, key=str)})
    return render(request, "recommendations.html", {"resume": resume, "rows": rows})


@login_required
@require_POST
def refresh(request, pk):
    process_resume(_owned(request, pk))
    messages.success(request, "Analysis updated with the latest skills and jobs.")
    return redirect("recommendations", pk=pk)


@login_required
@require_POST
def delete(request, pk):
    resume = _owned(request, pk)
    resume.file.delete(save=False)
    resume.delete()
    messages.success(request, "Resume deleted.")
    return redirect("dashboard")


@staff_member_required
def statistics(request):
    return render(request, "statistics.html", {"stats": [
        ("Users", User.objects.count()), ("Resumes", Resume.objects.count()),
        ("Jobs", Job.objects.count())]})
