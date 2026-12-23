# Python Smith-Waterman baseline

## Week 1 progress

Week 1 focused on understanding the genomic sequence alignment system and
establishing its initial Python backend. This included studying FASTA and FASTQ
formats, how genomic data is processed, and how the backend can connect to a
data-ingestion module. Chunked processing and memory-mapped file reading were
also explored as approaches for handling large datasets.

The pure-Python Smith-Waterman implementation below provides a functional
baseline for sequence alignment. The file-ingestion and large-dataset
processing approaches are not implemented by this baseline.

## Alignment baseline

`backend.algorithms.smith_waterman.smith_waterman` computes a local DNA
alignment with a linear gap penalty. The default scores are +2 for a match,
-1 for a mismatch, and -2 for a gap; pass a `ScoringScheme` to change them.
Comparisons are case-insensitive, and aligned output preserves input casing.

The returned `AlignmentResult` contains the score, gapped aligned sequences,
and zero-based, half-open start/end coordinates into each original sequence.
When no positive-scoring alignment exists, the score and all coordinates are
zero and both aligned sequences are empty.

This pure-Python implementation is an accuracy baseline; its dynamic
programming matrix requires O(m*n) time and memory for sequence lengths m and
n. It is not intended to ingest terabyte-scale datasets directly.

Run the backend tests from the repository root with:

```powershell
python -m unittest discover -s backend\tests
```

## Local alignment API

Start the dependency-free API from the repository root with:

```powershell
python -m backend.main
```

It listens on `http://127.0.0.1:8000` by default, or accepts `--port` (or the
`PORT` environment variable). `GET /health` checks availability. `POST /align`
accepts JSON with `sequence_a`, `sequence_b`, and an optional `scoring` object
containing `match_score`, `mismatch_penalty`, and/or `gap_penalty`. Request
bodies are limited to 1 MiB.