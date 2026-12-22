import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from docx import Document

from .models import Resume


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class FlowTests(TestCase):
    def test_upload_analyze_and_privacy(self):
        call_command("seed_data", verbosity=0)
        self.client.force_login(User.objects.create_user("a", password="x"))
        doc, buf = Document(), BytesIO()
        for line in ["a@example.com", "Education", "B.Tech", "Skills",
                     "Python, Django, SQL, HTML, CSS and teamwork"]:
            doc.add_paragraph(line)
        doc.save(buf)
        response = self.client.post(reverse("upload"), {
            "file": SimpleUploadedFile("cv.docx", buf.getvalue())})
        resume = Resume.objects.get()
        self.assertRedirects(response, reverse("analysis", args=[resume.pk]))
        for name in ("analysis", "recommendations"):
            self.assertContains(self.client.get(reverse(name, args=[resume.pk])), "Python")
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)

        self.client.force_login(User.objects.create_user("b", password="x"))
        self.assertEqual(self.client.get(reverse("analysis", args=[resume.pk])).status_code, 404)
