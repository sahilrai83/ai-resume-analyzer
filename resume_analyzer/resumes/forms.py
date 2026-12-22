from django import forms
from django.conf import settings
from django.core.validators import FileExtensionValidator

from .extractor import extract_text


class UploadForm(forms.Form):
    file = forms.FileField(label="Resume (PDF or DOCX, up to 5 MB)",
                           validators=[FileExtensionValidator(["pdf", "docx"])],
                           widget=forms.ClearableFileInput(attrs={"accept": ".pdf,.docx"}))

    def clean_file(self):
        f = self.cleaned_data["file"]
        if f.size > settings.MAX_RESUME_BYTES:
            raise forms.ValidationError("The file is larger than 5 MB.")
        try:
            self.text = extract_text(f, f.name)
        except Exception as exc:  # parsers raise many types for damaged files
            raise forms.ValidationError("This file could not be read. Is it a valid PDF or DOCX?") from exc
        if len(self.text) < 50:
            raise forms.ValidationError("Very little text was found. Scanned image resumes are not supported.")
        return f
