# Lecture 14 — From Spectra to Proteins: Search Engines, Repositories and Applications

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Proteomics and the new biology; tools of proteomics  
**Primary Learning Outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.  
**Teaching week:** 12 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: The Identification Problem at Scale
================================================================================
Topic: One LC-MS/MS run = tens of thousands of MS/MS spectra

* For each spectrum: which peptide produced it?
* Then: which proteins do the identified peptides come from?

Speaker Bullets:
* Manual reading of spectra is impossible at this scale; search engines
  compare each spectrum with predicted spectra of database peptides.
```

```
================================================================================
SLIDE 2: Database Search Engines
================================================================================
  SEQUEST (Eng & Yates, 1994)   cross-correlation of observed vs predicted spectrum
  Mascot (Perkins et al., 1999) probability-based scoring (extends MOWSE)
  X!Tandem, MS-GF+, Andromeda (MaxQuant), Comet - free/open tools

Speaker Bullets:
* Inputs: spectra, protein FASTA, enzyme, missed cleavages, fixed and
  variable modifications, precursor and fragment mass tolerances.
```

```
================================================================================
SLIDE 3: How a Search Works
================================================================================
  1. digest database in silico
  2. keep peptides whose mass matches the precursor (+/- tolerance)
  3. predict b/y ions for each candidate
  4. score observed vs predicted; best = peptide-spectrum match (PSM)

Speaker Bullets:
* Variable modifications multiply the number of candidates, slowing the
  search and increasing chance matches.
```

```
================================================================================
SLIDE 4: False Discovery Rate in One Slide
================================================================================
Topic: The target-decoy strategy

* Search a database of real (target) plus reversed (decoy) sequences.
* Decoy hits estimate random hits: FDR ~ decoys / targets above a score.
* Report PSMs and proteins at 1 % FDR.

Speaker Bullets:
* The same FDR idea controls multiple testing in expression analysis
  (Benjamini-Hochberg, Unit 4).
```

```
================================================================================
SLIDE 5: Protein Inference
================================================================================
* Peptides map to proteins, but shared peptides map to several.
* Report protein groups; prefer proteins with unique peptides.
* "Two-peptide rule" was a traditional safeguard.

Speaker Bullets:
* Isoforms and paralogs share many peptides, so a peptide list does not
  always tell which isoform was present.
```

```
================================================================================
SLIDE 6: Repositories and Knowledge Bases
================================================================================
  PRIDE (EBI)           raw and processed MS data; ProteomeXchange member
  ProteomeXchange       consortium; PXD accessions for datasets
  PeptideAtlas          reprocessed peptides by organism
  UniProt proteomes     reference sequence sets for searching

Speaker Bullets:
* Journals require deposition of proteomics data with a PXD identifier.
```

```
================================================================================
SLIDE 7: Applications
================================================================================
* Biomarker discovery (plasma, urine): candidates then targeted assays.
* PTM mapping: phosphoproteomics of signalling pathways.
* Microbial identification: MALDI-TOF biotyping in clinical labs.
* Interaction maps (AP-MS), proteogenomics, structural MS.

Speaker Bullets:
* MALDI-TOF identification of bacteria from colonies is routine in hospital
  microbiology: spectra of abundant ribosomal proteins are matched to a
  reference library.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Search engines match MS/MS spectra to database peptides (PSMs).
* Target-decoy FDR controls false identifications.
* PRIDE/ProteomeXchange store the data; applications range from
  diagnostics to signalling.

Speaker Bullets:
* Quiz 4 (Unit 2) next week. Notebook U02_Q is a self-test.
```

---

## Detailed Comprehensive Technical Notes

### 1. Peptide-spectrum matching

For each MS/MS spectrum, the search engine considers database peptides whose theoretical mass equals the measured precursor mass within the tolerance (for example ±10 ppm on an Orbitrap). It predicts the fragment ions of each candidate and scores the agreement with the observed peaks. SEQUEST computes a cross-correlation (XCorr); Mascot computes the probability that the number of matched fragments arose by chance and reports an ion score. The best-scoring candidate is the peptide-spectrum match (PSM).

### 2. Search parameters

| Parameter | Typical setting |
|---|---|
| Enzyme | trypsin, up to 2 missed cleavages |
| Fixed modification | carbamidomethyl C (+57.021) |
| Variable modifications | oxidation M (+15.995), phospho STY (+79.966), N-terminal acetylation (+42.011) |
| Precursor tolerance | 5–20 ppm (high-resolution), 0.1–0.5 Da (MALDI-TOF PMF) |
| Fragment tolerance | 0.02 Da (Orbitrap HCD), 0.5 Da (ion trap) |
| Database | UniProt reference proteome of the organism plus contaminants |

### 3. False discovery rate

The **target-decoy** approach (Elias and Gygi 2007) searches a concatenated database of real and reversed (or shuffled) sequences. Since no true peptide comes from the decoy part, decoy hits estimate the number of false target hits at any score threshold. FDR ≈ (decoy hits)/(target hits). Results are filtered at 1 % FDR for PSMs, peptides and proteins.

### 4. Protein inference

Many peptides are shared between isoforms, paralogs or orthologs from contaminating species. Software reports **protein groups**: sets of proteins that cannot be distinguished by the observed peptides. Proteins identified only by shared peptides are the least certain.

### 5. Data repositories

**ProteomeXchange** coordinates submission to PRIDE (EMBL-EBI), MassIVE, jPOST and others; each dataset receives a PXD accession. **PeptideAtlas** reprocesses public data with a uniform pipeline and records which peptides have been observed for each protein. UniProt reference proteomes provide the FASTA files for searches.

### 6. Applications

- **Biomarkers.** Discovery in plasma is limited by dynamic range; candidates are verified by targeted MS (selected reaction monitoring on triple quadrupoles) or immunoassays.
- **Post-translational modifications.** Enrichment (TiO₂ for phosphopeptides, antibodies for acetyl-lysine or diGly ubiquitin remnants) followed by LC-MS/MS maps thousands of sites.
- **Clinical microbiology.** MALDI-TOF biotyping compares the 2–20 kDa protein profile of a colony against reference spectra; it identifies bacteria in minutes.
- **Proteogenomics.** Confirms genes and corrects annotation (Lecture 9).

---

## Worked Example: Estimating FDR

A search of 20,000 spectra against a target + decoy database gives, above score 30, 9,800 target PSMs and 98 decoy PSMs.

**Step 1.** FDR ≈ 98 / 9,800 = 0.01 = 1 %.  
**Step 2.** Expected false target PSMs among the 9,800 ≈ 98.  
**Step 3.** If the threshold is lowered to 25 and the counts become 11,000 targets and 330 decoys, FDR = 3 %: more identifications but a lower-quality list. Choose the threshold that gives 1 %.

---

## Formative In-Class Checks

### Question 1
What is a decoy database and why is it searched?  
**Answer:** Reversed or shuffled protein sequences that cannot be in the sample; matches to them estimate the rate of random matches, giving the false discovery rate.

### Question 2
Why might a peptide not tell you which of two isoforms was present?  
**Answer:** The peptide may come from a region the isoforms share; only peptides from isoform-specific regions (such as alternative exons) distinguish them.

### Question 3
Name the repository consortium that issues PXD accession numbers.  
**Answer:** ProteomeXchange (with PRIDE as a member repository).
