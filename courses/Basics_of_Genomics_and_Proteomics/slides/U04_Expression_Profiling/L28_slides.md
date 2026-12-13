---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 28: Analysis of RNA Expression"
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
# Lecture 28 — Analysis of RNA Expression
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: The Question

```text
  Which of ~4,200 E. coli genes change between Hpx- and wild type (GDS5163)?

* Effect size: fold change.
* Evidence: a statistical test using replicates.
* Many tests: correct for multiple testing.
```

**Speaker notes:**
* Notebook U04_C1 does each step; Practical S13 repeats it in GEO2R.

<!--
* Notebook U04_C1 does each step; Practical S13 repeats it in GEO2R.
-->


---

## Slide 2: Fold Change on a Log Scale

```text
  log2FC = mean(log2 treated) - mean(log2 control)
  +1 = 2x up, -1 = 2x down, +3 = 8x up
```

**Speaker notes:**
* Log scale makes up and down symmetric and stabilises variance.
* katG in GDS5163: log2FC = -7.52 (the gene was deleted).

<!--
* Log scale makes up and down symmetric and stabilises variance.
* katG in GDS5163: log2FC = -7.52 (the gene was deleted).
-->


---

## Slide 3: Why Replicates and a Test

```text
* Expression varies between cultures; a 2-fold change can arise by chance.
* t-test: difference of means / standard error.
* limma (GEO2R): moderated t, borrows variance information across genes.
```

**Speaker notes:**
* With 3 replicates, gene-wise variance estimates are unstable; moderation
  helps (limma 551 genes vs Welch 513 at q < 0.05, |log2FC| >= 1).

<!--
* With 3 replicates, gene-wise variance estimates are unstable; moderation
  helps (limma 551 genes vs Welch 513 at q < 0.05, |log2FC| >= 1).
-->


---

## Slide 4: Multiple Testing

```text
  4,208 tests at p < 0.05 -> ~210 false positives expected
  Benjamini-Hochberg: control the false discovery rate (FDR)
  q < 0.05: about 5 % of called genes expected false
```

**Speaker notes:**
* GDS5163: 2,128 genes with p < 0.05; after BH and |log2FC| >= 1: 277 up,
  236 down (Welch).

<!--
* GDS5163: 2,128 genes with p < 0.05; after BH and |log2FC| >= 1: 277 up,
  236 down (Welch).
-->


---

## Slide 5: The Volcano Plot

```text
[Visual: x = log2FC, y = -log10(q); red up-regulated grxA, trxC, hemH, dps;
 blue down: katG, ahpC, ahpF (deleted), nap, tar, tap]
```

**Speaker notes:**
* Top corners: large and significant changes.
* The deleted genes are a built-in positive control.
* OxyR regulon up: the Hpx- cells are under peroxide stress.

<!--
* Top corners: large and significant changes.
* The deleted genes are a built-in positive control.
* OxyR regulon up: the Hpx- cells are under peroxide stress.
-->


---

## Slide 6: Clustering and Heat Maps

```text
* Hierarchical clustering on correlation distance, average linkage.
* Heat map: genes z-scored, rows and columns ordered by the trees.
* GDS2427: arg/art genes form one block, high in the argR mutant.
```

**Speaker notes:**
* Clustering groups co-regulated genes (regulons) without prior knowledge.
* Sample tree: the argR mutant arrays separate; wild type +/- arginine mix.

<!--
* Clustering groups co-regulated genes (regulons) without prior knowledge.
* Sample tree: the argR mutant arrays separate; wild type +/- arginine mix.
-->


---

## Slide 7: From Gene Lists to Biology

```text
* Map genes to KEGG pathways or GO terms; test enrichment.
* Look for known regulons (OxyR, ArgR) as sanity checks.
* Validate key genes with qPCR.
```

**Speaker notes:**
* Unexpected changes (tpx/tyrR region in GDS2427) can reflect strain
  background differences, not the regulator studied.

<!--
* Unexpected changes (tpx/tyrR region in GDS2427) can reflect strain
  background differences, not the regulator studied.
-->


---

## Slide 8: Summary

```text
* log2FC + replicate-based test + FDR correction = differential expression.
* Volcano plot shows both; heat maps and clustering show patterns.
* Interpret with pathways and controls.
```

**Speaker notes:**
* Practical S13: GEO2R on GSE56133; notebooks U04_C1, U04_C2, U04_P.

<!--
* Practical S13: GEO2R on GSE56133; notebooks U04_C1, U04_C2, U04_P.
-->
