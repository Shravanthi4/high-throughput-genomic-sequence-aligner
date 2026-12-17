from pathlib import Path
import pytest
from genomic_aligner.sequence_io import read_sequences
DATA = Path(__file__).parents[1] / "data"

def test_fasta():
    records = list(read_sequences(DATA / "sample.fasta"))
    assert len(records) == 3 and records[0].sequence == "ACGTACGT"

def test_fastq():
    records = list(read_sequences(DATA / "sample.fastq"))
    assert len(records) == 2
    assert len(records[0].sequence) == len(records[0].quality)

def test_bad_fastq_quality(tmp_path):
    p = tmp_path / "bad.fastq"; p.write_text("@r1\\nACGT\\n+\\n!!!\\n")
    with pytest.raises(ValueError): list(read_sequences(p))
