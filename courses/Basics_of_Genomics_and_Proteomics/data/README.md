# data/ — Provenance

Everything here is either downloaded from a public database, derived from such a download by `build_data.py`, the real
output of a tool run by `build_data.py`, or (only in `proteomics/`) **synthetic** and labelled so. Nothing is invented tool
output. Total size about 10 MB; no file is larger than 3 MB.

## How to rebuild
```
python data/build_data.py                      # all stages
python data/build_data.py --stage fetch        # downloads into the work dir (default ../_work/bgp/work)
python data/build_data.py --stage derive       # tables and FASTA files in data/
python data/build_data.py --stage tools        # EMBOSS, GLIMMER, Prodigal, BLAST+, limma -> data/expected/
python data/build_data.py --stage synth        # synthetic PMF peak lists
python data/build_data.py --stage msa          # DnaK orthologs + Clustal Omega
python data/build_data.py --stage sanitize     # strip local paths from tool reports
bash data/download_full_genomes.sh             # complete genomes (not stored here)
```
Tools are found on `PATH`; a missing tool is skipped (switch off stages with `CBBI504_SKIP=emboss,glimmer,prodigal,blast`).
EMBOSS, GLIMMER and BLAST+ fail on paths containing spaces: run from a space-free folder, or set `CBBI504_BLAST_DIR` to a
space-free folder for the BLAST databases. NCBI requests use the generic contact `course.builder@example.org`.

Environment used (December 2026): Python 3.11 with Biopython 1.88 (conda env `basicsbioinformatics`); tools installed
from bioconda into separate prefixes: EMBOSS 6.6.0.0, GLIMMER 3.02 (osx-64 build under Rosetta), Prodigal 2.6.3,
BLAST+ 2.17.0, Clustal Omega 1.2.4, R 4.5.3 with Bioconductor limma 3.68.5. The exact command, version and date of every
tool run are in `expected/tool_runs.tsv`.

## Files

