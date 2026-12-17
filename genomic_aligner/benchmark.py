"""Parser timing utilities; these do not benchmark alignment performance."""
import csv, statistics, time
from pathlib import Path
from .sequence_io import read_sequences

def benchmark_reader(source, repeats=3, file_format=None):
    if repeats <= 0:
        raise ValueError("repeats must be greater than zero")
    times, record_count, base_count = [], 0, 0
    for _ in range(repeats):
        count = bases = 0
        start = time.perf_counter()
        for record in read_sequences(source, file_format):
            count += 1
            bases += len(record.sequence)
        times.append(time.perf_counter() - start)
        record_count, base_count = count, bases
    return {"file": str(source), "repeats": repeats, "record_count": record_count,
            "base_count": base_count, "mean_seconds": statistics.mean(times),
            "min_seconds": min(times), "max_seconds": max(times)}

def write_benchmark_csv(result, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(result))
        writer.writeheader()
        writer.writerow(result)
