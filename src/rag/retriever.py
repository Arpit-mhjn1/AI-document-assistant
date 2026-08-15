import chromadb

from src.rag.embeddings import model


client = chromadb.PersistentClient(
    path="data/chroma_db"
)


collection = client.get_or_create_collection(
    name="company_policy"
)


def retrieve_documents(query):

    query_embedding = model.encode([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=2
    )

    return results