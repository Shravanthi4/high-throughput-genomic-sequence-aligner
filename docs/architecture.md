# Data Pipeline Architecture

`sequence_io` streams records as `SequenceRecord` objects. `validation` checks
nucleotide symbols and summarizes datasets. `chunking` bounds the number of
records or bases handled at once. `pipeline` combines these helpers.
`benchmark` measures parser runtime. `vcf` writes a limited substitution report.

Integration contract: pass `record.sequence` and preserve `record.record_id`.
Agree with the backend teammate on batch size, result schema and coordinate
conventions before integration.
