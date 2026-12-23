# High-Throughput Genomic Sequence Aligner

Genomic sequence alignment project using Python and CUDA.

## Latest backend updates

- Added a pure-Python Smith-Waterman baseline with configurable match,
  mismatch, and gap scores, alignment traceback, and source coordinates.
- Added a dependency-free local HTTP API with `GET /health` and `POST /align`.
- Added accuracy, edge-case, and API tests; all 10 backend tests pass.
- Organized the alignment utility and tests under the backend structure.

Start the API from the repository root with:

```powershell
python -m backend.main
```

Run the backend tests with:

```powershell
python -m unittest discover -s backend\tests
```

FASTA/FASTQ ingestion, chunked or memory-mapped dataset reading, and CUDA
kernels are not implemented yet. See [backend/README.md](backend/README.md)
for alignment details and API usage.
