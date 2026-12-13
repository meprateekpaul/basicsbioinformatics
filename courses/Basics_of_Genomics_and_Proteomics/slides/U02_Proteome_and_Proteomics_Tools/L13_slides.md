---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 13: Mass Spectrometry II: Peptide Mass Fingerprinting and Tandem MS"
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
# Lecture 13 — Mass Spectrometry II: Peptide Mass Fingerprinting and Tandem MS
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.


---

## Slide 1: Peptide Mass Fingerprinting (PMF)

```text
Topic: Identify a protein from the masses of its peptides

  spot -> trypsin -> MALDI-TOF -> list of [M+H]+ -> compare with in-silico
  digests of every protein in a database -> best match
```

**Speaker notes:**
* Introduced independently by five groups in 1993 (Henzel, Pappin, Mann,
  James, Yates).
* Works because the set of peptide masses is nearly unique for each protein.

<!--
* Introduced independently by five groups in 1993 (Henzel, Pappin, Mann,
  James, Yates).
* Works because the set of peptide masses is nearly unique for each protein.
-->


---

## Slide 2: Trypsin Rules

```text
* Cleaves C-terminal to K or R, not before P.
* Peptides end in K or R: a basic C-terminus helps ionisation.
* Typical tryptic peptides: 6-20 residues, 700-3,500 Da.
```

**Speaker notes:**
* Missed cleavages happen (KK, RR, K/R near acidic residues); search engines
  allow 1-2.
* Trypsin digests itself: autolysis peaks (842.51, 1045.56, 2211.10) are
  calibrants and must be ignored as matches.

<!--
* Missed cleavages happen (KK, RR, K/R near acidic residues); search engines
  allow 1-2.
* Trypsin digests itself: autolysis peaks (842.51, 1045.56, 2211.10) are
  calibrants and must be ignored as matches.
-->


---

## Slide 3: Computing a Peptide Mass

```text
  [M+H]+ = sum(residue masses) + H2O (18.01056) + H+ (1.00728)

  VGINGFGR (GapA):
  V 99.06841 + G 57.02146 + I 113.08406 + N 114.04293 + G 57.02146
  + F 147.06841 + G 57.02146 + R 156.10111 = 800.42930
  + 18.01056 + 1.00728 = 819.4471
```

**Speaker notes:**
* Monoisotopic residue masses; computed in notebook U02_C2.

<!--
* Monoisotopic residue masses; computed in notebook U02_C2.
-->


---

## Slide 4: Matching and Scoring

```text
Topic: pmf_peaklist_demo.tsv (SYNTHETIC teaching data, 18 peaks)

  rank  gene  matched peaks  coverage
  1     gapA      12          46.8 %
  2     tatE       1          14.9 %
  3     yieP       1           9.1 %
```

**Speaker notes:**
* A large gap between rank 1 and rank 2 is what makes an identification
  credible. Mascot converts this into a probability-based MOWSE score.
* Unmatched peaks: trypsin autolysis and noise.

<!--
* A large gap between rank 1 and rank 2 is what makes an identification
  credible. Mascot converts this into a probability-based MOWSE score.
* Unmatched peaks: trypsin autolysis and noise.
-->


---

## Slide 5: Limits of PMF

```text
* Needs a nearly pure protein (one gel spot).
* Needs the protein (or a close homolog) in the database.
* Short proteins give few peptides; PTMs shift masses.
```

**Speaker notes:**
* For mixtures and for sequence confirmation we fragment peptides: MS/MS.

<!--
* For mixtures and for sequence confirmation we fragment peptides: MS/MS.
-->


---

## Slide 6: Tandem MS (MS/MS)

```text
Topic: Select one ion, break it, measure the pieces

  MS1: select precursor m/z  -> collision cell (CID/HCD) -> MS2: fragments
  peptide bonds break -> b-ions (N-terminal) and y-ions (C-terminal)
```

**Speaker notes:**
* b = sum of N-terminal residues + H+; y = sum of C-terminal residues + H2O + H+.
* Consecutive b (or y) ions differ by one residue mass: the spectrum spells
  the sequence.

<!--
* b = sum of N-terminal residues + H+; y = sum of C-terminal residues + H2O + H+.
* Consecutive b (or y) ions differ by one residue mass: the spectrum spells
  the sequence.
-->


---

## Slide 7: b/y Ladder of VGINGFGR

```text
  ion pair   b         y
  b1/y7     100.076   720.379
  b2/y6     157.097   663.357
  b3/y5     270.181   550.273
  b4/y4     384.224   436.230
  b5/y3     441.246   379.209
  b6/y2     588.314   232.140
  b7/y1     645.335   175.119
```

**Speaker notes:**
* b + y = [M+H]+ + 1.007 for every pair (here 820.454).
* b3 - b2 = 113.084: Leu or Ile (identical mass).

<!--
* b + y = [M+H]+ + 1.007 for every pair (here 820.454).
* b3 - b2 = 113.084: Leu or Ile (identical mass).
-->


---

## Slide 8: Summary

```text
* PMF: tryptic peptide masses matched to in-silico digests.
* Credibility comes from the score gap, coverage and mass accuracy.
* MS/MS gives sequence through b- and y-ion ladders.
```

**Speaker notes:**
* Practical S12: PeptideMass and Mascot PMF with the course peak list.

<!--
* Practical S12: PeptideMass and Mascot PMF with the course peak list.
-->
