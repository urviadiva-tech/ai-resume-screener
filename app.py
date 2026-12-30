import os
import tempfile
import pandas as pd
import streamlit as st
from src.parser import parse_resume
from src.scorer import calculate_match_score
from src.analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("AI Resume Screening & ATS Analyzer")

with st.sidebar:
    st.header("1. Select Mode")
    app_mode = st.radio(
        "Who are you?",
        ["Recruiter (Rank Multiple Resumes)", "Job Seeker (Check My Resume)"]
    )
    mode_key = "recruiter" if "Recruiter" in app_mode else "job_seeker"

    st.header("2. Job Description")
    job_description = st.text_area("Paste the target Job Description here:", height=250)

st.header("3. Upload Resume(s)")
uploaded_files = st.file_uploader(
    "Upload PDF or DOCX files",
    type=["pdf", "docx"],
    accept_multiple_files=(mode_key == "recruiter")
)

if st.button("Analyze Resume(s)", type="primary"):
    if not job_description.strip():
        st.error("Please paste a Job Description in the sidebar first.")
    elif not uploaded_files:
        st.error("Please upload at least one resume.")
    else:
        files_list = uploaded_files if isinstance(uploaded_files, list) else [uploaded_files]
        results = []

        with st.spinner("Analyzing resume(s) with AI..."):
            for uploaded_file in files_list:
                suffix = os.path.splitext(uploaded_file.name)[1]
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                    tmp.write(uploaded_file.read())
                    tmp_path = tmp.name

                try:
                    resume_text = parse_resume(tmp_path)
                    score = calculate_match_score(resume_text, job_description)
                    analysis = analyze_resume(resume_text, job_description, mode=mode_key)

                    results.append({
                        "Candidate Name": analysis.get("candidate_name", uploaded_file.name),
                        "Match Score (%)": score,
                        "Matched Skills": ", ".join(analysis.get("matched_skills", [])),
                        "Missing Skills": ", ".join(analysis.get("missing_skills", [])),
                        "Summary": analysis.get("summary", ""),
                        "Action Items": analysis.get("action_items", [])
                    })
                except Exception as e:
                    st.error(f"Error processing {uploaded_file.name}: {e}")
                finally:
                    os.remove(tmp_path)

        if results:
            results.sort(key=lambda x: x["Match Score (%)"], reverse=True)

            if mode_key == "recruiter":
                st.subheader("Candidate Leaderboard")
                df = pd.DataFrame(results).drop(columns=["Summary", "Action Items"])
                st.dataframe(df, use_container_width=True)

                csv = df.to_csv(index=False).encode("utf-8")
                st.download_button("Download Leaderboard CSV", csv, "ranked_candidates.csv", "text/csv")

            st.subheader("Detailed AI Analysis")
            for idx, res in enumerate(results, start=1):
                with st.expander(f"#{idx} — {res['Candidate Name']} ({res['Match Score (%)']}% Match)", expanded=True):
                    st.write(f"**Matched Skills:** {res['Matched Skills'] or 'None'}")
                    st.write(f"**Missing Skills:** {res['Missing Skills'] or 'None'}")
                    st.info(res["Summary"])
                    st.write("**Recommended Next Steps / Questions:**")
                    for item in res["Action Items"]:
                        st.write(f"- {item}")
