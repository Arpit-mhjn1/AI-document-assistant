import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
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

    response = client.responses.create(
        model="gpt-5.6",
        input=prompt
    )

    return response.output_text