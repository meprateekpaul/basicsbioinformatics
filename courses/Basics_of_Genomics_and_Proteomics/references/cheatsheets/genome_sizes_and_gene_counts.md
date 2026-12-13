# Cheat Sheet — Genome Sizes and Gene Counts

Source: `data/genome_stats/genome_sizes.tsv` (NCBI Datasets / RefSeq annotation reports, fetched 2026-12) and course feature
tables. Gene density = protein-coding genes per Mb.

| Organism | Accession | Size | GC % | Protein-coding genes | Genes / Mb |
|---|---|---|---|---|---|
| phage lambda | NC_001416.1 | 48,502 bp | 49.9 | 73 | 1,505 |
| *Mycoplasmoides genitalium* G37 | GCF_040556925.1 | 580,076 bp | 31.5 | 503 | 867 |
| *E. coli* K-12 MG1655 | GCF_000005845.2 | 4,641,652 bp | 51 | 4,290 | 924 |
| *Bacillus subtilis* 168 | GCF_000009045.1 | 4,215,606 bp | 43.5 | 4,237 | 1,005 |
| *Saccharomyces cerevisiae* | GCF_000146045.2 | 12.07 Mb | 38.5 | 6,021 | 499 |
| *Plasmodium falciparum* 3D7 | GCF_000002765.6 | 23.29 Mb | 19.5 | 5,285 | 227 |
| *Caenorhabditis elegans* | GCF_000002985.6 | 100.3 Mb | 35.5 | 19,983 | 199 |
| *Drosophila melanogaster* | GCF_000001215.4 | 143.7 Mb | 42 | 13,962 | 97 |
| *Arabidopsis thaliana* | GCF_000001735.4 | 119.1 Mb | 36 | 27,562 | 231 |
| rice (*Oryza sativa* Japonica) | GCF_034140825.1 | 385.7 Mb | 43.5 | 29,427 | 76 |
| maize | GCF_902167145.1 | 2.18 Gb | 47 | 34,313 | 16 |
| bread wheat | GCF_018294505.1 | 14.57 Gb | 46 | 103,793 | 7.1 |
| zebrafish | GCF_052040795.2 | 1.46 Gb | 37 | 28,509 | 20 |
| *Xenopus laevis* | GCF_017654675.1 | 2.74 Gb | 39.5 | 34,476 | 13 |
| axolotl | GCF_040938575.1 | 29.12 Gb | 46.5 | 24,121 | 0.83 |
| mouse | GCF_000001635.27 | 2.73 Gb | 42 | 22,198 | 8.1 |
| human | GCF_000001405.40 | 3.10 Gb | 41 | 20,054 | 6.5 |

## Bacterial genomes in the course feature tables
| Genome | Size (bp) | CDS | Pseudo CDS | Coding fraction |
|---|---|---|---|---|
| *E. coli* K-12 (NC_000913.3) | 4,641,652 | 4,318 | 18 | 0.858 |
| *E. coli* O157:H7 Sakai (NC_002695.2) | 5,498,578 | 5,067 | – | 0.848 |
| *M. genitalium* (NC_000908.2) | 580,076 | 504 | – | 0.926 |
| *M. pneumoniae* (NC_000912.1) | 816,394 | 672 | – | 0.825 |
| *Rickettsia prowazekii* (NC_000963.1) | 1,111,523 | 823 | 33 | 0.732 |
| *Mycobacterium leprae* (NC_002677.1) | 3,268,203 | 2,245 | 679 | 0.532 |
| *Buchnera aphidicola* APS (NC_002528.1) | 640,681 | 568 | 11 | 0.864 |

## Rules of thumb
- Bacteria: about 1 gene per kb, coding fraction 0.85–0.9.
- 1 pg DNA ≈ 978 Mb.
- Human: ~1.5 % coding exon, ~25 % intron, ~45 % transposable-element-derived.
