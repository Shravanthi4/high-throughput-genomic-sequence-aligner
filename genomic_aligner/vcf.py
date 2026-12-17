"""Limited VCF-style substitution report for already-aligned equal-length strings."""
from pathlib import Path

def write_substitution_report(reference, query, destination, sample_name="SAMPLE"):
    reference, query = reference.upper(), query.upper()
    if len(reference) != len(query):
        raise ValueError("reference and query must have equal lengths and already be aligned")
    if not sample_name or any(c.isspace() for c in sample_name):
        raise ValueError("sample_name must be a non-empty token")
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with destination.open("w", encoding="utf-8") as out:
        out.write("##fileformat=VCFv4.2\\n")
        out.write("#CHROM\\tPOS\\tID\\tREF\\tALT\\tQUAL\\tFILTER\\tINFO\\tFORMAT\\t" + sample_name + "\\n")
        for pos, (ref, alt) in enumerate(zip(reference, query), 1):
            if ref != alt and ref in "ACGT" and alt in "ACGT":
                out.write(f"synthetic_reference\\t{pos}\\t.\\t{ref}\\t{alt}\\t.\\tPASS\\t.\\tGT\\t1/1\\n")
                count += 1
    return count
