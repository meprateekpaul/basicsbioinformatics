# Mid-Semester Examination

**Course:** CBBI-504 Basics of Genomics & Proteomics · **Week:** 8 · **Syllabus:** Unit 1 and Unit 3 up to Lecture L21  
**Time:** 90 minutes · **Maximum marks:** 40 · Closed book; calculators allowed

---

## Part I: Question Paper

### Section A — Multiple choice (10 × 1 = 10 marks)
1. [LO1] The C-value is the DNA content of A) a diploid nucleus B) a haploid genome C) a mitochondrion D) one chromosome
2. [LO1] Which genome is segmented? A) lambda B) influenza A C) *E. coli* D) SARS-CoV-2
3. [LO1] In humans, sequence derived from transposable elements makes up about A) 1.5 % B) 10 % C) 45 % D) 90 %
4. [LO1] The *thrB* and *thrC* genes of *E. coli* are adjacent because they A) are in one operon B) are paralogs C) are on a plasmid D) overlap by 100 bp
5. [LO4] Coverage of 10× means A) 10 reads in total B) each base is read about 10 times on average C) 10 % of the genome is read D) 10 contigs
6. [LO4] ESTs are A) single-pass cDNA reads B) assembled genomes C) protein sequences D) promoter sequences
7. [LO4] Bacterial genes are translated with genetic code table A) 1 B) 2 C) 4 D) 11
8. [LO4] GLIMMER's `-g110` option sets A) the gap penalty B) the minimum gene length C) the GC content D) the number of threads
9. [LO5] A BLAST hit with 28 % identity over 35 % of the query supports A) transferring the full name B) at most a domain-level annotation C) calling the gene a pseudogene D) nothing at all, ever
10. [LO5] Pfam is a database of A) protein families as profile HMMs B) 3D structures C) GO terms D) pathways

### Section B — Short answers (5 × 4 = 20 marks)
11. [LO1] Compute gene densities (genes per Mb) for lambda (48,502 bp, 73 genes), *E. coli* K-12 (4,641,652 bp, 4,290) and human (3,099 Mb, 20,054), and explain the difference in two sentences.
12. [LO1] Explain how cumulative GC skew locates the replication origin of *E. coli*. Where is its minimum in K-12, and how far is it from *oriC* (3,925,744)?
13. [LO1] *TP53*: 11 exons, span 19,149 bp, CDS 1,182 bp. Compute the coding fraction and protein length; name two mechanisms that produce p53 isoforms.
14. [LO4] Lambda ORFs at cut-offs 90, 300 and 600 nt number 319, 67 and 30; true positives 67, 48 and 26 of 71 genes. Compute sensitivity and PPV at each cut-off and explain the trade-off.
15. [LO4] GLIMMER on K-12: 4,397 predictions, 4,055 match 4,290 reference stops; Prodigal: 4,319 and 4,119. Compute sensitivity and specificity for both; why does Prodigal predict start codons better?

### Section C — Long answer (1 × 10 = 10 marks)
16. [LO1, LO4] *Either* (a) Explain the C-value paradox and its resolution with numbers from at least four genomes; *or* (b) Describe the GLIMMER3 pipeline step by step and how you would evaluate its predictions against a RefSeq annotation.

---

## Part II: Answer Key

**A.** 1 B, 2 B, 3 C, 4 A, 5 B, 6 A, 7 D, 8 B, 9 B, 10 A.

**11.** 1,505; 924; 6.5 genes/Mb (2). Phages and bacteria are densely coding; human DNA is mostly introns, repeats and intergenic sequence (2).  
**12.** Leading strand G-rich; skew changes sign at ori and ter; cumulative minimum at the origin (2). Minimum window starts at 3,930,000, about 4 kb from oriC (2).  
**13.** 1,182/19,149 = 0.062; 393 aa (2). Alternative splicing; alternative promoters/start codons (2).  
**14.** Sens 0.944, 0.676, 0.366; PPV 0.210, 0.716, 0.867 (3). Short cut-off finds genes but many false ORFs; long cut-off precise but misses short genes (1).  
**15.** GLIMMER 0.945 / 0.922; Prodigal 0.960 / 0.954 (3). Prodigal models the RBS and start-codon usage (1).  
**16.** Mark as in question bank U01 C1 or U03 C1.
