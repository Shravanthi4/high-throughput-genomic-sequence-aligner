"""Streaming FASTA and FASTQ parsers."""
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class SequenceRecord:
    record_id: str
    sequence: str
    description: str = ""
    quality: str | None = None

def read_fasta(source):
    """Yield FASTA records without loading the whole file into memory."""
    with open(source, "r", encoding="utf-8") as handle:
        header, parts = None, []
        for line_no, raw in enumerate(handle, 1):
            line = raw.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    yield SequenceRecord(header.split()[0], "".join(parts).upper(), header)
                header = line[1:].strip()
                if not header:
                    raise ValueError(f"Empty FASTA header at line {line_no}")
                parts = []
            else:
                if header is None:
                    raise ValueError(f"Sequence before FASTA header at line {line_no}")
                parts.append(line)
        if header is not None:
            yield SequenceRecord(header.split()[0], "".join(parts).upper(), header)

def read_fastq(source):
    """Yield records from standard four-line FASTQ files."""
    with open(source, "r", encoding="utf-8") as handle:
        number = 0
        while True:
            header = handle.readline()
            if not header:
                break
            number += 1
            seq, plus, qual = handle.readline(), handle.readline(), handle.readline()
            if not (seq and plus and qual):
                raise ValueError(f"Incomplete FASTQ record {number}")
            header, seq, plus, qual = [x.rstrip("\\r\\n") for x in (header, seq, plus, qual)]
            if not header.startswith("@"):
                raise ValueError(f"FASTQ record {number}: header must start with @")
            if not plus.startswith("+"):
                raise ValueError(f"FASTQ record {number}: separator must start with +")
            seq, qual = seq.strip().upper(), qual.strip()
            if len(seq) != len(qual):
                raise ValueError(f"FASTQ record {number}: sequence and quality lengths differ")
            desc = header[1:].strip()
            if not desc:
                raise ValueError(f"FASTQ record {number}: empty header")
            yield SequenceRecord(desc.split()[0], seq, desc, qual)

def read_sequences(source, file_format=None):
    """Infer FASTA/FASTQ from extension or accept an explicit format."""
    fmt = (file_format or Path(source).suffix.lstrip(".")).lower()
    if fmt in {"fa", "fasta", "fna"}:
        yield from read_fasta(source)
    elif fmt in {"fq", "fastq"}:
        yield from read_fastq(source)
    else:
        raise ValueError(f"Unsupported sequence format: {fmt}")
