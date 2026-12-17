# Testing and Benchmarking

Run `python -m pytest -q`. Tests cover FASTA/FASTQ parsing, quality length,
DNA alphabet validation, statistics, chunking, benchmark CSV output and
substitution report checks.

The current benchmark measures parsing only. After backend integration, add
a CPU/GPU alignment benchmark using identical inputs and scoring parameters.
Record GPU model, driver, CUDA version, Python version and dataset size.
