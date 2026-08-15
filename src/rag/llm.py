import os
import ollama


# Ollama is running on the Windows host,
# while this application is running inside Docker.
ollama_client = ollama.Client(
    host=os.getenv(
        "OLLAMA_HOST",
        "http://host.docker.internal:11434"
    )
)


def generate_answer(query, context):

    prompt = f"""
You are an AI Document Assistant.

Answer the user's question using ONLY the provided context.

If the answer is not present in the context, say:
"I don't know based on the provided document."

Context:
{context}

Question:
{query}

Answer:
"""

    response = ollama_client.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]