# Lecture 27 — DNA Microarrays

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Analysis of RNA expression  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 14 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Hybridisation in Parallel
================================================================================
* Thousands of probes on a glass slide or chip, one (or more) per gene.
* Labelled cDNA from a sample hybridises to its complementary probes.
* Spot intensity ~ transcript abundance.

Speaker Bullets:
* Schena et al. (1995): first cDNA microarray, 45 Arabidopsis genes.
* By 2000 whole-genome arrays for yeast and E. coli were routine.
```

```
================================================================================
SLIDE 2: Spotted (cDNA) Arrays
================================================================================
* PCR products or long oligos printed by a robot.
* Two-colour design: control labelled Cy3 (green), treated Cy5 (red),
  mixed on one array; ratio red/green per spot.

Speaker Bullets:
* The ratio cancels spot-size differences between arrays.
* Dye bias corrected by dye swaps.
```

```
================================================================================
SLIDE 3: Oligonucleotide Arrays (Affymetrix)
================================================================================
* 25-mer probes synthesised in situ by photolithography.
* Each gene = a probe set of 11-16 probes; perfect match / mismatch pairs.
* One-colour: one sample per chip; compare chips.

Speaker Bullets:
* GDS5163 and GDS2427 used the Affymetrix E. coli Genome 2.0 array.
* Probe IDs like 1766075_s_at: "_s_" means the probe set matches several
  transcripts (e.g. the same gene in different E. coli strains).
```

```
================================================================================
SLIDE 4: From Image to Matrix
================================================================================
  scan -> spot intensities -> background correction -> summarise probes ->
  normalise between arrays -> log2 -> gene x sample matrix

Speaker Bullets:
* Affymetrix summaries: MAS5 (unlogged, GDS2427), RMA (log2, GDS5163).
* Normalisation removes technical differences (labelling, scanning).
```

```
================================================================================
SLIDE 5: Design Matters
================================================================================
* Biological replicates (independent cultures) >= 3 per group.
* Randomise processing order; avoid confounding batch with condition.
* Reference design vs direct comparison for two-colour arrays.

Speaker Bullets:
* GDS5163: 3 Hpx- and 3 wild-type arrays.
```

```
================================================================================
SLIDE 6: Public Data: GEO and ArrayExpress
================================================================================
  GSE series (an experiment), GSM samples, GPL platforms,
  GDS curated datasets (value-type, subsets, ready for GEO2R/profiles)

Speaker Bullets:
* MIAME: minimum information about a microarray experiment, required by
  journals.
* Course data: GDS5163 (GSE56133), GDS2427 (GSE4724).
```

```
================================================================================
SLIDE 7: Limitations
================================================================================
* Only measures what the probes target.
* Cross-hybridisation; background limits low-expression genes.
* Saturation at high intensity; ratios compressed.

Speaker Bullets:
* RNA-seq (Lecture 29) removes most of these limits.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Arrays measure thousands of transcripts by hybridisation.
* Two-colour (ratio) and one-colour (Affymetrix) designs.
* Image -> normalised log2 matrix -> analysis (Lecture 28).

Speaker Bullets:
* GEO holds the data; Practical S13 queries it with GEO2R.
```

---

## Detailed Comprehensive Technical Notes

### 1. Principle

A microarray is an ordered set of DNA probes fixed on a solid surface. RNA from a sample is converted to labelled cDNA (or cRNA) and hybridised; after washing, a scanner measures the fluorescence at each probe. Because hybridisation is specific, intensity reflects the abundance of the matching transcript.

### 2. Platforms

- **Spotted arrays**: cDNA clones or long oligonucleotides printed by pins. Usually two-colour: two samples labelled with Cy3 and Cy5 are hybridised to the same array and the log ratio is computed per spot.
- **In situ synthesised oligonucleotide arrays**: Affymetrix GeneChips build 25-mer probes base by base using photolithography. A probe set of 11–16 probes represents a gene; older designs paired each perfect-match probe with a mismatch probe (central base changed) to estimate non-specific binding. One sample per array.
- **Bead and ink-jet arrays** (Illumina BeadChip, Agilent) are other formats.

### 3. Pre-processing

Steps: image analysis (finding spots), background correction, summarisation of probe-level data into one value per probe set, normalisation across arrays (quantile normalisation in RMA), and log2 transformation. **MAS5** produces unlogged signals (as in GDS2427: median about 90, maximum about 10,000); **RMA** produces log2 values (GDS5163: median about 8.7, maximum about 15.4). Analysts must check which they have before computing fold changes (U04_C1, U04_C2).

### 4. GEO

NCBI Gene Expression Omnibus stores platform records (GPL), sample records (GSM), series (GSE) and curated DataSets (GDS). A GDS groups samples into subsets (for example "genotype/variation: Hpx− mutant") and provides a single value matrix, which our `data/expression/` files are taken from (restricted to probes that map to K-12 genes). GEO2R runs limma on a GSE (Lecture 28).

### 5. Limits

Arrays measure only designed probes, cross-hybridise between similar sequences, have a limited dynamic range (background at the low end, saturation at the high end) and cannot find new transcripts or splice junctions. They were replaced by RNA-seq for most research, but array data in GEO remain a large public resource.

---

## Worked Example: Two-Colour Ratio

A spot gives background-corrected intensities Cy5 (treated) = 4,800 and Cy3 (control) = 1,200.

**Step 1.** Ratio = 4,800/1,200 = 4.  
**Step 2.** log2 ratio = 2: the gene is four-fold higher in the treated sample.  
**Step 3.** If a dye-swap array gives log2(Cy5/Cy3) = −1.8 (now control is Cy5), the average of 2 and 1.8 = 1.9 corrects for dye bias.

---

## Formative In-Class Checks

### Question 1
In a two-colour array, why is the ratio more reliable than the absolute intensity?  
**Answer:** Both samples share the same spot, so variation in spot size and probe amount cancels in the ratio.

### Question 2
What is a probe set on an Affymetrix array?  
**Answer:** A group of 11–16 different 25-mer probes targeting one transcript, summarised into one expression value.

### Question 3
GDS2427 values range from 0.1 to 10,062. What must you do before computing fold changes?  
**Answer:** Log2-transform them (after handling values below 1), because they are unlogged MAS5 signals.
