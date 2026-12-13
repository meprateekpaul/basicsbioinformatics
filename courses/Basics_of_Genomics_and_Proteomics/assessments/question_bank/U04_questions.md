# Question Bank — Unit 4: Global Expression Profiling

**Course:** CBBI-504 · **Lectures:** L25–L30 · **Learning outcome:** LO7  
20 multiple-choice, 8 short-answer and 3 long-answer questions, with answers. Data: GEO GDS5163 (GSE56133) and GDS2427 (GSE4724), limma results in `data/expected/`.

---

## A. Multiple-choice questions (1 mark each)

1. [LO7] A Northern blot detects A) RNA B) DNA C) protein D) lipids — **A**
2. [LO7] In qPCR, a lower Ct means A) less template B) more template C) no template D) primer dimers only — **B**
3. [LO7] Fold change by ΔΔCt is A) 2^(ΔΔCt) B) ΔΔCt² C) 2^(−ΔΔCt) D) log(ΔΔCt) — **C**
4. [LO7] SAGE measures expression by A) hybridisation B) mass spectrometry C) fluorescence microscopy D) counting short sequence tags — **D**
5. [LO7] The anchoring enzyme in SAGE recognises A) CATG B) GAATTC C) GGATCC D) AAGCTT — **A**
6. [LO7] A two-colour array reports A) absolute counts B) a ratio of two samples on one spot C) protein amounts D) DNA copy number only — **B**
7. [LO7] An Affymetrix probe set consists of A) one long cDNA B) antibodies C) several 25-mer probes for one transcript D) beads — **C**
8. [LO7] GDS5163 values are A) unlogged MAS5 B) counts C) ratios D) log2 RMA — **D**
9. [LO7] log2FC = −1 means expression is A) halved B) doubled C) unchanged D) zero — **A**
10. [LO7] Benjamini–Hochberg controls A) the family-wise error rate B) the false discovery rate C) the fold change D) normalisation — **B**
11. [LO7] GEO2R performs its tests with A) DESeq2 B) BLAST C) limma D) t-SNE — **C**
12. [LO7] A volcano plot has on its axes A) mean and variance B) pI and mass C) time and intensity D) log2FC and −log10(adjusted p) — **D**
13. [LO7] In GDS5163 the most decreased genes include *katG* and *ahpC* because they A) were deleted in the Hpx⁻ strain B) are OxyR targets C) are rRNA genes D) are housekeeping genes — **A**
14. [LO7] *grxA*, *trxC* and *hemH* belong to the A) ArgR regulon B) OxyR regulon C) LexA regulon D) Fur regulon — **B**
15. [LO7] Clustering genes by correlation groups genes with A) similar absolute level B) similar length C) similar profiles across samples D) similar GC — **C**
16. [LO7] Before drawing a heat map, genes are usually A) sorted alphabetically B) log10 of length C) translated D) z-scored — **D**
17. [LO7] RNA-seq differs from arrays in that it A) can detect unknown transcripts B) needs probes C) cannot quantify D) only works in bacteria — **A**
18. [LO7] TPM normalises for A) depth only B) depth and transcript length C) GC only D) batch — **B**
19. [LO7] DESeq2 models counts with A) a normal distribution B) a uniform distribution C) a negative binomial distribution D) a chi-square table — **C**
20. [LO7] The GEO record type for a curated dataset is A) GSM B) GPL C) PXD D) GDS — **D**

## B. Short-answer questions (3 marks each)

1. [LO7] **Numerical.** Target Ct 24.0 → 21.5 after treatment; reference 12.0 → 12.1. Fold change?  
   *Answer:* ΔΔCt = −2.6; 2^2.6 = 6.1-fold up.
2. [LO7] **Numerical.** A SAGE tag: 120 of 50,000 tags in A, 8 of 80,000 in B. Tags per million and ratio.  
   *Answer:* 2,400 and 100 TPM; ratio 24.
3. [LO7] **Numerical (fold change).** *grxA* log2FC = 4.93. Linear fold change?  
   *Answer:* 2^4.93 ≈ 30.5.
4. [LO7] **Numerical.** BH: p = 0.001, 0.008, 0.039, 0.041, 0.20 (m = 5), FDR 0.05. Which are called?  
   *Answer:* The first two.
5. [LO7] Why are biological replicates required?  
   *Answer:* To estimate natural variation between cultures/individuals so a test can separate real changes from noise.
6. [LO7] Why does limma find more genes than a Welch t-test with n = 3?  
   *Answer:* Empirical-Bayes moderation stabilises gene-wise variances using all genes, increasing power.
7. [LO7] Give two advantages and one disadvantage of RNA-seq relative to microarrays.  
   *Answer:* New transcripts and isoforms; wider dynamic range; disadvantage: more complex data handling and higher cost per sample in some settings.
8. [LO7] Choose a method: (a) validate 5 genes; (b) find where a gene is expressed in an embryo; (c) measure protein phosphorylation.  
   *Answer:* RT-qPCR; in situ hybridisation; quantitative (phospho)proteomics.

## C. Long-answer questions (10 marks each)

1. [LO7] Describe a differential-expression analysis of GDS5163 from the GEO record to a biological conclusion: data scale, groups, fold change, test, multiple testing, volcano plot and the OxyR regulon.  
   *Marking:* data (2); log2FC (1); test and limma (2); BH (2); volcano and controls (1); biology (2).
2. [LO7] Compare Northern blot, RT-qPCR, SAGE, microarrays and RNA-seq in principle, throughput and what each can discover.  
   *Marking:* 2 marks per method.
3. [LO7] Explain hierarchical clustering and heat maps using GDS2427: transformation, filtering, distance, linkage and the interpretation of the *arg* gene block and the sample tree.  
   *Marking:* transform/filter (2); distance and linkage (2); heat map construction (2); interpretation of the arg block (2); sample tree and caution (2).
