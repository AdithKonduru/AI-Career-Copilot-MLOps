from src.rag.embeddings import create_embeddings
from src.rag.vector_store import store_documents
from src.rag.retriever import retrieve
from src.utils.mlflow_logger import log_experiment
from src.utils.file_loader import load_pdf
from src.models.ats_model import calculate_ats_score
from src.utils.logger import logger

import ollama


def analyze_resume(
    resume_bytes,
    job_description
):

    logger.info("Loading PDF")

    text = load_pdf(resume_bytes)

    logger.info("Creating Chunks")

    chunks = [
        text[i:i+500]
        for i in range(0, len(text), 500)
    ]

    logger.info("Generating Embeddings")

    embeddings = create_embeddings(chunks)

    logger.info("Storing in ChromaDB")

    store_documents(
        chunks,
        embeddings
    )

    query_embedding = embeddings[0]

    retrieved = retrieve(query_embedding)

    context = retrieved["documents"][0][0]

    logger.info("Calculating ATS Score")

    ats_score = calculate_ats_score(
        text,
        job_description
    )

    prompt = f"""
    You are an AI Career Copilot.

    Analyze this resume.

    Resume:
    {context}

    Job Description:
    {job_description}

    ATS Score:
    {ats_score}

    Provide:
    1. Missing Skills
    2. Resume Improvements
    3. Suggested Projects
    4. Interview Questions
    5. Career Roadmap
    """

    logger.info("Calling Ollama")

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    log_experiment()

    logger.info("Analysis Completed")

    return {
        "ATS_Score": ats_score,
        "AI_Response": response["message"]["content"]
    }