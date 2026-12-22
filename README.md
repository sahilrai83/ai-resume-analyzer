# AI-Powered Resume Analyzer & Job Recommendation System

A Django web application that reads PDF and DOCX resumes, extracts skills, recommends jobs and shows which skills are missing.

## Features

- Registration, login, profile and password change
- PDF and DOCX resume upload with type and size checks
- Skill extraction with spaCy `PhraseMatcher`
- Education, experience and keyword analysis with improvement suggestions
- Job ranking using TF-IDF and cosine similarity
- Missing skill detection for each job
- Dashboard with upload history and a skills chart
- Admin management of users, jobs and skills

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, Bootstrap 5, JavaScript, Chart.js |
| Database | SQLite |
| NLP and ML | spaCy, NLTK, scikit-learn |
| Text extraction | PyMuPDF, python-docx |

## How it works

```mermaid
flowchart LR
    A[Upload resume] --> B[Extract text]
    B --> C[Extract skills and analyze]
    C --> D[Compare with jobs]
    D --> E[Ranked matches and missing skills]
```

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/YOUR-USERNAME/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python -m nltk.downloader stopwords wordnet
python manage.py makemigrations accounts resumes jobs
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000. The admin panel is at `/admin/`.

## Tests

```bash
python manage.py test
```

## Project structure

```text
accounts/          registration, login, profile
resumes/           upload, text extraction, analysis, dashboard
jobs/              jobs, skills, matching, sample data
nlp_engine/        preprocessing, skill extraction, similarity
resume_analyzer/   project settings and URLs
templates/         HTML pages
static/            stylesheet
```

## Limitations

- Scanned, image-only resumes are not supported (no OCR).
- Only skills in the skill list are detected. Add more in the admin panel.
- Education and experience are detected from standard section headings.
- Match scores measure text similarity, not the chance of being hired.
- Sample companies and jobs are fictional.

## Author

**Sahil Rai**, Software Engineering student, Indore Institute
