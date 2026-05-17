from sentence_transformers import SentenceTransformer

model = None


def get_model():

    global model

    if model is None:
        model = SentenceTransformer("all-MiniLM-L6-v2")

    return model


def create_embeddings(text_chunks):

    embedding_model = get_model()

    embeddings = embedding_model.encode(text_chunks)

    return embeddings