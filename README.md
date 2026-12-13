AI Resume & Job Matcher

I built this project to make the process of comparing a resume with a job description easier.

The application takes a PDF resume and a job description as input, then checks how closely they match. It uses NLP techniques to compare the meaning of both texts and also identifies skills that are present or missing in the resume.

What it does

- Upload a resume in PDF format.
- Extract text from the uploaded resume.
- Compare the resume with a job description.
- Calculate a semantic similarity score.
- Identify skills mentioned in the resume.
- Show matched and missing skills.
- Display the results through a simple web interface.

Technologies Used

- Python
- Streamlit
- Sentence Transformers
- Scikit-learn
- PyMuPDF
- NumPy
- Pandas

How the matching works

The project uses the pre-trained "all-MiniLM-L6-v2" model from Sentence Transformers.

Instead of relying only on exact word matching, the model converts the resume and job description into numerical embeddings. Cosine similarity is then used to calculate how closely the two texts are related.

A separate skill detection module checks for technical skills and identifies which required skills are found or missing.

Project Structure

AI-Resume-Job-Matcher/
│
├── app.py
├── main.py
├── requirements.txt
│
├── ml/
│   ├── __init__.py
│   ├── matching_model.py
│   └── skills_detector.py
│
├── utils/
│   ├── __init__.py
│   └── resume_parser.py
│
└── tests/
    └── test_project.py

Getting Started

Clone the repository:

git clone YOUR_REPOSITORY_URL

Move into the project directory:

cd AI-Resume-Job-Matcher

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install the required packages:

pip install -r requirements.txt

Run the Application

streamlit run app.py

Run Tests

python -m pytest -v

Limitations

- The current skill detector uses a predefined list of technical skills.
- The similarity score represents textual similarity, not the probability of getting hired.
- Scanned PDFs without extractable text are not supported.

Future Improvements

- Better skill extraction.
- Resume improvement suggestions.
- Evaluation using a labelled dataset.

---

Note: This is a learning project built to explore Python, NLP, semantic similarity and practical machine learning applications.