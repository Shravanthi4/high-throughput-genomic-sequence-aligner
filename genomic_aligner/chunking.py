"""Bounded-memory chunking utilities."""
from .sequence_io import read_sequences

def iter_record_chunks(source, chunk_size=100, file_format=None):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    chunk = []
    for record in read_sequences(source, file_format):
        chunk.append(record)
        if len(chunk) == chunk_size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk

def iter_sequence_chunks(sequence, chunk_size=1000):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    for start in range(0, len(sequence), chunk_size):
        yield sequence[start:start + chunk_size]
