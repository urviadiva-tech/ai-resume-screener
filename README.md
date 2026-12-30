# AI Resume Screening & ATS Analyzer

A real-time, dataset-independent AI web application that evaluates resumes against any target Job Description using local deep learning embeddings and Generative AI.

🔗 **Live Demo:** [Launch AI Resume Screener](https://ai-resume-screener-95fwupzlxvuocqtdlpg42r.streamlit.app/)

## Key Features
- **Dual-Mode Architecture:**
  - **Recruiter Mode:** Bulk-upload multiple PDF/DOCX resumes, automatically rank candidates on a leaderboard, generate tailored interview questions, and export results to CSV.
  - **Job Seeker Mode:** Analyze your personal resume against a target job posting to discover missing keywords, ATS match score, and actionable improvement tips.
- **Zero-Shot & Dataset-Independent:** Works dynamically on any industry or role without relying on hardcoded skill lists or pre-trained CSV datasets.
- **Hybrid AI Pipeline:**
  - **Document Parsing:** `PyMuPDF` & `python-docx` for multi-format text extraction and normalization.
  - **Semantic Matching:** `Sentence-Transformers` (`all-MiniLM-L6-v2`) + `Scikit-learn` Cosine Similarity for contextual vector scoring.
  - **Skill & Gap Intelligence:** `Google Gemini API` (`gemini-3.5-flash-lite`) with structured JSON output for skill extraction and explainable HR feedback.

## Tech Stack
- **Frontend:** Streamlit, Pandas
- **Machine Learning / NLP:** Sentence-Transformers, Scikit-learn, PyTorch
- **Generative AI:** Google GenAI SDK (`gemini-3.5-flash-lite`)
- **Document Processing:** PyMuPDF (`fitz`), python-docx

## Run Locally
```bash
git clone https://github.com
cd ai-resume-screener
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
# Add GEMINI_API_KEY="your_key" to a .env file
streamlit run app.py
```
