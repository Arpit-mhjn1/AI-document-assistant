from src.rag.document_loader import load_document
from src.rag.text_splitter import split_document
from src.rag.embeddings import create_embeddings
from src.rag.vector_store import store_documents
from src.rag.retriever import retrieve_documents
from src.rag.llm import generate_answer

from dotenv import load_dotenv
import os
import glob


# -----------------------------
# Load environment variables
# -----------------------------

load_dotenv()

project_env = os.getenv("PROJECT_ENV", "development")

print("Environment:", project_env)
print("\n--- AI Document Assistant ---")
print("Project is starting...")


# -----------------------------
# Load all documents
# -----------------------------

txt_files = glob.glob("data/*.txt")
pdf_files = glob.glob("data/*.pdf")

files = txt_files + pdf_files

all_chunks = []
all_sources = []

for file in files:

    print(f"\nLoading: {file}")

    document = load_document(file)

    chunks = split_document(document)

    print("Chunks created:", len(chunks))

    all_chunks.extend(chunks)

    for chunk in chunks:
        all_sources.append(os.path.basename(file))


# -----------------------------
# Show document information
# -----------------------------

print("\n--- Documents ---")

print("Total documents:", len(files))
print("Total chunks:", len(all_chunks))


for i, chunk in enumerate(all_chunks):

    print(f"\nChunk {i + 1}:")
    print(chunk)

    print("Source:", all_sources[i])


# -----------------------------
# Create embeddings
# -----------------------------

embeddings = create_embeddings(all_chunks)

print("\n--- Embeddings ---")

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))


# -----------------------------
# Store in ChromaDB
# -----------------------------

collection = store_documents(
    all_chunks,
    embeddings,
    all_sources
)

print("\n--- Vector Store ---")

print("Documents stored successfully!")
print("Total documents:", collection.count())


# -----------------------------
# AI Document Assistant
# -----------------------------

print("\n--- AI Document Assistant ---")

print("Ask questions about the company policy.")
print("Type 'exit' to quit.")


while True:

    query = input("\nAsk your question: ")

    if query.lower().strip() == "exit":

        print("Goodbye!")
        break


    # -------------------------
    # Retrieve relevant chunks
    # -------------------------

    results = retrieve_documents(query)

    retrieved_documents = results["documents"][0]

    context = "\n\n".join(retrieved_documents)


    # -------------------------
    # Generate answer
    # -------------------------

    answer = generate_answer(
        query,
        context
    )


    print("\n--- AI Answer ---")

    print(answer)


    # -------------------------
    # Show sources
    # -------------------------

    print("\n--- Sources ---")


    if "metadatas" in results and results["metadatas"]:

        for source in results["metadatas"][0]:

            if source:

                print(
                    "-",
                    source.get("source", "Unknown")
                )

            else:

                print(
                    "- Source information not available"
                )