from sklearn.metrics.pairwise import cosine_similarity
from src.rag.embeddings import create_embeddings


def calculate_ats_score(
    resume_text,
    job_description
):

    embeddings = create_embeddings([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    score = float(similarity * 100)

    return round(score, 2)