# Lecture 13 — Mass Spectrometry II: Peptide Mass Fingerprinting and Tandem MS

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Tools of proteomics: types of mass spectrometers (applied)  
**Primary Learning Outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.  
**Teaching week:** 12 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Peptide Mass Fingerprinting (PMF)
================================================================================
Topic: Identify a protein from the masses of its peptides

  spot -> trypsin -> MALDI-TOF -> list of [M+H]+ -> compare with in-silico
  digests of every protein in a database -> best match

Speaker Bullets:
* Introduced independently by five groups in 1993 (Henzel, Pappin, Mann,
  James, Yates).
* Works because the set of peptide masses is nearly unique for each protein.
```

```
================================================================================
SLIDE 2: Trypsin Rules
================================================================================
* Cleaves C-terminal to K or R, not before P.
* Peptides end in K or R: a basic C-terminus helps ionisation.
* Typical tryptic peptides: 6-20 residues, 700-3,500 Da.

Speaker Bullets:
* Missed cleavages happen (KK, RR, K/R near acidic residues); search engines
  allow 1-2.
* Trypsin digests itself: autolysis peaks (842.51, 1045.56, 2211.10) are
  calibrants and must be ignored as matches.
```

```
================================================================================
SLIDE 3: Computing a Peptide Mass
================================================================================
  [M+H]+ = sum(residue masses) + H2O (18.01056) + H+ (1.00728)

  VGINGFGR (GapA):
  V 99.06841 + G 57.02146 + I 113.08406 + N 114.04293 + G 57.02146
  + F 147.06841 + G 57.02146 + R 156.10111 = 800.42930
  + 18.01056 + 1.00728 = 819.4471

Speaker Bullets:
* Monoisotopic residue masses; computed in notebook U02_C2.
```

```
================================================================================
SLIDE 4: Matching and Scoring
================================================================================
Topic: pmf_peaklist_demo.tsv (SYNTHETIC teaching data, 18 peaks)

  rank  gene  matched peaks  coverage
  1     gapA      12          46.8 %
  2     tatE       1          14.9 %
  3     yieP       1           9.1 %

Speaker Bullets:
* A large gap between rank 1 and rank 2 is what makes an identification
  credible. Mascot converts this into a probability-based MOWSE score.
* Unmatched peaks: trypsin autolysis and noise.
```

```
================================================================================
SLIDE 5: Limits of PMF
================================================================================
* Needs a nearly pure protein (one gel spot).
* Needs the protein (or a close homolog) in the database.
* Short proteins give few peptides; PTMs shift masses.

Speaker Bullets:
* For mixtures and for sequence confirmation we fragment peptides: MS/MS.
```

```
================================================================================
SLIDE 6: Tandem MS (MS/MS)
================================================================================
Topic: Select one ion, break it, measure the pieces

  MS1: select precursor m/z  -> collision cell (CID/HCD) -> MS2: fragments
  peptide bonds break -> b-ions (N-terminal) and y-ions (C-terminal)

Speaker Bullets:
* b = sum of N-terminal residues + H+; y = sum of C-terminal residues + H2O + H+.
* Consecutive b (or y) ions differ by one residue mass: the spectrum spells
  the sequence.
```

```
================================================================================
SLIDE 7: b/y Ladder of VGINGFGR
================================================================================
  ion pair   b         y
  b1/y7     100.076   720.379
  b2/y6     157.097   663.357
  b3/y5     270.181   550.273
  b4/y4     384.224   436.230
  b5/y3     441.246   379.209
  b6/y2     588.314   232.140
  b7/y1     645.335   175.119

Speaker Bullets:
* b + y = [M+H]+ + 1.007 for every pair (here 820.454).
* b3 - b2 = 113.084: Leu or Ile (identical mass).
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* PMF: tryptic peptide masses matched to in-silico digests.
* Credibility comes from the score gap, coverage and mass accuracy.
* MS/MS gives sequence through b- and y-ion ladders.

