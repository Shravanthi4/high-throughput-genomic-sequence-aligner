# High-Throughput Genomic Sequence Aligner

A genomic sequence alignment project using Python and CUDA, designed for high-throughput processing of genomic sequences.

## Project Overview

This project aims to process genomic sequences efficiently using sequence alignment algorithms, CPU/GPU acceleration, and optimized data processing.

## Member 2 – Data Pipeline & Testing

This module is the Member 2 contribution to the project.

### Included Features
- Streaming FASTA and FASTQ readers
- DNA sequence validation and dataset statistics
- Record and sequence chunking
- Dataset processing pipeline
- Reader benchmarking and CSV export
- Limited substitution-only VCF-style report generation
- Automated unit tests
- Sample datasets and integration documentation

## Installation

Python 3.10+ is required.

Install development dependencies:

`python -m pip install -r requirements-dev.txt`

## Testing

Run the tests:

`python -m pytest -q`

## Examples

`python -m genomic_aligner.cli inspect data/sample.fasta`

`python -m genomic_aligner.cli chunks data/sample.fasta --chunk-size 2`

`python -m genomic_aligner.cli benchmark data/sample.fasta --repeats 3`

## Backend Integration

The `read_sequences(path)` function yields `SequenceRecord` objects containing `record_id`, `sequence`, `description`, and optional `quality`.

The backend can consume each record's sequence. Batch and result formats should be agreed upon before integration.

## Limitations

- VCF-style output currently reports substitutions from already-aligned, equal-length sequences. It is not a complete variant caller and does not handle indels.
- Benchmarking measures parsing performance only, not CPU/GPU alignment speed.
- CUDA acceleration and alignment implementation are handled by the respective backend work.

Use only synthetic, public, or otherwise authorized datasets. Never commit credentials or confidential data.