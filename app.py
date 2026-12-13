import streamlit as st
import tempfile
import os

from ml.matching_model import calculate_similarity
from ml.skills_detector import analyze_skills
from utils.resume_parser import extract_text_from_pdf


st.set_page_config(
    page_title="AI Resume Matcher",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume & Job Matcher")

st.write(
    "Upload your resume and compare it "
    "with a job description using AI and NLP."
)

st.caption("Powered by Sentence Transformers")

st.divider()

st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the complete job description here:",
    height=200,
    placeholder="Enter job requirements..."
)

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                suffix=".pdf",
                delete=False
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.spinner("Extracting resume text..."):
                resume = extract_text_from_pdf(temp_path)

            if not resume or not resume.strip():
                st.error(
                    "No text found in PDF. "
                    "Please upload a text-based PDF."
                )

            else:
                with st.spinner("Analyzing resume using AI..."):

                    match_score = calculate_similarity(
                        resume,
                        job_description
                    )

                    result = analyze_skills(
                        resume,
                        job_description
                    )

                st.success("Resume analysis completed!")

                st.divider()

                st.header("3. Resume Analysis Report")

                st.metric(
                    label="Semantic Match Score",
                    value=f"{match_score}%"
                )

                st.progress(
                    min(max(match_score / 100, 0.0), 1.0)
                )

                st.info(
                    "This score represents semantic similarity "
                    "between the resume and job description. "
                    "It is not a hiring probability."
                )

                st.divider()

                st.header("4. Skills Analysis")

                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("✅ Matched Skills")

                    if result["matched_skills"]:
                        for skill in result["matched_skills"]:
                            st.write(f"✓ {skill}")
                    else:
                        st.write("No matching skills found.")

                with col2:
                    st.subheader("❌ Missing Skills")

                    if result["missing_skills"]:
                        for skill in result["missing_skills"]:
                            st.write(f"• {skill}")
                    else:
                        st.write("No missing skills found.")

                st.divider()

                st.subheader("5. Skills Found in Resume")

                st.write(result["resume_skills"])

        except Exception as error:
            st.error(f"Analysis failed: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)