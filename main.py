# ==========================================
# AI RESUME AND JOB MATCHER
# Main Application
# ==========================================

from ml.matching_model import calculate_similarity
from ml.skills_detector import analyze_skills
from utils.resume_parser import extract_text_from_pdf


def get_text_input(message):

    print(f"\n{message}")
    print("(Enter a blank line to finish)\n")

    lines = []

    while True:

        line = input()

        if line == "":
            break

        lines.append(line)

    return "\n".join(lines)


print("\n====================================")
print("       AI RESUME AND JOB MATCHER")
print("====================================")


# Step 1: Select resume input method

print("\nSelect Resume Input Method:")

print("1. Enter Resume Text")
print("2. Upload PDF using file path")

choice = input("\nEnter your choice (1/2): ")


# Step 2: Get resume

if choice == "1":

    resume = get_text_input("Paste your Resume:")

elif choice == "2":

    pdf_path = input("\nEnter PDF file path: ").strip()
    pdf_path = pdf_path.strip('"')

    try:

        resume = extract_text_from_pdf(pdf_path)

        print("\nPDF text extracted successfully!")

    except Exception as error:

        print("\nError:", error)
        resume = ""

else:

    print("\nInvalid choice.")
    resume = ""


# Step 3: Get Job Description

job_description = get_text_input(
    "Paste the Job Description:"
)


# Step 4: Analyze Resume

if resume.strip() and job_description.strip():

    match_score = calculate_similarity(
        resume,
        job_description
    )

    skill_analysis = analyze_skills(
        resume,
        job_description
    )

    # Step 5: Display Report

    print("\n====================================")
    print("          ANALYSIS REPORT")
    print("====================================")

    print(f"\nResume Match Score: {match_score}%")

    print("\nResume Skills:")
    print(skill_analysis["resume_skills"])

    print("\nRequired Skills:")
    print(skill_analysis["required_skills"])

    print("\nMatched Skills:")
    print(skill_analysis["matched_skills"])

    print("\nMissing Skills:")
    print(skill_analysis["missing_skills"])

    print("\n====================================")
    print("          ANALYSIS COMPLETED")
    print("====================================")

else:

    print("\nUnable to analyze. Check your inputs.")