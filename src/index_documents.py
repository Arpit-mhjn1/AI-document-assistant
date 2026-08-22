import glob
import os

from src.rag.document_loader import load_document
from src.rag.text_splitter import split_document
from src.rag.embeddings import create_embeddings
from src.rag.vector_store import store_documents


def index_documents():

    print("\n--- Document Indexing ---")

    txt_files = glob.glob("data/*.txt")
    pdf_files = glob.glob("data/*.pdf")

    files = txt_files + pdf_files

    if not files:
        print("No documents found in data/")
        return

    all_chunks = []
    all_sources = []

    for file in files:

        print(f"Loading: {file}")

        document = load_document(file)

        chunks = split_document(document)

        print(f"Chunks created: {len(chunks)}")

        all_chunks.extend(chunks)

        for _ in chunks:
            all_sources.append(os.path.basename(file))

    if not all_chunks:
        print("No chunks were created.")
        return

    print(f"\nTotal files: {len(files)}")
    print(f"Total chunks: {len(all_chunks)}")

    print("\nCreating embeddings...")

    embeddings = create_embeddings(all_chunks)

    print(f"Embeddings created: {len(embeddings)}")
    print(f"Embedding dimensions: {len(embeddings[0])}")

    print("\nStoring documents in ChromaDB...")

    collection = store_documents(
        all_chunks,
        embeddings,
        all_sources
    )

    print(f"Documents stored successfully!")
    print(f"Collection: {collection.name}")
    print(f"Total chunks in ChromaDB: {collection.count()}")


if __name__ == "__main__":
    index_documents()