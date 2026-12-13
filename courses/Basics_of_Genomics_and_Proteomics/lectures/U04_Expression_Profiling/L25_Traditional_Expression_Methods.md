# Lecture 25 — Why Measure Expression, and Traditional Single-Gene Methods

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Global expression profiling: introduction; traditional approaches to expression profiling  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 13 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Same Genome, Different Cells
================================================================================
* Every cell of a person carries the same genome; liver, neuron and muscle
  express different gene sets.
* E. coli under peroxide stress switches on the OxyR regulon.

Speaker Bullets:
* Expression profiling measures which genes are transcribed, and how much,
  in a given state.
```

```
================================================================================
SLIDE 2: Northern Blot (1977)
================================================================================
  RNA -> denaturing gel -> transfer to membrane -> labelled probe -> band

* Shows transcript size and relative amount.
* One gene per probe; needs micrograms of RNA.

Speaker Bullets:
* Named after the Southern blot (DNA), invented by Edwin Southern.
* Still the clearest test for transcript size and processing.
```

```
================================================================================
SLIDE 3: RT-PCR and qPCR
================================================================================
  RNA -> reverse transcriptase -> cDNA -> PCR with gene-specific primers
  qPCR: fluorescence each cycle; Ct = cycle where signal crosses threshold

Speaker Bullets:
* One cycle difference = two-fold difference (if efficiency is 100 %).
* The most sensitive and quantitative single-gene method; used to validate
  array and RNA-seq results.
```

```
================================================================================
SLIDE 4: The Delta-Delta-Ct Calculation
================================================================================
  dCt = Ct(target) - Ct(reference gene)
  ddCt = dCt(treated) - dCt(control)
  fold change = 2^(-ddCt)

Speaker Bullets:
* Reference genes (e.g. rrsA/16S, gapA in bacteria; GAPDH, ACTB in human)
  correct for RNA input; they must not change between conditions.
```

```
================================================================================
SLIDE 5: In Situ Hybridisation and Reporters
================================================================================
* In situ hybridisation: where in a tissue or embryo a gene is expressed.
* Reporter fusions: promoter-lacZ or promoter-GFP show expression in
  living cells.

Speaker Bullets:
* These methods add spatial information that bulk methods lose.
```

```
================================================================================
SLIDE 6: Limits of Single-Gene Methods
================================================================================
* You must choose the gene in advance.
* Low throughput: tens of genes per experiment.
* Cannot discover unexpected responses.

Speaker Bullets:
* Global methods (Lectures 26-29) measure all genes at once and find the
  unexpected, e.g. motility genes falling in Hpx- cells (U04_C1).
```

```
================================================================================
SLIDE 7: Expression Data Are Relative
================================================================================
* Measurements compare a state with a reference (control, time 0).
* Log2 ratios: +1 = double, -1 = half, 0 = unchanged.

Speaker Bullets:
* Biological replicates are needed because expression varies between cultures.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Expression differs between cell types and conditions.
* Northern blot, RT-qPCR, in situ and reporters measure one gene at a time.
* qPCR fold change = 2^(-ddCt).

Speaker Bullets:
* Next: the first global methods, ESTs and SAGE.
```

---

## Detailed Comprehensive Technical Notes

### 1. Why expression

The genome sets what a cell can make; gene expression sets what it does. Development, tissue identity, response to stress and disease all show up as changes in which genes are transcribed. In bacteria, regulons (sets of operons controlled by one regulator) respond together: OxyR activates *katG*, *ahpCF*, *grxA*, *trxC*, *dps* and *hemH* when H₂O₂ oxidises it.

### 2. Northern blotting

Total or poly(A) RNA is separated by size on a denaturing agarose gel, transferred to a nylon membrane and hybridised with a labelled probe for one gene. The band position gives transcript length (alternative transcripts appear as several bands) and intensity gives relative abundance, normalised to a control RNA.

### 3. Reverse transcription and quantitative PCR

RT converts RNA into cDNA; PCR with gene-specific primers then amplifies the target. In real-time qPCR a fluorescent dye (SYBR Green) or probe reports product after each cycle. The threshold cycle Ct is earlier for more abundant templates. With near 100 % efficiency each cycle doubles product, so ΔCt of 1 corresponds to a 2-fold difference. The ΔΔCt method (Livak and Schmittgen 2001) normalises to a reference gene and a control condition. The MIQE guidelines set reporting standards.

### 4. Spatial methods

RNA in situ hybridisation (with labelled antisense probes, now often single-molecule FISH) shows expression in tissue context. Reporter gene fusions (*lacZ*, *gfp*, luciferase) put a reporter under the control of a promoter of interest; promoter-*lacZ* fusions were central to bacterial regulation studies.

### 5. Toward global methods

All single-gene methods require a hypothesis about which gene to measure. Global methods measure thousands of genes in one experiment and allow discovery. They also bring the statistics problem of many simultaneous tests (Lecture 28).

---

## Worked Example: qPCR Fold Change

*katG* in wild type: Ct 24.0; reference *rrsA* 12.0. Same genes after H₂O₂: *katG* 21.5, *rrsA* 12.1.

**Step 1.** ΔCt(control) = 24.0 − 12.0 = 12.0; ΔCt(treated) = 21.5 − 12.1 = 9.4.  
**Step 2.** ΔΔCt = 9.4 − 12.0 = −2.6.  
**Step 3.** Fold change = 2^2.6 = 6.1: *katG* is about six-fold induced (log2FC = +2.6).

---

## Formative In-Class Checks

### Question 1
A target's Ct drops by 3 cycles after treatment, with no change in the reference gene. What is the fold change?  
**Answer:** 2³ = 8-fold increase.

### Question 2
Which method shows transcript length as well as amount?  
**Answer:** The Northern blot.

### Question 3
Why must a qPCR reference gene be stable between conditions?  
**Answer:** It is used to correct for the amount of input RNA; if it changes, the correction introduces a false fold change.
