def split_text(text, chunk_size=1000, overlap=100):
    """
    Splits `text` into chunks of `chunk_size` characters with `overlap` between chunks.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks
