import requests
from app.config import CHAT_API_URL, API_KEY, CHAT_MODEL


def generate_answer(query, docs):
    context = "\n\n".join([d["text"] for d in docs])

    prompt = f"""
Answer using only the context.

Context:
{context}

Question:
{query}
"""

    response = requests.post(
        CHAT_API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": CHAT_MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    return response.json()["choices"][0]["message"]["content"]