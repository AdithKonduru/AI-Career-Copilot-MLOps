from src.rag.vector_store import collection


def retrieve(query_embedding):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=3
    )

    return results