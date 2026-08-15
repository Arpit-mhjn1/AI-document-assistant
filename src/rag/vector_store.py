import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")

collection = client.get_or_create_collection(
    name="company_policy"
)


def store_documents(chunks, embeddings, sources):

    # Make sure chunks and embeddings have same length
    if len(chunks) != len(embeddings):
        raise ValueError(
            f"Mismatch: {len(chunks)} chunks but "
            f"{len(embeddings)} embeddings"
        )

    # Make sure sources and chunks have same length
    if len(chunks) != len(sources):
        raise ValueError(
            f"Mismatch: {len(chunks)} chunks but "
            f"{len(sources)} sources"
        )

    # Create unique IDs
    ids = [
        f"{sources[i]}_{i}"
        for i in range(len(chunks))
    ]

    # Create metadata for every chunk
    metadatas = [
        {"source": sources[i]}
        for i in range(len(chunks))
    ]

    # Use upsert so running the program again
    # does not cause duplicate ID errors
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection