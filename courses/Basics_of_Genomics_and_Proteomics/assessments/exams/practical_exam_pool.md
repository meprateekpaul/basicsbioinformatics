# Practical Examination — Task Pool

**Session 15 · 90 minutes + 10-minute viva · 10 % of the course mark**  
Each student draws one task from Section A and one from Section B. Open notes; web access limited to the servers named.
Marking: commands/parameters 40 %, correct result 30 %, interpretation 30 %. Reference answers come from `data/expected/`
and the tutorial solutions.

## Section A — Gene finding or BLAST
| No. | Task | Reference answer |
|---|---|---|
| A1 | Run `getorf -find 1 -table 0` on lambda at 300 nt; count ORFs per strand; compare with 73 annotated CDS. | 67 ORFs (37 forward, 30 reverse); 48 end at annotated stops (S03) |
| A2 | Run Prodigal (`-p meta`) on lambda; report predictions and compare with RefSeq. | 62 predictions, 62 TP of 71 stops: sens 0.873, PPV 1.000 |
| A3 | Run GLIMMER3 on lambda; report sensitivity and specificity. | 64 predictions, 59 TP: 0.831 and 0.922 (S15 tutorial) |
| A4 | Run Prodigal on the LEE contig (`data/contigs/o157_lee_contig_20kb.fasta`) and evaluate against `o157_lee_contig_refseq_cds.tsv`. | 22 predictions, 18 TP: sens 1.000, PPV 0.818 |
| A5 | `makeblastdb` + `blastp` of the 12 region proteins against the Swiss-Prot subset; best hit per query. | 9 queries with hits; 6 confident transfers (S06) |
| A6 | BLASTP DnaK (P0A6Y8) on the NCBI web server against Swiss-Prot restricted to *Bacillus*; report identity and coverage of the *B. subtilis* hit. | about 56 % identity over ~99 % of the query |

## Section B — Database task
| No. | Task | Reference answer |
|---|---|---|
| B1 | From NCBI, give length, GC % and protein-coding gene count of NC_000913.3. | 4,641,652 bp; 50.8 %; 4,290 |
| B2 | In QuickGO, list experimental biological-process terms for P0A6Y8 (DnaK). | protein folding, response to heat and others (6 distinct BP terms with experimental codes in the course GAF) |
| B3 | In KEGG, count *E. coli* K-12 genes in eco00010 and name one absent from ecs00010 orthology by RBH. | 46 genes; *bglB* lacks an RBH partner |
| B4 | In GEO2R, analyse GSE56133 (Hpx⁻ vs WT) and give the top 3 genes by adjusted p. | ahpC, grxA, trxC (limma run in `data/expected/`) |
| B5 | In Expasy Compute pI/Mw, place OmpA, CRP and GroEL on a pH 4–7 gel. | OmpA 5.99/37.2 kDa and GroEL 4.85/57.3 kDa on gel; CRP 8.38 off gel |
| B6 | Search `pmf_unknown_1.tsv` (synthetic) with Mascot PMF (*E. coli*, ±0.1 Da) and name the protein. | OmpA |

## Viva topics
One question on each of: the student's practical record; a tool parameter they used; one interpretation question from the tutorials.
