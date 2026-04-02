import streamlit as st
from utils import extract_text, clean_text, get_similarity, extract_skills

st.set_page_config(page_title="AI Resume Screener", layout="wide")

st.title("📄 AI Resume Screening System")

# Job Description Input
job_desc = st.text_area("Enter Job Description")

# Upload resumes
uploaded_files = st.file_uploader(
    "Upload Resumes (PDF/DOCX)", 
    accept_multiple_files=True
)

if uploaded_files and job_desc:
    results = []

    clean_jd = clean_text(job_desc)
    jd_skills = extract_skills(job_desc)

    st.subheader("🧠 Job Description Skills")
    st.write(jd_skills)

    for file in uploaded_files:
        resume_text = extract_text(file)
        clean_resume = clean_text(resume_text)

        # Similarity Score
        score = get_similarity(clean_resume, clean_jd)

        # Skill Extraction
        resume_skills = extract_skills(resume_text)

        # Matching Skills
        matched_skills = list(set(jd_skills) & set(resume_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))

        results.append({
            "name": file.name,
            "score": score,
            "matched": matched_skills,
            "missing": missing_skills
        })

    # Sort by score
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    st.subheader("📊 Candidate Ranking")

    for res in results:
        st.markdown(f"### 📌 {res['name']}")
        st.write(f"✅ Match Score: {round(res['score']*100,2)}%")

        st.write("🟢 Matched Skills:")
        st.write(res["matched"] if res["matched"] else "None")

        st.write("🔴 Missing Skills:")
        st.write(res["missing"] if res["missing"] else "None")

        st.markdown("---")