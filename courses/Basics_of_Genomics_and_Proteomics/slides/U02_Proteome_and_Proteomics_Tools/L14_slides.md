---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 14: From Spectra to Proteins: Search Engines, Repositories and Applications"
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
# Lecture 14 — From Spectra to Proteins: Search Engines, Repositories and Applications
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.


---

## Slide 1: The Identification Problem at Scale

```text
Topic: One LC-MS/MS run = tens of thousands of MS/MS spectra

* For each spectrum: which peptide produced it?
* Then: which proteins do the identified peptides come from?
```

**Speaker notes:**
* Manual reading of spectra is impossible at this scale; search engines
  compare each spectrum with predicted spectra of database peptides.

<!--
* Manual reading of spectra is impossible at this scale; search engines
  compare each spectrum with predicted spectra of database peptides.
-->


---

## Slide 2: Database Search Engines

```text
  SEQUEST (Eng & Yates, 1994)   cross-correlation of observed vs predicted spectrum
  Mascot (Perkins et al., 1999) probability-based scoring (extends MOWSE)
  X!Tandem, MS-GF+, Andromeda (MaxQuant), Comet - free/open tools
```

**Speaker notes:**
* Inputs: spectra, protein FASTA, enzyme, missed cleavages, fixed and
  variable modifications, precursor and fragment mass tolerances.

<!--
* Inputs: spectra, protein FASTA, enzyme, missed cleavages, fixed and
  variable modifications, precursor and fragment mass tolerances.
-->


---

## Slide 3: How a Search Works

```text
  1. digest database in silico
  2. keep peptides whose mass matches the precursor (+/- tolerance)
  3. predict b/y ions for each candidate
  4. score observed vs predicted; best = peptide-spectrum match (PSM)
```

**Speaker notes:**
* Variable modifications multiply the number of candidates, slowing the
  search and increasing chance matches.

<!--
* Variable modifications multiply the number of candidates, slowing the
  search and increasing chance matches.
-->


---

## Slide 4: False Discovery Rate in One Slide

```text
Topic: The target-decoy strategy

* Search a database of real (target) plus reversed (decoy) sequences.
* Decoy hits estimate random hits: FDR ~ decoys / targets above a score.
* Report PSMs and proteins at 1 % FDR.
```

**Speaker notes:**
* The same FDR idea controls multiple testing in expression analysis
  (Benjamini-Hochberg, Unit 4).

<!--
* The same FDR idea controls multiple testing in expression analysis
  (Benjamini-Hochberg, Unit 4).
-->


---

## Slide 5: Protein Inference

```text
* Peptides map to proteins, but shared peptides map to several.
* Report protein groups; prefer proteins with unique peptides.
* "Two-peptide rule" was a traditional safeguard.
```

**Speaker notes:**
* Isoforms and paralogs share many peptides, so a peptide list does not
  always tell which isoform was present.

<!--
* Isoforms and paralogs share many peptides, so a peptide list does not
  always tell which isoform was present.
-->


---

## Slide 6: Repositories and Knowledge Bases

```text
  PRIDE (EBI)           raw and processed MS data; ProteomeXchange member
  ProteomeXchange       consortium; PXD accessions for datasets
  PeptideAtlas          reprocessed peptides by organism
  UniProt proteomes     reference sequence sets for searching
```

**Speaker notes:**
* Journals require deposition of proteomics data with a PXD identifier.

<!--
* Journals require deposition of proteomics data with a PXD identifier.
-->


---

## Slide 7: Applications

```text
* Biomarker discovery (plasma, urine): candidates then targeted assays.
* PTM mapping: phosphoproteomics of signalling pathways.
* Microbial identification: MALDI-TOF biotyping in clinical labs.
* Interaction maps (AP-MS), proteogenomics, structural MS.
```

**Speaker notes:**
* MALDI-TOF identification of bacteria from colonies is routine in hospital
  microbiology: spectra of abundant ribosomal proteins are matched to a
  reference library.

<!--
* MALDI-TOF identification of bacteria from colonies is routine in hospital
  microbiology: spectra of abundant ribosomal proteins are matched to a
  reference library.
-->


---

## Slide 8: Summary

```text
* Search engines match MS/MS spectra to database peptides (PSMs).
* Target-decoy FDR controls false identifications.
* PRIDE/ProteomeXchange store the data; applications range from
  diagnostics to signalling.
```

**Speaker notes:**
* Quiz 4 (Unit 2) next week. Notebook U02_Q is a self-test.

<!--
* Quiz 4 (Unit 2) next week. Notebook U02_Q is a self-test.
-->
