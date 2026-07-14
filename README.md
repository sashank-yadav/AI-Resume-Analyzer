# AI Resume Analyzer

An AI-powered Resume Analyzer built using FastAPI and Google Gemini.

## Features

- Upload PDF resumes
- Extract text using PyMuPDF
- Analyze resumes using Google Gemini
- ATS-style resume feedback
- REST API built with FastAPI
- Interactive API documentation using Swagger UI

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- PyMuPDF
- Uvicorn

## Installation

```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git

cd ai-resume-analyzer

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app:app --reload
```

## API Endpoint

```
POST /upload
```

## Future Improvements

- ATS Score
- Resume Suggestions
- Skill Gap Analysis
- React Frontend
