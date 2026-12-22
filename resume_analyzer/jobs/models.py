from django.db import models


class Skill(models.Model):
    CATEGORIES = [("language", "Programming languages"), ("framework", "Frameworks"),
                  ("database", "Databases"), ("ml", "Machine learning"), ("data", "Data science"),
                  ("web", "Web development"), ("tool", "Tools"), ("soft", "Soft skills")]
    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    aliases = models.CharField(max_length=300, blank=True,
                               help_text="Comma-separated search phrases; replaces the name when set.")

    class Meta:
        ordering = ["name"]

    def alias_list(self):
        return [a.strip() for a in self.aliases.split(",") if a.strip()]

    def __str__(self):
        return self.name


class Job(models.Model):
    title = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    description = models.TextField()
    required_skills = models.ManyToManyField(Skill, blank=True)
    experience = models.CharField(max_length=80, blank=True)
    location = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return f"{self.title} at {self.company}"


class JobMatch(models.Model):
    resume = models.ForeignKey("resumes.Resume", on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    similarity_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-similarity_score"]
        constraints = [models.UniqueConstraint(fields=["resume", "job"], name="one_match_per_job")]
