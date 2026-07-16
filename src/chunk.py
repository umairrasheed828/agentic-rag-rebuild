def chunk_text(text: str, chunk_size: int, overlap: int = 0) -> list[str]:
    if 0 >= chunk_size:
        raise ValueError("chunk_size must be greater than zero")

    if not (0 <= overlap < chunk_size):
        raise ValueError("overlap should be greater than zero and less than chunk_size")

    words = text.split()

    if len(words) == 0:
        return []

    step = chunk_size - overlap

    return [" ".join(words[i : i + chunk_size]) for i in range(0, len(words), step)]
