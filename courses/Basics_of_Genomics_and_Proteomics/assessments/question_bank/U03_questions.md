# Question Bank — Unit 3: Genome Annotation and Gene Function

**Course:** CBBI-504 · **Lectures:** L15–L24 · **Learning outcomes:** LO4, LO5, LO6  
20 multiple-choice, 8 short-answer and 3 long-answer questions, with answers. Numbers come from real tool runs saved in `data/expected/`.

---

## A. Multiple-choice questions (1 mark each)

1. [LO4] N50 of an assembly is A) the contig length such that half the assembly is in contigs at least that long B) the number of contigs C) the mean contig length D) the coverage — **A**
2. [LO4] At coverage C, the expected uncovered fraction is about A) 1/C B) e^(−C) C) C² D) 0.5 — **B**
3. [LO4] An EST is A) a full-length cDNA B) a protein sequence C) a single-pass read from a cDNA clone D) a genome assembly — **C**
4. [LO4] A stop codon is expected in random sequence about every A) 3 B) 64 C) 100 codons D) 21 — **D**
5. [LO4] getorf `-find 1` reports A) start-to-stop ORFs B) stop-to-stop regions C) introns D) promoters — **A**
6. [LO4] Lambda has how many ATG-to-stop ORFs of at least 300 nt? A) 30 B) 67 C) 319 D) 73 — **B**
7. [LO4] GLIMMER3's model is an A) HMM of exons B) neural network C) interpolated context model D) BLAST database — **C**
8. [LO4] The `build-icm` step A) predicts genes B) extracts ORFs C) counts stop codons D) trains the model — **D**
9. [LO4] Prodigal predicts starts well because it models A) the RBS B) introns C) poly(A) D) CpG islands — **A**
10. [LO4] GENSCAN is a A) prokaryotic gene finder B) generalised HMM gene finder for eukaryotes C) BLAST variant D) GO browser — **B**
11. [LO4] On K-12, Prodigal's sensitivity was A) 0.831 B) 0.922 C) 0.960 D) 1.000 — **C**
12. [LO5] Orthologs diverged by A) duplication B) horizontal transfer C) convergence D) speciation — **D**
13. [LO5] The bit score is preferred over the E-value for comparing searches because it A) does not depend on database size B) ignores gaps C) is always below 1 D) measures identity — **A**
14. [LO5] Pfam families are built as A) PROSITE patterns B) profile HMMs C) structures D) GO terms — **B**
15. [LO5] Which GO code is experimental? A) IEA B) ISS C) IDA D) NAS — **C**
16. [LO5] "Protein folding" is a GO A) molecular function B) cellular component C) evidence code D) biological process — **D**
17. [LO5] KEGG organism code for *E. coli* K-12 MG1655 is A) eco B) ecs C) ece D) ecl — **A**
18. [LO6] RBH stands for A) random best hit B) reciprocal best hit C) reference BLAST hit D) repeated block homology — **B**
19. [LO6] K-12 and Sakai share how many RBH pairs? A) 1,392 B) 4,300 C) 3,675 D) 5,067 — **C**
20. [LO5] AlphaFold DB provides A) experimental structures B) GO terms C) mass spectra D) predicted structures for most UniProt proteins — **D**

## B. Short-answer questions (3 marks each)

1. [LO4] **Numerical.** 400,000 reads of 150 bp for a 4.64-Mb genome. Coverage and expected uncovered fraction?  
   *Answer:* 12.9×; e^(−12.9) ≈ 2.4 × 10⁻⁶.
2. [LO4] **Numerical.** Probability that 100 random codons contain no stop (equal base frequencies).  
   *Answer:* (61/64)¹⁰⁰ ≈ 0.008.
3. [LO4] **Numerical (sensitivity/specificity).** GLIMMER predicts 64 lambda genes; 59 match 71 reference stops. Sensitivity and specificity?  
   *Answer:* 0.831 and 0.922.
4. [LO4] List the four GLIMMER3 commands in order and the role of each.  
   *Answer:* long-orfs (training ORFs), extract (sequences), build-icm (train model), glimmer3 (predict).
5. [LO5] When is it safe to transfer a function from a BLAST hit?  
   *Answer:* Identity ≥ ~40 % over ≥ ~70 % of the query, significant E-value, to a characterised (preferably orthologous) protein; check domains.
6. [LO5] Explain the GO true-path rule with an example.  
   *Answer:* Annotation to a term implies all its parents; a gene annotated to "protein folding" is also annotated to its ancestor processes.
7. [LO6] **Numerical.** *M. genitalium* has 504 proteins, 478 with RBH partners in *M. pneumoniae*. Fraction shared?  
   *Answer:* 0.948.
8. [LO6] What does a gap in the diagonal of a genome dot plot mean?  
   *Answer:* A region present in one genome and absent from the other (insertion/deletion, often an island or prophage).

## C. Long-answer questions (10 marks each)

1. [LO4] Describe how you would annotate a 20-kb bacterial contig structurally: ORF detection, gene prediction with GLIMMER and Prodigal, and evaluation. Use the LEE contig results (GLIMMER 16/18 TP, 18 predictions; Prodigal 18/18 TP, 22 predictions).  
   *Marking:* ORFs and limits (2); GLIMMER pipeline (2); Prodigal (1); evaluation measures (2); interpretation of results and island composition (3).
2. [LO5] A new gene has no BLAST hit above 30 % identity. Describe every line of evidence you would use to assign a function and how confident each is.  
   *Marking:* profile/domain search (2); structure prediction and Foldseek (2); genomic context, fusions, phylogenetic profiles (2); GO evidence codes (2); stating confidence (2).
3. [LO6] Compare *E. coli* K-12 and O157:H7 Sakai: genome sizes, orthologs, synteny and strain-specific genes. Explain what makes Sakai a pathogen.  
   *Marking:* numbers (2); RBH method (2); dot plot and inversions (2); unique genes with classes (2); virulence explanation: stx, LEE, pO157 (2).
