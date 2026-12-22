# AI-Powered Resume Analyzer & Job Recommendation System

Django app that reads PDF/DOCX resumes, extracts skills, ranks jobs by TF-IDF
cosine similarity and lists missing skills.

## Setup (Python 3.10+)

    python -m venv venv
    venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
    pip install -r requirements.txt
    python -m nltk.downloader stopwords wordnet
    python manage.py makemigrations accounts resumes jobs
    python manage.py migrate
    python manage.py seed_data
    python manage.py createsuperuser
    python manage.py test
    python manage.py runserver

Open http://127.0.0.1:8000. Manage users, jobs and skills at /admin/.

## Structure

- `accounts` registration, login, profile, password change
- `resumes` upload, text extraction, analysis, dashboard
- `jobs` skills, jobs, matching records, sample data
- `nlp_engine` preprocessing, skill extraction, analysis, similarity (no Django imports)

## Limitations

- Scanned (image-only) resumes need OCR, which is not included.
- Skills are found from the skill list only; add new ones in admin.
- Education and experience are detected from standard section headings.
- Similarity scores compare text. They are not hiring probabilities.
- Sample companies and jobs are fictional.

## Before deploying

Set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS`, serve with a
WSGI server over HTTPS, run `collectstatic`, and keep `media/` private.
