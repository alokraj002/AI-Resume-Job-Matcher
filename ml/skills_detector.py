# ==========================================
# AI RESUME AND JOB MATCHER
# Module: Skills Detector
# ==========================================

import re


# Step 1: Define technical skills

SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "machine learning",
    "deep learning",
    "data analysis",
    "data visualization",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "excel",
    "power bi",
    "tableau",
    "html",
    "css",
    "javascript",
    "react",
    "fastapi",
    "flask",
    "django",
    "git",
    "github"
]


# Step 2: Extract skills from text

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills


# Step 3: Analyze resume and job description

def analyze_skills(resume, job_description):

    resume_skills = extract_skills(resume)

    required_skills = extract_skills(job_description)

    matched_skills = []

    missing_skills = []

    for skill in required_skills:

        if skill in resume_skills:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }