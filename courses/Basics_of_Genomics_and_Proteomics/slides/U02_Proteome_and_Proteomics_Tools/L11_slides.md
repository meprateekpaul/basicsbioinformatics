---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 11: Separation II: Liquid Chromatography and Gel-Free Proteomics"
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
# Lecture 11 — Separation II: Liquid Chromatography and Gel-Free Proteomics
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.


---

## Slide 1: Chromatography in One Sentence

```text
Topic: Separation by partition between two phases

* A mobile phase carries the sample through a column packed with a
  stationary phase; molecules that interact more are retained longer.
* Output: a chromatogram (signal vs retention time).
```

**Speaker notes:**
* HPLC uses small particles (2-5 um) and high pressure; nanoLC uses 75-um
  columns at ~300 nL/min for proteomics.

<!--
* HPLC uses small particles (2-5 um) and high pressure; nanoLC uses 75-um
  columns at ~300 nL/min for proteomics.
-->


---

## Slide 2: Reversed-Phase (RP) Chromatography

```text
Topic: The workhorse for peptides

  stationary phase: C18 alkyl chains (hydrophobic)
  mobile phase: water -> acetonitrile gradient, 0.1 % formic acid
  elution order: hydrophilic peptides first, hydrophobic last
```

**Speaker notes:**
* RP solvents are volatile and compatible with electrospray (Lecture 12).
* A 90-minute gradient separates tens of thousands of peptides.

<!--
* RP solvents are volatile and compatible with electrospray (Lecture 12).
* A 90-minute gradient separates tens of thousands of peptides.
-->


---

## Slide 3: Ion-Exchange Chromatography

```text
Topic: Separation by charge

* Strong cation exchange (SCX): peptides bind by positive charges at low pH,
  elute with increasing salt or pH.
* Orthogonal to RP: separates by a different property.
```

**Speaker notes:**
* Combining two orthogonal separations multiplies resolving power,
  the same logic as 2D-PAGE.

<!--
* Combining two orthogonal separations multiplies resolving power,
  the same logic as 2D-PAGE.
-->


---

## Slide 4: Multidimensional LC and MudPIT

```text
Topic: "Tandem" liquid chromatography

  SCX column -> salt step 1 -> RP gradient -> MS
             -> salt step 2 -> RP gradient -> MS ... (10-15 steps)
```

**Speaker notes:**
* MudPIT (Multidimensional Protein Identification Technology), Washburn,
  Wolters and Yates (2001): ~1,500 yeast proteins in one experiment.
* The syllabus "tandem liquid chromatography" is taught as this coupling.

<!--
* MudPIT (Multidimensional Protein Identification Technology), Washburn,
  Wolters and Yates (2001): ~1,500 yeast proteins in one experiment.
* The syllabus "tandem liquid chromatography" is taught as this coupling.
-->


---

## Slide 5: Gel-Based versus Gel-Free Workflows

```text
  gel-based:  proteins -> 2D gel -> cut spot -> digest -> MALDI-TOF (PMF)
  gel-free:   proteins -> digest all -> LC -> ESI-MS/MS -> database search
```

**Speaker notes:**
* Gel-free = "shotgun" or "bottom-up" proteomics: identify proteins from
  their peptides.
* Top-down proteomics measures intact proteins instead.

<!--
* Gel-free = "shotgun" or "bottom-up" proteomics: identify proteins from
  their peptides.
* Top-down proteomics measures intact proteins instead.
-->


---

## Slide 6: Other Separations

```text
* Size-exclusion: separates by size; used for complexes and desalting.
* Affinity: antibodies, lectins (glycoproteins), TiO2/IMAC (phosphopeptides).
* High-pH RP as a first dimension (now common instead of SCX).
```

**Speaker notes:**
* Enrichment of modified peptides is essential: phosphopeptides are a small
  fraction of all peptides.

<!--
* Enrichment of modified peptides is essential: phosphopeptides are a small
  fraction of all peptides.
-->


---

## Slide 7: LC Coupled to MS

```text
Topic: What the computer receives

  retention time x m/z x intensity, plus MS/MS spectra
  -> each peptide appears as a peak over ~10-30 s of elution
```

**Speaker notes:**
* Retention time is predictable from sequence, which helps confirm
  identifications.
* Quantification: peak area (label-free) or isotope labels (SILAC, TMT).

<!--
* Retention time is predictable from sequence, which helps confirm
  identifications.
* Quantification: peak area (label-free) or isotope labels (SILAC, TMT).
-->


---

## Slide 8: Summary

```text
* RP-LC separates peptides by hydrophobicity; SCX by charge.
* Multidimensional LC (MudPIT) + MS/MS = gel-free shotgun proteomics.
* Gel-free methods reach proteins 2D gels miss.
```

**Speaker notes:**
* Next: how the mass spectrometer measures what comes off the column.

<!--
* Next: how the mass spectrometer measures what comes off the column.
-->
