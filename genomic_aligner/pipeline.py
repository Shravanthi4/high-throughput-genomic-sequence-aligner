"""Dataset inspection and pipeline-level helpers."""
from .sequence_io import read_sequences
from .chunking import iter_record_chunks
from .validation import validate_record, sequence_statistics

def inspect_dataset(source, file_format=None):
    records = list(read_sequences(source, file_format))
    issues = [{"record_id": r.record_id, "issues": validate_record(r)}
              for r in records if validate_record(r)]
    return {"source": str(source), "statistics": sequence_statistics(records),
            "validation_issues": issues}

def count_chunked_records(source, chunk_size=100, file_format=None):
    chunks = records = 0
    for chunk in iter_record_chunks(source, chunk_size, file_format):
        chunks += 1
        records += len(chunk)
    return {"chunk_size": chunk_size, "chunk_count": chunks, "record_count": records}
