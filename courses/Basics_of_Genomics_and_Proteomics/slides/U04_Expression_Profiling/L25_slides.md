---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 25: Why Measure Expression, and Traditional Single-Gene Methods"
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
# Lecture 25 — Why Measure Expression, and Traditional Single-Gene Methods
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: Same Genome, Different Cells

```text
* Every cell of a person carries the same genome; liver, neuron and muscle
  express different gene sets.
* E. coli under peroxide stress switches on the OxyR regulon.
```

**Speaker notes:**
* Expression profiling measures which genes are transcribed, and how much,
  in a given state.

<!--
* Expression profiling measures which genes are transcribed, and how much,
  in a given state.
-->


---

## Slide 2: Northern Blot (1977)

```text
  RNA -> denaturing gel -> transfer to membrane -> labelled probe -> band

* Shows transcript size and relative amount.
* One gene per probe; needs micrograms of RNA.
```

**Speaker notes:**
* Named after the Southern blot (DNA), invented by Edwin Southern.
* Still the clearest test for transcript size and processing.

<!--
* Named after the Southern blot (DNA), invented by Edwin Southern.
* Still the clearest test for transcript size and processing.
-->


---

## Slide 3: RT-PCR and qPCR

```text
  RNA -> reverse transcriptase -> cDNA -> PCR with gene-specific primers
  qPCR: fluorescence each cycle; Ct = cycle where signal crosses threshold
```

**Speaker notes:**
* One cycle difference = two-fold difference (if efficiency is 100 %).
* The most sensitive and quantitative single-gene method; used to validate
  array and RNA-seq results.

<!--
* One cycle difference = two-fold difference (if efficiency is 100 %).
* The most sensitive and quantitative single-gene method; used to validate
  array and RNA-seq results.
-->


---

## Slide 4: The Delta-Delta-Ct Calculation

```text
  dCt = Ct(target) - Ct(reference gene)
  ddCt = dCt(treated) - dCt(control)
  fold change = 2^(-ddCt)
```

**Speaker notes:**
* Reference genes (e.g. rrsA/16S, gapA in bacteria; GAPDH, ACTB in human)
  correct for RNA input; they must not change between conditions.

<!--
* Reference genes (e.g. rrsA/16S, gapA in bacteria; GAPDH, ACTB in human)
  correct for RNA input; they must not change between conditions.
-->


---

## Slide 5: In Situ Hybridisation and Reporters

```text
* In situ hybridisation: where in a tissue or embryo a gene is expressed.
* Reporter fusions: promoter-lacZ or promoter-GFP show expression in
  living cells.
```

**Speaker notes:**
* These methods add spatial information that bulk methods lose.

<!--
* These methods add spatial information that bulk methods lose.
-->


---

## Slide 6: Limits of Single-Gene Methods

```text
* You must choose the gene in advance.
* Low throughput: tens of genes per experiment.
* Cannot discover unexpected responses.
```

**Speaker notes:**
* Global methods (Lectures 26-29) measure all genes at once and find the
  unexpected, e.g. motility genes falling in Hpx- cells (U04_C1).

<!--
* Global methods (Lectures 26-29) measure all genes at once and find the
  unexpected, e.g. motility genes falling in Hpx- cells (U04_C1).
-->


---

## Slide 7: Expression Data Are Relative

```text
* Measurements compare a state with a reference (control, time 0).
* Log2 ratios: +1 = double, -1 = half, 0 = unchanged.
```

**Speaker notes:**
* Biological replicates are needed because expression varies between cultures.

<!--
* Biological replicates are needed because expression varies between cultures.
-->


---

## Slide 8: Summary

```text
* Expression differs between cell types and conditions.
* Northern blot, RT-qPCR, in situ and reporters measure one gene at a time.
* qPCR fold change = 2^(-ddCt).
```

**Speaker notes:**
* Next: the first global methods, ESTs and SAGE.

<!--
* Next: the first global methods, ESTs and SAGE.
-->
