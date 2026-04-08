def chunk_text(text, chunk_size=500, overlap=100):
    start = 0
    length = len(text)

    while start < length:
        end = start + chunk_size
        yield text[start:end]
        start += chunk_size - overlap