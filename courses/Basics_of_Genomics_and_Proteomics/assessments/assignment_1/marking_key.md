# Assignment 1 — Marking Key (instructor only)

The source of every contig is listed in `key/contig_key.tsv` (accession, organism, 1-based region on the chromosome, GC %,
number of RefSeq CDS lying completely inside the region). The RefSeq CDS of each region, in contig coordinates, are in
`key/contig_NN_cds.tsv`. Both were made by `build_contigs.py` from NCBI RefSeq records; rerun it to regenerate.

Distribute only the `contigs/` folder to students.

## Marking guide

| Task | Marks | Full marks when |
|---|---|---|
| 1 Description | 10 | GC % within 0.2 of the key; sensible GC class |
| 2 ORFs | 15 | correct command; counts per strand reported; comment that ORFs exceed genes |
| 3 Gene prediction | 25 | Prodigal table complete; compares with ORFs; notes partial genes at contig ends (Prodigal flags `partial=10/01`) |
| 4 Functions | 30 | thresholds applied consistently; names agree with the RefSeq products in `key/contig_NN_cds.tsv` for most well-conserved genes; GO terms with evidence codes |
| 5 Organism | 10 | genus correct or reasoning sound (best hits concentrated in one genus/family) |
| 6 Reflection | 10 | identifies genuinely uncertain genes (short, no hits, partial) and proposes suitable evidence |

## How to check task 3 quickly
Compare the student's stop coordinates with `key/contig_NN_cds.tsv` (same strand, same stop = correct gene). Expect
sensitivity above 0.85 for Prodigal on most contigs; genes cut by the contig ends are not in the key table (only CDS lying
completely inside the region are listed), so students may report one or two more genes than the key.

## Common errors to deduct
- Using translation table 1 instead of 11 (−3).
- Transferring names from weak hits (−1 per gene, max −6).
- No commands given (−5).
