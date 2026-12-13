# End-Semester Examination

**Course:** CBBI-504 Basics of Genomics & Proteomics · **Syllabus:** all units  
**Time:** 3 hours · **Maximum marks:** 60 · Closed book; calculators allowed

---

## Part I: Question Paper

### Section A — Multiple choice (12 × 1 = 12 marks)
1. [LO1] Which organism in the course table has the largest genome? A) human B) wheat C) axolotl D) maize
2. [LO1] Genomic islands are often inserted next to A) rRNA genes B) tRNA genes C) the origin D) the terminus
3. [LO2] A proteoform is A) a gene B) a specific molecular form of a protein C) a gel spot stain D) a peptide mass
4. [LO3] In 2D-PAGE, the second dimension separates by A) pI B) mass C) charge D) hydrophobicity
5. [LO3] An Orbitrap measures m/z from A) flight time B) oscillation frequency C) a magnetic sector D) a quadrupole filter
6. [LO3] Leucine and isoleucine cannot be told apart by MS because they A) do not ionise B) have identical mass C) are not tryptic D) are always modified
7. [LO4] A 6-kb repeat breaks a short-read assembly because A) reads cannot span it B) it has no GC C) it is methylated D) it is a gene
8. [LO5] IDA is an evidence code for A) direct assay B) electronic annotation C) sequence similarity D) author statement
9. [LO6] An inversion appears in a dot plot as A) a gap B) a negative-slope segment C) a dot at the origin D) a horizontal line
10. [LO7] The ΔΔCt of a gene is −3. Its fold change is A) 3 B) 6 C) 8 D) 0.125
11. [LO7] GEO2R uses A) limma B) DESeq2 C) BLAST D) MAS5
12. [LO7] RNA-seq read counts are modelled by DESeq2 as A) normal B) negative binomial C) Poisson only D) uniform

### Section B — Short answers (8 × 4 = 32 marks)
13. [LO1] Describe lambda's genome: size, structure in the virion, cos ends, gene organisation.
14. [LO2] Give four reasons why the proteome cannot be read directly off the genome.
15. [LO3] Compute the [M+H]⁺ of VGINGFGR (V 99.06841, G 57.02146, I 113.08406, N 114.04293, F 147.06841, R 156.10111; water 18.01056; proton 1.00728) and its [M+2H]²⁺ m/z.
16. [LO3] Explain the target–decoy approach to FDR. 98 decoy and 9,800 target PSMs pass a threshold: what is the FDR?
17. [LO5] For a predicted protein with no BLAST hit, list three other routes to a function and their confidence.
18. [LO6] K-12 has 4,300 proteins, Sakai 5,067; RBH 3,675. Compute shared, K-12-only and Sakai-only counts, and name three classes of Sakai-only genes.
19. [LO7] For GDS5163 (Hpx⁻ vs WT) explain why *katG* has log2FC −7.5 and why *grxA* and *trxC* increase.
20. [LO7] Apply Benjamini–Hochberg (FDR 0.05) to p = 0.001, 0.008, 0.039, 0.041, 0.20. Which genes are called?

### Section C — Long answer (2 × 8 = 16 marks; answer two)
21. [LO3] From gel spot to protein: describe 2D-PAGE, PMF and MS/MS identification, with the limits of each.
22. [LO4, LO5] Annotate a 20-kb bacterial contig: structural and functional steps, tools, thresholds and evaluation.
23. [LO7] Compare traditional and global expression profiling methods and choose a method for: (a) validating five genes, (b) a non-model organism, (c) tissue localisation, (d) protein-level change.

---

## Part II: Answer Key

**A.** 1 C, 2 B, 3 B, 4 B, 5 B, 6 B, 7 A, 8 A, 9 B, 10 C, 11 A, 12 B.

**13.** 48,502 bp linear dsDNA; 12-nt complementary cos ends allow circularisation; genes in functional blocks (head/tail left, recombination centre, regulation and lysis right); 73 CDS, coding fraction 0.88.  
**14.** Alternative splicing; PTMs; proteolytic processing; regulated translation and degradation (also localisation).  
**15.** 819.45; 410.23.  
**16.** Search real + reversed/shuffled database; decoy hits estimate false target hits; FDR ≈ 98/9,800 = 1 %.  
**17.** Domain/profile search (InterPro, Pfam): medium; structure prediction and fold search: low–medium; genomic context/fusions/co-expression: suggestive.  
**18.** Shared 3,675; K-12-only 625; Sakai-only 1,392. Prophage genes (including *stx*), LEE T3SS genes and effectors, transposases/IS elements.  
**19.** *katG* (and *ahpCF*) were deleted to make Hpx⁻; internal H₂O₂ accumulates and oxidised OxyR induces its regulon (*grxA*, *trxC*, *hemH*, *dps*).  
**20.** Genes 1 and 2.  
**21–23.** Mark as in the question bank long answers (U02 C1/C3, U03 C1, U04 C2).
