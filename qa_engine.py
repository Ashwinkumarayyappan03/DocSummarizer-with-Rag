from typing import List
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

def answer_question(question: str, relevant_chunks: List[str]) -> str:

    context = " ".join(relevant_chunks)

    words = context.split()
    if len(words) > 800:
        context = " ".join(words[:800])

    if not context.strip():
        return "No relevant content found in the document."

    prompt = f"""You are a precise document assistant.
Read the context carefully and answer the question accurately.
Extract the exact answer from the context.
If the answer is not in the context say exactly: 'This information is not found in the document.'
Do not guess or make up anything.

Context:
{context}

Question: {question}

Answer:"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            }
        )
        result = response.json()
        return result["response"].strip()

    except Exception as e:
        return f"Ollama error: {str(e)}"