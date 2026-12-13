# Lecture 11 — Separation II: Liquid Chromatography and Gel-Free Proteomics

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Tools of proteomics: tandem liquid chromatography  
**Primary Learning Outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.  
**Teaching week:** 11 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Chromatography in One Sentence
================================================================================
Topic: Separation by partition between two phases

* A mobile phase carries the sample through a column packed with a
  stationary phase; molecules that interact more are retained longer.
* Output: a chromatogram (signal vs retention time).

Speaker Bullets:
* HPLC uses small particles (2-5 um) and high pressure; nanoLC uses 75-um
  columns at ~300 nL/min for proteomics.
```

```
================================================================================
SLIDE 2: Reversed-Phase (RP) Chromatography
================================================================================
Topic: The workhorse for peptides

  stationary phase: C18 alkyl chains (hydrophobic)
  mobile phase: water -> acetonitrile gradient, 0.1 % formic acid
  elution order: hydrophilic peptides first, hydrophobic last

Speaker Bullets:
* RP solvents are volatile and compatible with electrospray (Lecture 12).
* A 90-minute gradient separates tens of thousands of peptides.
```

```
================================================================================
SLIDE 3: Ion-Exchange Chromatography
================================================================================
Topic: Separation by charge

* Strong cation exchange (SCX): peptides bind by positive charges at low pH,
  elute with increasing salt or pH.
* Orthogonal to RP: separates by a different property.

Speaker Bullets:
* Combining two orthogonal separations multiplies resolving power,
  the same logic as 2D-PAGE.
```

```
================================================================================
SLIDE 4: Multidimensional LC and MudPIT
================================================================================
Topic: "Tandem" liquid chromatography

  SCX column -> salt step 1 -> RP gradient -> MS
             -> salt step 2 -> RP gradient -> MS ... (10-15 steps)

Speaker Bullets:
* MudPIT (Multidimensional Protein Identification Technology), Washburn,
  Wolters and Yates (2001): ~1,500 yeast proteins in one experiment.
* The syllabus "tandem liquid chromatography" is taught as this coupling.
```

```
================================================================================
SLIDE 5: Gel-Based versus Gel-Free Workflows
================================================================================
  gel-based:  proteins -> 2D gel -> cut spot -> digest -> MALDI-TOF (PMF)
  gel-free:   proteins -> digest all -> LC -> ESI-MS/MS -> database search

Speaker Bullets:
* Gel-free = "shotgun" or "bottom-up" proteomics: identify proteins from
  their peptides.
* Top-down proteomics measures intact proteins instead.
```

```
================================================================================
SLIDE 6: Other Separations
================================================================================
* Size-exclusion: separates by size; used for complexes and desalting.
* Affinity: antibodies, lectins (glycoproteins), TiO2/IMAC (phosphopeptides).
* High-pH RP as a first dimension (now common instead of SCX).

Speaker Bullets:
* Enrichment of modified peptides is essential: phosphopeptides are a small
  fraction of all peptides.
```

```
================================================================================
SLIDE 7: LC Coupled to MS
================================================================================
Topic: What the computer receives

  retention time x m/z x intensity, plus MS/MS spectra
  -> each peptide appears as a peak over ~10-30 s of elution

Speaker Bullets:
* Retention time is predictable from sequence, which helps confirm
  identifications.
* Quantification: peak area (label-free) or isotope labels (SILAC, TMT).
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* RP-LC separates peptides by hydrophobicity; SCX by charge.
* Multidimensional LC (MudPIT) + MS/MS = gel-free shotgun proteomics.
* Gel-free methods reach proteins 2D gels miss.

Speaker Bullets:
* Next: how the mass spectrometer measures what comes off the column.
```

---

## Detailed Comprehensive Technical Notes

### 1. Principles

In liquid chromatography, analytes partition between a liquid mobile phase and a solid stationary phase. Retention depends on the strength of interaction. High-performance LC (HPLC) uses small particles and high pressure for sharp peaks; ultra-high-pressure systems (UHPLC) use particles below 2 µm. Proteomics uses nano-flow LC (column internal diameter about 75 µm, flow about 300 nL/min) because low flow improves electrospray ionisation efficiency.

### 2. Reversed-phase LC

The stationary phase carries C18 chains; peptides bind by hydrophobic interaction in aqueous solvent and are eluted by increasing the organic solvent (acetonitrile). Formic acid (0.1 %) keeps peptides protonated for positive-mode electrospray. Peptide retention correlates with the hydrophobicity of its residues; predictors (SSRCalc and machine-learning models) estimate retention time from sequence.

### 3. Ion exchange

Strong cation exchange binds peptides through basic residues and the N-terminus at low pH. Tryptic peptides usually carry a +2 charge at pH 3 (N-terminus and C-terminal K/R), and peptides are eluted in salt steps. Because SCX and RP separate by different properties (charge and hydrophobicity), they are **orthogonal**.

### 4. Multidimensional LC: MudPIT

Washburn, Wolters and Yates (2001, *Nat Biotechnol* 19:242) packed SCX and RP materials in one capillary in front of the mass spectrometer. Salt steps released a subset of peptides from SCX onto the RP phase, and each subset was separated by an RP gradient into the MS. They identified about 1,484 yeast proteins, including membrane and low-abundance proteins rarely seen on gels. In this course "tandem liquid chromatography" in the syllabus is taught as this coupling of two LC dimensions, followed by tandem MS.

### 5. Workflows compared

| Step | Gel-based | Gel-free (bottom-up) |
|---|---|---|
| Separation unit | intact proteins | peptides |
| Separation | 2D-PAGE | 1D or 2D LC |
| Identification | PMF on single spots (MALDI-TOF) | MS/MS of each peptide (ESI) |
| Throughput | tens to hundreds of proteins | thousands of proteins per run |
| Membrane proteins | poor | good |
| Proteoform view | good (spots) | limited (peptides lose the link) |

### 6. Quantification

Label-free quantification compares peptide peak areas between runs. Metabolic labelling (SILAC: heavy Arg/Lys in culture) and chemical tags (iTRAQ, TMT) allow several samples to be mixed and measured together.

---

## Worked Example: Choosing a Separation

**Task:** you want to measure phosphorylation of membrane receptor proteins in two conditions.

**Step 1.** 2D gels are unsuitable: membrane proteins are poorly soluble in IEF buffers.  
**Step 2.** Digest all proteins with trypsin; enrich phosphopeptides with TiO₂ or IMAC (they are a small fraction of all peptides).  
**Step 3.** Separate by high-pH RP (first dimension) then low-pH nanoLC RP (second dimension) into ESI-MS/MS.  
**Step 4.** Quantify with label-free areas or TMT labels; locate phosphosites from MS/MS fragments (Lecture 13).

---

## Formative In-Class Checks

### Question 1
In reversed-phase LC, which peptide elutes later: one rich in Leu, Phe and Trp, or one rich in Asp, Glu and Ser?  
**Answer:** The Leu/Phe/Trp-rich peptide, because it is more hydrophobic.

### Question 2
What does "orthogonal" mean for two separation methods, and why does it matter?  
**Answer:** They separate by unrelated properties (for example charge and hydrophobicity), so combining them spreads molecules over two independent dimensions and increases resolution.

### Question 3
What was new about MudPIT?  
**Answer:** It coupled SCX and RP chromatography online with tandem MS, identifying over a thousand yeast proteins in one gel-free experiment.
