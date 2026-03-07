from typing import List
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

def summarize_chunks(chunks: List[str]) -> str:

    total_chunks = len(chunks)

    # Smart selection based on doc size
    if total_chunks <= 10:
        # Small doc - use all chunks
        selected_chunks = chunks
    elif total_chunks <= 50:
        # Medium doc - use every 3rd chunk
        selected_chunks = chunks[::3][:15]
    else:
        # Large doc - take from beginning middle and end
        start = chunks[:5]
        middle = chunks[total_chunks//2 - 2 : total_chunks//2 + 3]
        end = chunks[-5:]
        selected_chunks = start + middle + end

    combined_text = " ".join(selected_chunks)

    words = combined_text.split()
    if len(words) > 800:
        combined_text = " ".join(words[:800])

    prompt = f"""You are a document summarizer.
Read the following content and write a clear concise summary.
Cover the main topics and key points.
Write in 5 to 8 sentences.

Document:
{combined_text}

Summary:"""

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