import faiss
import numpy as np
import pickle
import os


def create_or_load_index(index_path, metadata_path):
    if os.path.exists(index_path) and os.path.exists(metadata_path):
        index = faiss.read_index(index_path)

        with open(metadata_path, "rb") as f:
            metadata = pickle.load(f)
    else:
        index = None
        metadata = []

    return index, metadata


def add_to_index(index, embeddings):
    vectors = np.array(embeddings).astype("float32")

    if index is None:
        dim = vectors.shape[1]
        index = faiss.IndexFlatL2(dim)

    index.add(vectors)
    return index


def save_index(index, metadata, index_path, metadata_path):
    os.makedirs(os.path.dirname(index_path), exist_ok=True)

    faiss.write_index(index, index_path)

    with open(metadata_path, "wb") as f:
        pickle.dump(metadata, f)