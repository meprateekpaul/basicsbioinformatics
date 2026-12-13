---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 27: DNA Microarrays"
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
# Lecture 27 — DNA Microarrays
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: Hybridisation in Parallel

```text
* Thousands of probes on a glass slide or chip, one (or more) per gene.
* Labelled cDNA from a sample hybridises to its complementary probes.
* Spot intensity ~ transcript abundance.
```

**Speaker notes:**
* Schena et al. (1995): first cDNA microarray, 45 Arabidopsis genes.
* By 2000 whole-genome arrays for yeast and E. coli were routine.

<!--
* Schena et al. (1995): first cDNA microarray, 45 Arabidopsis genes.
* By 2000 whole-genome arrays for yeast and E. coli were routine.
-->


---

## Slide 2: Spotted (cDNA) Arrays

```text
* PCR products or long oligos printed by a robot.
* Two-colour design: control labelled Cy3 (green), treated Cy5 (red),
  mixed on one array; ratio red/green per spot.
```

**Speaker notes:**
* The ratio cancels spot-size differences between arrays.
* Dye bias corrected by dye swaps.

<!--
* The ratio cancels spot-size differences between arrays.
* Dye bias corrected by dye swaps.
-->


---

## Slide 3: Oligonucleotide Arrays (Affymetrix)

```text
* 25-mer probes synthesised in situ by photolithography.
* Each gene = a probe set of 11-16 probes; perfect match / mismatch pairs.
* One-colour: one sample per chip; compare chips.
```

**Speaker notes:**
* GDS5163 and GDS2427 used the Affymetrix E. coli Genome 2.0 array.
* Probe IDs like 1766075_s_at: "_s_" means the probe set matches several
  transcripts (e.g. the same gene in different E. coli strains).

<!--
* GDS5163 and GDS2427 used the Affymetrix E. coli Genome 2.0 array.
* Probe IDs like 1766075_s_at: "_s_" means the probe set matches several
  transcripts (e.g. the same gene in different E. coli strains).
-->


---

## Slide 4: From Image to Matrix

```text
  scan -> spot intensities -> background correction -> summarise probes ->
  normalise between arrays -> log2 -> gene x sample matrix
```

**Speaker notes:**
* Affymetrix summaries: MAS5 (unlogged, GDS2427), RMA (log2, GDS5163).
* Normalisation removes technical differences (labelling, scanning).

<!--
* Affymetrix summaries: MAS5 (unlogged, GDS2427), RMA (log2, GDS5163).
* Normalisation removes technical differences (labelling, scanning).
-->


---

## Slide 5: Design Matters

```text
* Biological replicates (independent cultures) >= 3 per group.
* Randomise processing order; avoid confounding batch with condition.
* Reference design vs direct comparison for two-colour arrays.
```

**Speaker notes:**
* GDS5163: 3 Hpx- and 3 wild-type arrays.

<!--
* GDS5163: 3 Hpx- and 3 wild-type arrays.
-->


---

## Slide 6: Public Data: GEO and ArrayExpress

```text
  GSE series (an experiment), GSM samples, GPL platforms,
  GDS curated datasets (value-type, subsets, ready for GEO2R/profiles)
```

**Speaker notes:**
* MIAME: minimum information about a microarray experiment, required by
  journals.
* Course data: GDS5163 (GSE56133), GDS2427 (GSE4724).

<!--
* MIAME: minimum information about a microarray experiment, required by
  journals.
* Course data: GDS5163 (GSE56133), GDS2427 (GSE4724).
-->


---

## Slide 7: Limitations

```text
* Only measures what the probes target.
* Cross-hybridisation; background limits low-expression genes.
* Saturation at high intensity; ratios compressed.
```

**Speaker notes:**
* RNA-seq (Lecture 29) removes most of these limits.

<!--
* RNA-seq (Lecture 29) removes most of these limits.
-->


---

## Slide 8: Summary

```text
* Arrays measure thousands of transcripts by hybridisation.
* Two-colour (ratio) and one-colour (Affymetrix) designs.
* Image -> normalised log2 matrix -> analysis (Lecture 28).
```

**Speaker notes:**
* GEO holds the data; Practical S13 queries it with GEO2R.

<!--
* GEO holds the data; Practical S13 queries it with GEO2R.
-->