| Path | Content | Source / accession | Fetched | Made by |
|---|---|---|---|---|
| `genomes/lambda_NC_001416.fasta`, `.gb` | phage lambda genome, 48,502 bp | NCBI Nucleotide NC_001416.1 | 2026-12-10 | fetch |
| `genomes/po157_plasmid_NC_002128.fasta` | pO157 plasmid, 92,721 bp | NC_002128.1 | 2026-12-10 | fetch |
| `annotation/*_features.tsv` | CDS/RNA features (locus_tag, gene, type, start, end, strand, length, pseudo, protein_id, product) | GenBank records NC_001416.1, NC_000913.3, NC_002695.2, NC_000908.2, NC_000912.1, NC_000963.1, NC_002677.1, NC_002528.1 | 2026-12-10 | derive |
| `genome_stats/genome_sizes.tsv` | size, GC, gene counts for 17 genomes | NCBI Datasets v2 genome reports (GCF accessions in the file) | 2026-12-10/11 | fetch + derive |
| `genome_stats/record_lengths.tsv` | length, GC, topology of the 9 RefSeq records | as above | 2026-12-10 | derive |
| `genome_stats/ecoli_k12_gc_skew_10kb.tsv`, `ecoli_o157_gc_skew_10kb.tsv` | GC % and GC skew in 10-kb windows, cumulative skew | computed from NC_000913.3, NC_002695.2 | – | derive |
| `human_genes/hbb_human_NG_059281.gb`, `tp53_human_NG_017013.gb` | RefSeqGene records | NG_059281.1, NG_017013.2 | 2026-12-10 | fetch |
| `contigs/ecoli_k12_region_1_15000.fasta` | first 15 kb of K-12 | NC_000913.3:1-15000 | – | derive |
| `contigs/o157_lee_contig_20kb.fasta` + `_refseq_cds.tsv`, `_coordinates.txt` | 20-kb LEE contig and its RefSeq CDS | NC_002695.2:4,586,583-4,606,582 | – | derive |
| `proteins/swissprot_subset_salmonella_bsubtilis.fasta` | 6,024 reviewed proteins | UniProt REST, reviewed, taxonomy 99287 and 224308 | 2026-12-10 | fetch |
| `proteins/ecoli_k12_200_proteins.fasta` | 200 random K-12 proteins (random.Random(504)) | NC_000913.3 CDS translations | – | derive |
| `proteins/ecoli_k12_landmark_proteins.fasta` | 12 landmark proteins | NC_000913.3 | – | derive |
| `proteins/ecoli_k12_region_predicted_proteins.fasta` | translations of GLIMMER predictions in K-12 1–15,000 (table 11) | GLIMMER output | 2026-12-11 | tools |
| `function/ecoli_k12_go_annotations.tsv` | GO annotations mapped to b-numbers (41,122 of 42,822 rows mapped) | GO Consortium `ecocyc.gaf.gz` (generated 2026-05-21, release 2026-07-26), see `GO_SOURCE.txt` | 2026-12-11 | fetch + derive |
| `function/go_term_names.tsv` | GO term names and namespaces | `go-basic.obo`, same release | 2026-12-11 | derive |
| `function/ecoli_k12_kegg_pathways.tsv` | K-12 gene–pathway links | KEGG REST `/link/pathway/eco`, `/list/pathway/eco`. KEGG data are free for academic use; check KEGG terms before redistributing outside teaching | 2026-12-11 | fetch |
| `expression/GDS5163_k12_genes.tsv`, `_samples.tsv` | GEO DataSet values (log2 RMA), probes mapped to K-12 genes, 4,208 rows | GEO GDS5163 / GSE56133 / GPL3154 | 2026-12-11 | fetch + derive |
| `expression/GDS2427_k12_genes.tsv`, `_samples.tsv` | GEO DataSet values (MAS5, unlogged), 4,208 rows | GEO GDS2427 / GSE4724 | 2026-12-11 | fetch + derive |
| `msa/dnak_orthologs.fasta` | 8 DnaK/Hsp70 sequences | UniProt P0A6Y8, Q56073, P17820, P9WMJ9, P47547, P75344, P38646, P0CS90 | 2026-12-12 | msa |
| `proteomics/pmf_*.tsv` | **SYNTHETIC** peak lists: in-silico tryptic [M+H]⁺ of GapA (demo), OmpA (unknown 1), DnaK (unknown 2); ±0.03 Da jitter, 3 trypsin autolysis peaks, 3 noise peaks; each file starts with a `# SYNTHETIC` comment | made from `proteins/` sequences | – | synth |
| `expected/emboss_*_lambda.txt`, `getorf_*` | EMBOSS 6.6.0.0 output on lambda | tool run | 2026-12-11 | tools |
| `expected/glimmer3_*.predict` | GLIMMER 3.02 predictions (lambda, K-12; LEE contig = whole-genome Sakai run, shifted to contig coordinates) | tool run | 2026-12-11 | tools |
| `expected/prodigal_*` | Prodigal 2.6.3 (lambda and LEE contig `-p meta`; K-12 single mode, GFF reduced to a table) | tool run | 2026-12-11 | tools |
| `expected/blastp_*`, `blastn_*` | BLAST+ 2.17.0 tables (best hit per query; blastn alignments ≥ 1 kb) | tool run | 2026-12-11 | tools |
| `expected/limma_*.tsv` | limma 3.68.5 (lmFit, eBayes, BH), the method GEO2R uses; run locally on the GDS values, not downloaded from GEO2R | tool run | 2026-12-11 | tools |
| `expected/clustalo_dnak_orthologs.aln` | Clustal Omega 1.2.4 alignment | tool run | 2026-12-12 | msa |
| `expected/tool_runs.tsv` | tool, version, command, output, date for every run above | – | – | tools/msa |

Proteomes of K-12, Sakai and the two *Mycoplasma* species used for BLAST are made in the work directory and not stored here;
`download_full_genomes.sh` fetches the source records.
