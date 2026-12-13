# Mini-Project — Genome Pairs

Each group (2–3 students) takes one pair. All accessions are NCBI RefSeq chromosome records; lengths were checked with NCBI
esummary on 2026-12-13. Download each genome with
`efetch -db nuccore -id <accession> -format gbwithparts > <name>.gb`.
The proteome can be extracted from the GenBank file (CDS `/translation`) or downloaded from NCBI Datasets.

| Pair | Genome A | Length (bp) | Genome B | Length (bp) | Suggested question |
|---|---|---|---|---|---|
| 1 | *Salmonella* Typhimurium LT2, NC_003197.2 | 4,857,450 | *Salmonella* Typhi CT18, NC_003198.1 | 4,809,037 | Why is Typhi restricted to humans? (pseudogenes, Vi capsule island SPI-7) |
| 2 | *M. tuberculosis* H37Rv, NC_000962.3 | 4,411,532 | *M. leprae* TN, NC_002677.1 | 3,268,203 | What has *M. leprae* lost? (genome decay, pseudogenes) |
| 3 | *M. tuberculosis* H37Rv, NC_000962.3 | 4,411,532 | *M. tuberculosis* CDC1551, NC_002755.2 | 4,403,837 | How different are two strains of one species? (IS6110, PE/PPE genes) |
| 4 | *Pseudomonas aeruginosa* PAO1, NC_002516.2 | 6,264,404 | *P. putida* KT2440, NC_002947.4 | 6,181,873 | Which genes make one an opportunistic pathogen and the other a soil saprophyte? |
| 5 | *Bacillus subtilis* 168, NC_000964.3 | 4,215,606 | *B. licheniformis* DSM 13, NC_006270.3 | 4,222,597 | Shared sporulation genes; differences in secreted enzymes |
| 6 | *Listeria monocytogenes* EGD-e, NC_003210.1 | 2,944,528 | *L. innocua* Clip11262, NC_003212.1 | 3,011,208 | Which virulence genes does the non-pathogen lack? (LIPI-1, internalins) |
| 7 | *Staphylococcus aureus* NCTC 8325, NC_007795.1 | 2,821,361 | *S. aureus* N315 (MRSA), NC_002745.2 | 2,814,816 | Where is methicillin resistance (SCCmec, *mecA*)? |
| 8 | *Yersinia pestis* CO92, NC_003143.1 | 4,653,728 | *Y. pseudotuberculosis* IP 32953, NC_006155.1 | 4,744,671 | How did a gut pathogen become plague? (gene loss, IS expansion; plasmids are separate records) |
| 9 | *Streptococcus pneumoniae* R6, NC_003098.1 | 2,038,615 | *S. pneumoniae* TIGR4, NC_003028.3 | 2,160,842 | What does the avirulent lab strain lack? (capsule locus) |
| 10 | *Helicobacter pylori* 26695, NC_000915.1 | 1,667,867 | *H. pylori* J99, NC_000921.1 | 1,643,831 | Strain-specific genes and plasticity zones |
| Worked example | *M. genitalium* G37, NC_000908.2 | 580,076 | *M. pneumoniae* M129, NC_000912.1 | 816,394 | Done in U03_P2 and tutorial S14; not available for groups |
| Not allowed | *E. coli* K-12 NC_000913.3 / O157:H7 Sakai NC_002695.2 | | | | Used in class |

*Vibrio cholerae* has two chromosomes (NC_002505.1 and NC_002506.1); groups wanting a two-chromosome genome may propose it with a partner genome.
