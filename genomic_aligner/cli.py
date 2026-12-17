"""Command line for inspecting, chunking and benchmarking sequence files."""
import argparse, json
from .pipeline import inspect_dataset, count_chunked_records
from .benchmark import benchmark_reader, write_benchmark_csv

def main():
    parser = argparse.ArgumentParser(description="Genomic sequence data pipeline")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("inspect"); p.add_argument("source")
    p = sub.add_parser("chunks"); p.add_argument("source"); p.add_argument("--chunk-size", type=int, default=100)
    p = sub.add_parser("benchmark"); p.add_argument("source"); p.add_argument("--repeats", type=int, default=3); p.add_argument("--output", default="results/reader_benchmark.csv")
    args = parser.parse_args()
    if args.command == "inspect":
        result = inspect_dataset(args.source)
    elif args.command == "chunks":
        result = count_chunked_records(args.source, args.chunk_size)
    else:
        result = benchmark_reader(args.source, args.repeats)
        write_benchmark_csv(result, args.output)
        result["csv_output"] = args.output
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
