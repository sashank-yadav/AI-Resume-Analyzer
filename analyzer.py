import google.generativeai as genai
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the resume below.

Return ONLY valid JSON.

Do NOT include markdown.
Do NOT use ```json.
Do NOT explain anything.

Return exactly this JSON format:

{{
    "ats_score": 0,
    "resume_score": 0,
    "strengths": [],
    "weaknesses": [],
    "missing_skills": [],
    "grammar_issues": [],
    "suggestions": []
}}

Resume:

{resume_text}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    # Remove markdown if Gemini returns it
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)