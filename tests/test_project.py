# ==========================================
# AI RESUME AND JOB MATCHER
# Unit Tests
# ==========================================

from ml.matching_model import calculate_similarity
from ml.skills_detector import analyze_skills, extract_skills


# Test 1: Similarity score should be positive

def test_similarity_score():

    resume = "Python SQL Pandas"

    job = "Python SQL Machine Learning"

    score = calculate_similarity(resume, job)

    assert score > 0


# Test 2: Similarity should be between 0 and 100

def test_similarity_range():

    resume = "Python SQL"

    job = "Python SQL"

    score = calculate_similarity(resume, job)

    assert 0 <= score <= 100


# Test 3: Identical documents should have 100% similarity

def test_identical_documents():

    text = "Python SQL Machine Learning"

    score = calculate_similarity(text, text)

    assert score == 100.0


# Test 4: Skills should be extracted correctly

def test_skill_extraction():

    text = "I know Python, SQL and Pandas"

    skills = extract_skills(text)

    assert "python" in skills
    assert "sql" in skills
    assert "pandas" in skills


# Test 5: Missing skills should be identified

def test_missing_skills():

    resume = "Python SQL Pandas"

    job = "Python SQL Pandas Machine Learning"

    result = analyze_skills(resume, job)

    assert "python" in result["matched_skills"]

    assert "machine learning" in result["missing_skills"]