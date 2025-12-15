import streamlit as st
from resume_parser import parse_resume
from job_matcher import keyword_match, semantic_match

# ---- Skill Whitelist (IMPORTANT) ----
VALID_SKILLS = [
    "python", "sql", "pandas", "numpy", "excel",
    "power bi", "tableau", "etl", "statistics",
    "machine learning", "aws", "azure",
    "git", "github", "data analysis",
    "visualization", "dashboards", "databases"
]

# ---- Page Config ----
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("🧠 AI Resume Analyzer + Job Match System")
st.write("Upload your resume and paste a job description to get a match score!")

# ---- Resume Upload ----
resume_file = st.file_uploader(
    "📄 Upload your Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

# ---- Job Description Input ----
job_description = st.text_area("📝 Paste Job Description Here")

# ---- Analyze Button ----
if st.button("🔍 Analyze Resume"):

    if resume_file is None:
        st.error("❌ Please upload your resume.")

    elif job_description.strip() == "":
        st.error("❌ Please paste the job description.")

    else:
        with st.spinner("Analyzing resume... ⏳"):

            # ---- Detect file type ----
            file_type = resume_file.name.split(".")[-1].lower()

            # ---- Parse Resume ----
            resume_text = parse_resume(resume_file, file_type)

            if resume_text.strip() == "":
                st.error("❌ Could not extract text from resume.")

            else:
                # ---- Keyword Matching ----
                matched_keywords, missing_keywords = keyword_match(
                    resume_text, job_description
                )

                # ---- Semantic Matching ----
                semantic_score = semantic_match(
                    resume_text, job_description
                )

                score_percent = semantic_score * 100

                # ---- Keyword Match Results ----
                st.subheader("🎯 Keyword Match Result")
                st.write("✅ **Matched Keywords:**", matched_keywords)
                st.write("❌ **Missing Keywords:**", missing_keywords)

                # ---- Semantic Score ----
                st.subheader("🧠 Semantic Similarity (AI-based)")
                st.metric(
                    "Resume–JD Match Score",
                    f"{score_percent:.2f}%"
                )

                # ---- Progress Bar ----
                st.subheader("📊 Match Score Visualization")
                st.progress(int(score_percent))

                # ---- Job Fit Verdict ----
                st.subheader("🧾 Job Fit Verdict")

                if score_percent >= 75:
                    st.success("✅ Strong Fit – Ready for Interview")
                elif score_percent >= 50:
                    st.warning("⚠️ Moderate Fit – Upskilling Recommended")
                else:
                    st.error("❌ Low Fit – Significant Skill Gap")

                # ---- Filtered Skill Gap Summary ----
                st.subheader("🚀 Top Skill Gaps to Improve")

                filtered_missing = [
                    skill for skill in missing_keywords
                    if skill.lower() in VALID_SKILLS
                ]

                top_missing = filtered_missing[:8]

                if top_missing:
                    for skill in top_missing:
                        st.write(f"• {skill.capitalize()}")
                else:
                    st.write("🎉 No major technical skill gaps detected!")

                # ---- Extracted Resume Text ----
                with st.expander("📄 View Extracted Resume Text"):
                    st.write(resume_text)
