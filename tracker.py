import json
import os


def load_processed_files(path):
    if not os.path.exists(path):
        return set()

    with open(path, "r") as f:
        return set(json.load(f))


def save_processed_files(path, files_set):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        json.dump(list(files_set), f)