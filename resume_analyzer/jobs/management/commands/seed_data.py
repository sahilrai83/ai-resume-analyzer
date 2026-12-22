from django.core.management.base import BaseCommand

from jobs.models import Job, Skill
from jobs.seed_data import JOBS, SKILLS


class Command(BaseCommand):
    help = "Load sample skills and jobs (safe to run more than once)."

    def handle(self, *args, **options):
        for category, entries in SKILLS.items():
            for entry in entries:
                name, _, aliases = entry.partition(":")
                Skill.objects.get_or_create(name=name, defaults={"category": category, "aliases": aliases})
        for title, company, location, description, required in JOBS:
            job, created = Job.objects.get_or_create(
                title=title, company=company,
                defaults={"location": location, "description": description, "experience": "0-2 years"})
            if created:
                job.required_skills.set(Skill.objects.filter(name__in=required))
        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
