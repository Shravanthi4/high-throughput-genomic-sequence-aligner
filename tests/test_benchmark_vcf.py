from pathlib import Path
import pytest
from genomic_aligner.benchmark import benchmark_reader, write_benchmark_csv
from genomic_aligner.vcf import write_substitution_report
DATA = Path(__file__).parents[1] / "data"

def test_benchmark_csv(tmp_path):
    result = benchmark_reader(DATA / "sample.fasta", 2)
    assert result["record_count"] == 3
    out = tmp_path / "bench.csv"; write_benchmark_csv(result, out)
    assert "mean_seconds" in out.read_text()

def test_vcf_substitution(tmp_path):
    out = tmp_path / "x.vcf"
    assert write_substitution_report("ACGT", "ATGT", out) == 1
    assert "\\t2\\t.\\tC\\tT\\t" in out.read_text()

def test_vcf_length_check(tmp_path):
    with pytest.raises(ValueError): write_substitution_report("ACG", "AC", tmp_path / "x.vcf")
