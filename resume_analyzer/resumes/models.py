from django.conf import settings
from django.db import models


class Resume(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    file = models.FileField(upload_to="resumes/")
    original_name = models.CharField(max_length=255)
    extracted_text = models.TextField(blank=True)
    analysis = models.JSONField(default=dict)
    skills = models.ManyToManyField("jobs.Skill", blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.user}: {self.original_name}"
