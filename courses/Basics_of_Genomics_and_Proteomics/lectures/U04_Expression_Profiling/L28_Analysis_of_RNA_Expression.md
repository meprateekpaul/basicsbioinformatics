# Lecture 28 — Analysis of RNA Expression

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Analysis of RNA expression  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 14 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: The Question
================================================================================
  Which of ~4,200 E. coli genes change between Hpx- and wild type (GDS5163)?

* Effect size: fold change.
* Evidence: a statistical test using replicates.
* Many tests: correct for multiple testing.

Speaker Bullets:
* Notebook U04_C1 does each step; Practical S13 repeats it in GEO2R.
```

```
================================================================================
SLIDE 2: Fold Change on a Log Scale
================================================================================
  log2FC = mean(log2 treated) - mean(log2 control)
  +1 = 2x up, -1 = 2x down, +3 = 8x up

Speaker Bullets:
* Log scale makes up and down symmetric and stabilises variance.
* katG in GDS5163: log2FC = -7.52 (the gene was deleted).
```

```
================================================================================
SLIDE 3: Why Replicates and a Test
================================================================================
* Expression varies between cultures; a 2-fold change can arise by chance.
* t-test: difference of means / standard error.
* limma (GEO2R): moderated t, borrows variance information across genes.

Speaker Bullets:
* With 3 replicates, gene-wise variance estimates are unstable; moderation
  helps (limma 551 genes vs Welch 513 at q < 0.05, |log2FC| >= 1).
```

```
================================================================================
SLIDE 4: Multiple Testing
================================================================================
  4,208 tests at p < 0.05 -> ~210 false positives expected
  Benjamini-Hochberg: control the false discovery rate (FDR)
  q < 0.05: about 5 % of called genes expected false

Speaker Bullets:
* GDS5163: 2,128 genes with p < 0.05; after BH and |log2FC| >= 1: 277 up,
  236 down (Welch).
```

```
================================================================================
SLIDE 5: The Volcano Plot
================================================================================
[Visual: x = log2FC, y = -log10(q); red up-regulated grxA, trxC, hemH, dps;
 blue down: katG, ahpC, ahpF (deleted), nap, tar, tap]

Speaker Bullets:
* Top corners: large and significant changes.
* The deleted genes are a built-in positive control.
* OxyR regulon up: the Hpx- cells are under peroxide stress.
```

```
================================================================================
SLIDE 6: Clustering and Heat Maps
================================================================================
* Hierarchical clustering on correlation distance, average linkage.
* Heat map: genes z-scored, rows and columns ordered by the trees.
* GDS2427: arg/art genes form one block, high in the argR mutant.

Speaker Bullets:
* Clustering groups co-regulated genes (regulons) without prior knowledge.
* Sample tree: the argR mutant arrays separate; wild type +/- arginine mix.
```

```
================================================================================
SLIDE 7: From Gene Lists to Biology
================================================================================
* Map genes to KEGG pathways or GO terms; test enrichment.
* Look for known regulons (OxyR, ArgR) as sanity checks.
* Validate key genes with qPCR.

Speaker Bullets:
* Unexpected changes (tpx/tyrR region in GDS2427) can reflect strain
  background differences, not the regulator studied.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* log2FC + replicate-based test + FDR correction = differential expression.
* Volcano plot shows both; heat maps and clustering show patterns.
* Interpret with pathways and controls.

Speaker Bullets:
* Practical S13: GEO2R on GSE56133; notebooks U04_C1, U04_C2, U04_P.
```

---

## Detailed Comprehensive Technical Notes

### 1. Normalisation and scale

Before analysis, arrays are normalised so that technical differences (RNA amount, labelling, scanner) do not appear as biology. Box plots of each array should have similar medians and spreads. Values are analysed on the log2 scale, where fold changes are differences and up/down changes are symmetric.

### 2. Testing each gene

For each gene the two-sample t statistic compares the difference of group means with its standard error. Welch's version does not assume equal variances. With three replicates the variance estimate is noisy: a gene can look highly significant because its three values happen to be close. **limma** (Smyth 2004) fits a linear model per gene and shrinks gene-wise variances toward a common prior estimated from all genes (empirical Bayes), giving the moderated t-statistic. GEO2R uses limma. In GDS5163 the log2 fold changes from limma and from simple group means are identical (correlation 1.0); limma calls 551 genes at q < 0.05 and |log2FC| ≥ 1 against 513 for Welch, with all 513 included in the limma list.

### 3. Multiple testing

Testing m genes at level α gives about mα false positives when nothing changes. The Bonferroni correction (α/m) controls the chance of any false positive but is very strict. The **Benjamini–Hochberg** procedure controls the expected proportion of false discoveries: sort p-values, compare the i-th smallest with (i/m) × q, and call all genes up to the largest that passes. Adjusted p-values (q-values in common usage) are reported.

### 4. Visualisation

- **Volcano plot**: log2FC against −log10(adjusted p).
- **MA plot**: log ratio against average intensity; shows intensity-dependent bias.
- **Heat map**: rows (genes) z-scored, rows and columns ordered by hierarchical clustering.
- **PCA**: samples in the space of the first principal components; replicates should group.

### 5. Clustering

Hierarchical clustering repeatedly joins the two closest objects; distances between clusters are defined by the linkage (average, complete, single). Correlation distance (1 − r) groups genes with similar profiles regardless of absolute level. In GDS2427 the arginine biosynthesis and transport genes (*argA–I*, *artIJPQ*) cluster together and are high in the *argR* mutant, recovering the ArgR regulon.

### 6. Interpretation

Gene lists are interpreted through pathways (KEGG), GO enrichment and known regulons, and key findings are confirmed by qPCR or independent data. Positive controls (deleted genes, known targets) check that the analysis worked.

---

## Worked Example: Benjamini–Hochberg by Hand

Five genes have p = 0.001, 0.008, 0.039, 0.041, 0.20 (m = 5), target FDR 0.05.

**Step 1.** Thresholds (i/m) × 0.05: 0.01, 0.02, 0.03, 0.04, 0.05.  
**Step 2.** Compare: 0.001 ≤ 0.01 yes; 0.008 ≤ 0.02 yes; 0.039 ≤ 0.03 no; 0.041 ≤ 0.04 no; 0.20 ≤ 0.05 no.  
**Step 3.** The largest i passing is 2, so genes 1 and 2 are called. With unadjusted p < 0.05 four genes would have been called.

---

## Formative In-Class Checks

### Question 1
A gene has log2FC = 3. By what factor did it change?  
**Answer:** 2³ = 8-fold increase.

### Question 2
Why does limma find more significant genes than a t-test with three replicates?  
**Answer:** It stabilises each gene's variance by borrowing information from all genes, which avoids very small or very large variance estimates and increases power.

### Question 3
What does "q < 0.05" promise about a list of 500 genes?  
**Answer:** About 5 % (around 25) of them are expected to be false discoveries.
