# Lecture 09 — Genomics versus Proteomics, and Proteomics in the New Biology

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Genomics vs proteomics; proteomics and the new biology  
**Primary Learning Outcome:** LO2 — Distinguish genome, transcriptome and proteome, and explain why the proteome cannot be read directly off the genome.  
**Teaching week:** 10 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Two Views of the Same Cell
================================================================================
Topic: What each field measures

  genomics:   DNA sequence and its variation; potential of the cell
  proteomics: proteins present, their amount, modification and partners;
              what the cell is actually doing

Speaker Bullets:
* The genome is the parts list; the proteome is the working machinery.
```

```
================================================================================
SLIDE 2: Side-by-Side Comparison
================================================================================
  property            genome                    proteome
  molecule            DNA (4 bases)             protein (20 aa + PTMs)
  per individual      ~constant                 varies with cell and time
  amplification       PCR                       none
  read-out            sequencing                MS, gels, antibodies
  completeness        whole genome routine      typically a few thousand proteins

Speaker Bullets:
* Deep human proteomes now reach >10,000 proteins per sample, but not all.
```

```
================================================================================
SLIDE 3: mRNA and Protein Levels Correlate Only Partly
================================================================================
Topic: Why expression profiling (Unit 4) is not proteomics

* Across genes, mRNA explains roughly 40 % of the variance in protein level
  in many steady-state studies (correlation r ~ 0.6).
* Translation rate, protein half-life and regulation explain the rest.

Speaker Bullets:
* Schwanhausser et al. (2011): protein levels in mouse cells spanned a wider
  range than mRNA levels and depended strongly on translation.
* The correlation is better for changes over time than for absolute levels
  in some systems.
```

```
================================================================================
SLIDE 4: "Proteomics and the New Biology"
================================================================================
Topic: Liebler's framing

* Old biology: reductionist, one protein at a time.
* New biology: systems-level; measure many components at once, then model.
* Proteomics supplies the protein-level data.

Speaker Bullets:
* The syllabus phrase echoes D.C. Liebler, Introduction to Proteomics:
  Tools for the New Biology (2002).
```

```
================================================================================
SLIDE 5: Branches of Proteomics
================================================================================
  expression proteomics     which proteins, how much (2D gels, LC-MS)
  structural proteomics     3D structures at scale (Lecture 24)
  functional proteomics     activity, PTMs, localisation
  interaction proteomics    complexes and networks (yeast two-hybrid, AP-MS)

Speaker Bullets:
* Each branch uses different separation and detection methods.
```

```
================================================================================
SLIDE 6: Interaction Proteomics
================================================================================
Topic: Who binds whom

* Yeast two-hybrid: interaction reconstitutes a transcription factor.
* Affinity purification + MS (AP-MS): tag a bait, pull down partners,
  identify by mass spectrometry.
* Databases: STRING, IntAct, BioGRID.

Speaker Bullets:
* Interaction maps place uncharacterised proteins in known complexes,
  a route to function (Lecture 21).
```

```
================================================================================
SLIDE 7: Integration
================================================================================
Topic: Proteogenomics

* Peptides from MS confirm gene models, start sites and new small ORFs.
* Genome variants predict variant peptides (cancer neoantigens).

Speaker Bullets:
* Proteomics can correct genome annotation: a peptide upstream of an
  annotated start shows the real start is earlier.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Genomics: static potential; proteomics: dynamic activity.
* mRNA predicts protein level only partly.
* Expression, structural, functional and interaction proteomics.

Speaker Bullets:
* Next: separating proteins by 2D-PAGE (Lecture 10).
```

---

## Detailed Comprehensive Technical Notes

### 1. Different questions

Genomics asks what an organism *can* do: which genes it has, how they vary, how they are arranged. Proteomics asks what a cell *is doing*: which proteins are present, in what amount, in which modified state and with which partners. Both are needed, because the link from gene to active protein has several regulated steps: transcription, mRNA processing and decay, translation, folding, modification, localisation and degradation.

### 2. Technical contrast

DNA has four chemically similar building blocks, can be amplified and read directly. Proteins have twenty amino acids with very different chemistry, carry hundreds of possible modifications, cannot be amplified and span a large concentration range. Proteomics therefore relies on separation (gels, chromatography) followed by mass spectrometry, and the result is usually a partial view.

### 3. mRNA–protein correlation

Large studies that measured both mRNA and protein for thousands of genes found moderate correlation of steady-state levels (Pearson r of about 0.4–0.7 depending on organism and method). In mouse fibroblasts, Schwanhäusser et al. (2011, *Nature* 473:337) found that translation rates explained much of the protein-level variation. Implications: a microarray or RNA-seq experiment (Unit 4) is a good indicator of regulation but not a direct measure of protein amount.

### 4. Branches

| Branch | Question | Main methods |
|---|---|---|
| Expression | Which proteins and how much | 2D-PAGE/DIGE, LC-MS/MS, label-free and isotope-labelled quantification |
| Structural | 3D structures | X-ray, NMR, cryo-EM; prediction (AlphaFold) |
| Functional | Activity, PTMs, localisation | Phosphoproteomics, activity-based probes, imaging |
| Interaction | Complexes and networks | Yeast two-hybrid, AP-MS, cross-linking MS |

### 5. Proteogenomics

Mass spectrometry peptides can be searched against a six-frame translation of the genome. Peptides that match unannotated regions reveal missed genes, wrong start codons and small proteins. In bacteria this has corrected many start sites, which links back to the start-codon problem of gene finders (U03_C2: GLIMMER agrees with the RefSeq start for 75 % of matched K-12 genes, Prodigal for 94 %).

---

## Worked Example: What a Correlation Coefficient Means Here

A study reports r = 0.6 between log mRNA and log protein across 3,000 genes.

**Step 1.** Variance explained = r² = 0.36, so 36 % of the protein-level variation follows mRNA level.  
**Step 2.** The other 64 % comes from translation, degradation, measurement noise and regulation.  
**Step 3.** Consequence: choosing a biomarker protein from mRNA data alone would be wrong for many genes; it must be confirmed at the protein level.

---

## Formative In-Class Checks

### Question 1
Name two steps between mRNA and active protein that can change protein level without changing mRNA level.  
**Answer:** Translation rate; protein degradation (also folding, modification, localisation).

### Question 2
Which branch of proteomics would you use to find the partners of an uncharacterised protein?  
**Answer:** Interaction proteomics, for example affinity purification–mass spectrometry or yeast two-hybrid.

### Question 3
How can proteomics improve genome annotation?  
**Answer:** Peptides mapped to the genome confirm predicted genes, reveal missed genes and correct start sites (proteogenomics).
