import numpy as np
from app.embeddings.embedder import embed_query
from app.config import TOP_K


def retrieve(query, index, metadata):
    query_vec = np.array([embed_query(query)]).astype("float32")

    distances, indices = index.search(query_vec, TOP_K)

    results = []
    for idx in indices[0]:
        results.append(metadata[idx])

    return results