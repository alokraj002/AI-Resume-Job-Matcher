from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the pre-trained semantic model
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_similarity(resume, job_description):

    if not resume.strip() or not job_description.strip():
        return 0.0

    # Convert text into semantic embeddings
    embeddings = model.encode([resume, job_description])

    # Calculate cosine similarity
    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    # Convert into percentage
    score = max(0, min(100, similarity * 100))

    return round(float(score), 2)