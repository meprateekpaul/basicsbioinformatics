# Lecture 29 — RNA-seq as the Current Standard; Proteome-Level Profiling

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Analysis of RNA expression (current methods)  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 15 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: RNA-seq in One Picture
================================================================================
  RNA -> (rRNA depletion or poly(A) selection) -> fragment -> cDNA ->
  adapters -> sequence millions of reads -> align to genome -> count per gene

Speaker Bullets:
* Mortazavi et al. (2008), Nagalakshmi et al. (2008): first RNA-seq studies.
* Counting reads is the modern form of SAGE tag counting.
```

```
================================================================================
SLIDE 2: Counts, not Intensities
================================================================================
* Expression = number of reads mapped to a gene.
* Normalise for sequencing depth and gene length: CPM, TPM.
* Wide dynamic range: no saturation, little background.

Speaker Bullets:
* A gene twice as long gets twice the reads at the same expression level.
```

```
================================================================================
SLIDE 3: What RNA-seq Adds over Arrays
================================================================================
* No probe design: works for any organism with or without a genome.
* Detects new genes, isoforms, splice junctions, fusion transcripts.
* Allele-specific expression, RNA editing, small RNAs.

Speaker Bullets:
* In bacteria: operon structure, transcription start sites (dRNA-seq),
  small regulatory RNAs.
```

```
================================================================================
SLIDE 4: Differential Expression from Counts
================================================================================
* Count data follow a negative binomial distribution (overdispersed).
* DESeq2, edgeR: model counts, shrink dispersion across genes, test, BH.
* Same logic as limma: borrow information across genes.

Speaker Bullets:
* Depth and replicates trade off; 3+ biological replicates still needed.
* Detailed pipelines are taught in CBBI-615.
```

```
================================================================================
SLIDE 5: Single-Cell and Spatial
================================================================================
* scRNA-seq: expression profile of each cell; cell types from clustering.
* Spatial transcriptomics: expression with tissue coordinates.

Speaker Bullets:
* The heat maps and clustering of Lecture 28 apply directly.
```

```
================================================================================
SLIDE 6: Proteome-Level Expression Profiling
================================================================================
* Quantitative proteomics measures protein amounts (Unit 2):
  label-free LC-MS/MS, SILAC, TMT.
* mRNA and protein agree only partly (r ~ 0.4-0.7).

Speaker Bullets:
* For enzymes and drug targets, protein data are closer to function.
```

```
================================================================================
SLIDE 7: Choosing a Method
================================================================================
  question                                      method
  validate 5 genes                              RT-qPCR
  all genes, model organism, many samples      RNA-seq (arrays if data exist)
  unknown transcripts / non-model organism     RNA-seq
  where in a tissue                            in situ / spatial
  protein amount or modification               quantitative proteomics

Speaker Bullets:
* End-semester questions ask you to choose and justify a method.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* RNA-seq counts reads; normalise by depth and length.
* It finds new transcripts and isoforms and has a wide range.
* Proteomics measures the protein level, which mRNA predicts only partly.

Speaker Bullets:
* Next: applications of genome analysis (final lecture).
```

---

## Detailed Comprehensive Technical Notes

### 1. Library preparation and sequencing

Total RNA is depleted of ribosomal RNA (essential in bacteria, which lack poly(A) tails on mRNA) or enriched for poly(A) mRNA (eukaryotes), fragmented and reverse-transcribed. Adapters are added and the library is sequenced, typically 10–50 million reads per sample for eukaryotes and a few million for bacteria. Strand-specific protocols keep the information on which strand was transcribed, which matters for overlapping and antisense genes.

### 2. Quantification

Reads are aligned to a genome (spliced aligners such as HISAT2 or STAR for eukaryotes) or pseudo-aligned to a transcriptome (Salmon, kallisto) and counted per gene or transcript. Normalisations:
- **CPM**: counts per million reads (depth only).
- **TPM**: reads per kilobase of transcript, then scaled so values sum to one million (depth and length); used to compare genes within a sample.

### 3. Differential expression

RNA-seq counts vary more than Poisson between biological replicates (overdispersion). DESeq2 and edgeR model counts with a negative binomial distribution, estimate a dispersion for each gene shrunk toward a fitted trend, and test for differences with Wald or likelihood-ratio tests followed by Benjamini–Hochberg correction. The output (log2 fold change, p, adjusted p) is read exactly like the limma table in U04_C1.

### 4. Beyond gene counts

RNA-seq detects novel transcripts, alternative splicing (junction reads), fusion genes in cancer, RNA editing and allele-specific expression. In bacteria, differential RNA-seq enriched for primary transcripts maps transcription start sites and small RNAs.

### 5. Proteome-level profiling

Quantitative proteomics measures relative protein abundance with label-free intensities, metabolic labels (SILAC) or isobaric tags (TMT, up to 18 samples per run). Because translation and degradation regulate protein levels (Lecture 9), proteome profiles complement transcript profiles. Integrated "multi-omics" studies measure both.

---

## Worked Example: CPM and TPM

Sample with 20 million reads. Gene A (1 kb) has 2,000 reads; gene B (4 kb) has 4,000 reads.

**Step 1. CPM.** A = 2,000/20 = 100; B = 4,000/20 = 200.  
**Step 2. Reads per kb.** A = 2,000; B = 1,000. Per kilobase, A is more highly expressed.  
**Step 3.** CPM suggests B is twice A; length-normalised values show A has twice as many transcripts. Use length-normalised values to compare genes within a sample, and CPM-based methods (with replicates) to compare the same gene across samples.

---

## Formative In-Class Checks

### Question 1
Why is rRNA depletion, not poly(A) selection, used for bacterial RNA-seq?  
**Answer:** Bacterial mRNAs generally lack stable poly(A) tails, and rRNA makes up most of the RNA.

### Question 2
Give two things RNA-seq can detect that a microarray cannot.  
**Answer:** New transcripts or genes not on the array; splice junctions and isoforms (also fusions, editing).

### Question 3
Which distribution do DESeq2 and edgeR use for counts, and why not Poisson?  
**Answer:** The negative binomial, because counts vary more between biological replicates than Poisson allows (overdispersion).
