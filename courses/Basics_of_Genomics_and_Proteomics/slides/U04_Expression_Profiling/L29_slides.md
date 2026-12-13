---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 29: RNA-seq as the Current Standard; Proteome-Level Profiling"
footer: "Basics of Genomics & Proteomics · B.Tech. Bioinformatics, Semester III"
style: |
  section {
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    padding: 30px;
    background: #0f172a;
    color: #f8fafc;
  }
  h1, h2, h3 {
    color: #38bdf8;
  }
  pre {
    background: #020617;
    color: #a5f3fc;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 12px;
    font-size: 14px;
  }
  footer, header {
    font-size: 11px;
    color: #64748b;
  }
---

<!-- _class: lead -->
# Lecture 29 — RNA-seq as the Current Standard; Proteome-Level Profiling
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: RNA-seq in One Picture

```text
  RNA -> (rRNA depletion or poly(A) selection) -> fragment -> cDNA ->
  adapters -> sequence millions of reads -> align to genome -> count per gene
```

**Speaker notes:**
* Mortazavi et al. (2008), Nagalakshmi et al. (2008): first RNA-seq studies.
* Counting reads is the modern form of SAGE tag counting.

<!--
* Mortazavi et al. (2008), Nagalakshmi et al. (2008): first RNA-seq studies.
* Counting reads is the modern form of SAGE tag counting.
-->


---

## Slide 2: Counts, not Intensities

```text
* Expression = number of reads mapped to a gene.
* Normalise for sequencing depth and gene length: CPM, TPM.
* Wide dynamic range: no saturation, little background.
```

**Speaker notes:**
* A gene twice as long gets twice the reads at the same expression level.

<!--
* A gene twice as long gets twice the reads at the same expression level.
-->


---

## Slide 3: What RNA-seq Adds over Arrays

```text
* No probe design: works for any organism with or without a genome.
* Detects new genes, isoforms, splice junctions, fusion transcripts.
* Allele-specific expression, RNA editing, small RNAs.
```

**Speaker notes:**
* In bacteria: operon structure, transcription start sites (dRNA-seq),
  small regulatory RNAs.

<!--
* In bacteria: operon structure, transcription start sites (dRNA-seq),
  small regulatory RNAs.
-->


---

## Slide 4: Differential Expression from Counts

```text
* Count data follow a negative binomial distribution (overdispersed).
* DESeq2, edgeR: model counts, shrink dispersion across genes, test, BH.
* Same logic as limma: borrow information across genes.
```

**Speaker notes:**
* Depth and replicates trade off; 3+ biological replicates still needed.
* Detailed pipelines are taught in CBBI-615.

<!--
* Depth and replicates trade off; 3+ biological replicates still needed.
* Detailed pipelines are taught in CBBI-615.
-->


---

## Slide 5: Single-Cell and Spatial

```text
* scRNA-seq: expression profile of each cell; cell types from clustering.
* Spatial transcriptomics: expression with tissue coordinates.
```

**Speaker notes:**
* The heat maps and clustering of Lecture 28 apply directly.

<!--
* The heat maps and clustering of Lecture 28 apply directly.
-->


---

## Slide 6: Proteome-Level Expression Profiling

```text
* Quantitative proteomics measures protein amounts (Unit 2):
  label-free LC-MS/MS, SILAC, TMT.
* mRNA and protein agree only partly (r ~ 0.4-0.7).
```

**Speaker notes:**
* For enzymes and drug targets, protein data are closer to function.

<!--
* For enzymes and drug targets, protein data are closer to function.
-->


---

## Slide 7: Choosing a Method

```text
  question                                      method
  validate 5 genes                              RT-qPCR
  all genes, model organism, many samples      RNA-seq (arrays if data exist)
  unknown transcripts / non-model organism     RNA-seq
  where in a tissue                            in situ / spatial
  protein amount or modification               quantitative proteomics
```

**Speaker notes:**
* End-semester questions ask you to choose and justify a method.

<!--
* End-semester questions ask you to choose and justify a method.
-->


---

## Slide 8: Summary

```text
* RNA-seq counts reads; normalise by depth and length.
* It finds new transcripts and isoforms and has a wide range.
* Proteomics measures the protein level, which mRNA predicts only partly.
```

**Speaker notes:**
* Next: applications of genome analysis (final lecture).

<!--
* Next: applications of genome analysis (final lecture).
-->
