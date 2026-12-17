"""DNA validation and dataset summaries."""
from collections import Counter
DNA = frozenset("ACGTN")

def normalize_sequence(sequence):
    return "".join(sequence.split()).upper()

def validate_sequence(sequence, allow_n=True):
    if not sequence:
        return ["sequence is empty"]
    allowed = DNA if allow_n else frozenset("ACGT")
    invalid = sorted(set(sequence.upper()) - allowed)
    return ["invalid nucleotide symbols: " + ", ".join(invalid)] if invalid else []

def validate_record(record, allow_n=True):
    issues = validate_sequence(record.sequence, allow_n)
    if not record.record_id.strip():
        issues.append("record identifier is empty")
    if record.quality is not None and len(record.sequence) != len(record.quality):
        issues.append("quality length does not match sequence length")
    return issues

def sequence_statistics(records):
    lengths, counts = [], Counter()
    for record in records:
        lengths.append(len(record.sequence))
        counts.update(record.sequence.upper())
    total = sum(lengths)
    return {"record_count": len(lengths), "total_bases": total,
            "min_length": min(lengths) if lengths else 0,
            "max_length": max(lengths) if lengths else 0,
            "mean_length": total / len(lengths) if lengths else 0.0,
            "nucleotide_counts": dict(sorted(counts.items()))}