Speaker Bullets:
* Practical S12: PeptideMass and Mascot PMF with the course peak list.
```

---

## Detailed Comprehensive Technical Notes

### 1. The PMF workflow

1. Excise a spot from a 2D gel (or a band from a 1D gel), destain, reduce and alkylate cysteines (iodoacetamide adds 57.021 Da to each Cys as carbamidomethyl).
2. Digest in the gel with trypsin; extract peptides.
3. Spot with CHCA matrix and acquire a MALDI-TOF spectrum; pick monoisotopic peaks.
4. Search the peak list against a protein database: for each protein, compute the theoretical tryptic peptides and count how many observed masses match within the tolerance.
5. Score the matches and judge significance.

### 2. Mass calculation

The monoisotopic mass of a peptide is the sum of the monoisotopic residue masses plus one water (18.01056 Da). The singly protonated ion adds a proton (1.00728 Da). For VGINGFGR (residues 5–12 of GapA, released by cleavage after Lys-4 of MTIK) the [M+H]⁺ is 819.4471 (U02_C2 output).

### 3. Scoring

Counting matches favours long proteins, which have many peptides and match random peaks more often. The **MOWSE** score (Pappin et al. 1993) weights each match by how often peptides of that mass occur in proteins of that size in the database. Mascot reports −10 log₁₀(P), where P is the probability that the match is random; scores above a threshold (about 50–70 for Swiss-Prot searches, depending on database size and taxonomy filter) are significant at p < 0.05.

### 4. The course peak lists

`data/proteomics/` holds three **synthetic** peak lists made by `data/build_data.py` from in-silico digests of real *E. coli* K-12 proteins, with ±0.03 Da jitter, three trypsin autolysis peaks and three random noise peaks. They have known answers for teaching and are labelled as synthetic in every file. In U02_C2 the demo list matches GapA with 12 peaks and 46.8 % coverage, while the next protein matches 1 peak. U02_P asks students to identify two unknowns.

### 5. Tandem mass spectrometry

In MS/MS a precursor ion is isolated and fragmented by collision with gas (CID, HCD) or by electron transfer (ETD). Cleavage of peptide bonds gives b-ions (N-terminal fragments, charge retained on the N-terminal piece) and y-ions (C-terminal fragments). Mass differences within each series identify residues; Leu and Ile (both 113.084 Da) cannot be distinguished, and Gln (128.059) and Lys (128.095) differ by only 0.036 Da. Phosphorylation adds 79.966 Da to the fragment containing the modified residue, which localises the site.

### 6. From one spot to proteome scale

PMF identifies one purified protein at a time. In LC-MS/MS thousands of precursors are fragmented automatically (data-dependent acquisition) and each spectrum is searched separately (Lecture 14).

---

## Worked Example: Is the Identification Convincing?

A PMF search (±0.1 Da) gives: rank 1, GapA, 12 matched of 18 peaks, coverage 46.8 %; rank 2, 1 match.

**Step 1.** Remove known contaminants: three peaks are trypsin autolysis masses.  
**Step 2.** 12 of the remaining 15 peaks match GapA; 3 are unexplained (noise).  
**Step 3.** The gap of 11 matches to the runner-up and coverage near half the sequence make the identification convincing.  
**Step 4.** Repeat at ±1.0 Da: the gap shrinks because random peptides now match (U02_C2 "Try it").

---

## Formative In-Class Checks

### Question 1
Compute the [M+H]⁺ of the dipeptide GK. (G = 57.02146, K = 128.09496)  
**Answer:** 57.02146 + 128.09496 + 18.01056 + 1.00728 = 204.1343.

### Question 2
Why does PMF fail on a mixture of ten proteins?  
**Answer:** The peaks come from many proteins, so no single protein explains a large share and the scoring loses its contrast; MS/MS of individual peptides is needed.

### Question 3
In a b-ion series, b5 = 441.246 and b6 = 588.314. Which residue is at position 6?  
**Answer:** 588.314 − 441.246 = 147.068 Da = phenylalanine.
