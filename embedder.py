import requests
from app.config import EMBEDDING_API_URL, API_KEY, EMBEDDING_MODEL


def embed_batch(texts):
    response = requests.post(
        EMBEDDING_API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": EMBEDDING_MODEL,
            "input": texts
        }
    )

    data = response.json()["data"]
    return [item["embedding"] for item in data]


def embed_query(text):
    return embed_batch([text])[0]