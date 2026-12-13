---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 09: Genomics versus Proteomics, and Proteomics in the New Biology"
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
# Lecture 09 — Genomics versus Proteomics, and Proteomics in the New Biology
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO2 — Distinguish genome, transcriptome and proteome, and explain why the proteome cannot be read directly off the genome.


---

## Slide 1: Two Views of the Same Cell

```text
Topic: What each field measures

  genomics:   DNA sequence and its variation; potential of the cell
  proteomics: proteins present, their amount, modification and partners;
              what the cell is actually doing
```

**Speaker notes:**
* The genome is the parts list; the proteome is the working machinery.

<!--
* The genome is the parts list; the proteome is the working machinery.
-->


---

## Slide 2: Side-by-Side Comparison

```text
  property            genome                    proteome
  molecule            DNA (4 bases)             protein (20 aa + PTMs)
  per individual      ~constant                 varies with cell and time
  amplification       PCR                       none
  read-out            sequencing                MS, gels, antibodies
  completeness        whole genome routine      typically a few thousand proteins
```

**Speaker notes:**
* Deep human proteomes now reach >10,000 proteins per sample, but not all.

<!--
* Deep human proteomes now reach >10,000 proteins per sample, but not all.
-->


---

## Slide 3: mRNA and Protein Levels Correlate Only Partly

```text
Topic: Why expression profiling (Unit 4) is not proteomics

* Across genes, mRNA explains roughly 40 % of the variance in protein level
  in many steady-state studies (correlation r ~ 0.6).
* Translation rate, protein half-life and regulation explain the rest.
```

**Speaker notes:**
* Schwanhausser et al. (2011): protein levels in mouse cells spanned a wider
  range than mRNA levels and depended strongly on translation.
* The correlation is better for changes over time than for absolute levels
  in some systems.

<!--
* Schwanhausser et al. (2011): protein levels in mouse cells spanned a wider
  range than mRNA levels and depended strongly on translation.
* The correlation is better for changes over time than for absolute levels
  in some systems.
-->


---

## Slide 4: "Proteomics and the New Biology"

```text
Topic: Liebler's framing

* Old biology: reductionist, one protein at a time.
* New biology: systems-level; measure many components at once, then model.
* Proteomics supplies the protein-level data.
```

**Speaker notes:**
* The syllabus phrase echoes D.C. Liebler, Introduction to Proteomics:
  Tools for the New Biology (2002).

<!--
* The syllabus phrase echoes D.C. Liebler, Introduction to Proteomics:
  Tools for the New Biology (2002).
-->


---

## Slide 5: Branches of Proteomics

```text
  expression proteomics     which proteins, how much (2D gels, LC-MS)
  structural proteomics     3D structures at scale (Lecture 24)
  functional proteomics     activity, PTMs, localisation
  interaction proteomics    complexes and networks (yeast two-hybrid, AP-MS)
```

**Speaker notes:**
* Each branch uses different separation and detection methods.

<!--
* Each branch uses different separation and detection methods.
-->


---

## Slide 6: Interaction Proteomics

```text
Topic: Who binds whom

* Yeast two-hybrid: interaction reconstitutes a transcription factor.
* Affinity purification + MS (AP-MS): tag a bait, pull down partners,
  identify by mass spectrometry.
* Databases: STRING, IntAct, BioGRID.
```

**Speaker notes:**
* Interaction maps place uncharacterised proteins in known complexes,
  a route to function (Lecture 21).

<!--
* Interaction maps place uncharacterised proteins in known complexes,
  a route to function (Lecture 21).
-->


---

## Slide 7: Integration

```text
Topic: Proteogenomics

* Peptides from MS confirm gene models, start sites and new small ORFs.
* Genome variants predict variant peptides (cancer neoantigens).
```

**Speaker notes:**
* Proteomics can correct genome annotation: a peptide upstream of an
  annotated start shows the real start is earlier.

<!--
* Proteomics can correct genome annotation: a peptide upstream of an
  annotated start shows the real start is earlier.
-->


---

## Slide 8: Summary

```text
* Genomics: static potential; proteomics: dynamic activity.
* mRNA predicts protein level only partly.
* Expression, structural, functional and interaction proteomics.
```

**Speaker notes:**
* Next: separating proteins by 2D-PAGE (Lecture 10).

<!--
* Next: separating proteins by 2D-PAGE (Lecture 10).
-->
