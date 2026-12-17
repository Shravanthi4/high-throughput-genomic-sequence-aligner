from pathlib import Path
import pytest
from genomic_aligner.sequence_io import SequenceRecord
from genomic_aligner.validation import validate_sequence, validate_record, sequence_statistics
from genomic_aligner.chunking import iter_record_chunks, iter_sequence_chunks
DATA = Path(__file__).parents[1] / "data"

def test_validation_and_stats():
    assert validate_sequence("ACGTN") == []
    assert validate_sequence("ACXT")
    records = [SequenceRecord("a", "ACG"), SequenceRecord("b", "TT")]
    assert validate_record(records[0]) == []
    assert sequence_statistics(records)["total_bases"] == 5

def test_record_chunks():
    assert [len(c) for c in iter_record_chunks(DATA / "sample.fasta", 2)] == [2, 1]

def test_sequence_chunks():
    assert list(iter_sequence_chunks("ACGTACG", 3)) == ["ACG", "TAC", "G"]

def test_invalid_chunk_size():
    with pytest.raises(ValueError): list(iter_sequence_chunks("ACG", 0))
