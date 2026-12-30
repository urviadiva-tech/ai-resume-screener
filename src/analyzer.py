import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.parser import parse_resume

# Load the GEMINI_API_KEY from the .env file
load_dotenv()
client = genai.Client()

def analyze_resume(resume_text: str, job_description: str, mode: str = "recruiter") -> dict:
    prompt = f"""
    Compare the following Resume against the Job Description.
    Return ONLY a valid JSON object with these exact keys:
    - "candidate_name": string (extract from resume, or "Unknown")
    - "matched_skills": list of strings (skills required in JD that are present in resume)
    - "missing_skills": list of strings (skills required in JD that are missing from resume)
    - "summary": string (if mode is '{mode}': for 'recruiter', give a 2-sentence HR hiring recommendation; for 'job_seeker', give 2 sentences of advice to improve the resume)
    - "action_items": list of 2 strings (for 'recruiter', 2 tailored interview questions; for 'job_seeker', 2 specific resume rewrite tips)

    Job Description:
    {job_description}

    Resume:
    {resume_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )
    return json.loads(response.text)

if __name__ == "__main__":
    sample_resume = parse_resume("data/sample_resume.pdf")
    sample_jd = """
    Looking for a Data Science Intern skilled in Python, SQL, Machine Learning, 
    NLP, and Data Visualization to build predictive models and analyze real-world data.
    """
    result = analyze_resume(sample_resume, sample_jd, mode="job_seeker")
    print(json.dumps(result, indent=2))
