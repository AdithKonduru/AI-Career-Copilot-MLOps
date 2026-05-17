import chromadb
import uuid

client = chromadb.PersistentClient(
    path="./data/chroma"
)

collection = client.get_or_create_collection(
    "career_copilot"
)


def store_documents(chunks, embeddings):

    for idx, chunk in enumerate(chunks):

        collection.add(
            documents=[chunk],
            embeddings=[embeddings[idx].tolist()],
            ids=[str(uuid.uuid4())]
        )