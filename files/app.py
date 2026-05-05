import streamlit as st
from files.utils import (
    extract_text_from_pdf,
    extract_email,
    extract_phone,
    extract_name,
    extract_skills,
    compare_with_jd
)

st.set_page_config(page_title="Resume Analyzer", layout="centered")
st.title("📄 Resume Analyzer")
st.write("Upload your resume and job description to see your skill match.")

uploaded_resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the job description here:")

if uploaded_resume and job_description:
    with st.spinner("Analyzing your resume..."):
        resume_text = extract_text_from_pdf(uploaded_resume)

        name = extract_name(resume_text)
        email = extract_email(resume_text)
        phone = extract_phone(resume_text)
        skills = extract_skills(resume_text)

        score, missing_skills = compare_with_jd(skills, job_description)

    st.subheader("📋 Extracted Information")
    st.markdown(f"**Name:** {name}")
    st.markdown(f"**Email:** {email}")
    st.markdown(f"**Phone:** {phone}")
    st.markdown(f"**Skills:** {', '.join(skills) if skills else 'None found'}")

    st.subheader("🔍 Job Match Analysis")
    st.markdown(f"**Match Score:** {score}%")
    st.markdown(f"**Missing Skills (based on JD):** {', '.join(missing_skills) if missing_skills else 'None'}")

elif not uploaded_resume:
    st.warning("Please upload your resume.")
elif not job_description:
    st.warning("Please paste the job description.")


