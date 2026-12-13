# Lecture 10 — Separation I: Two-Dimensional PAGE

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Tools of proteomics: two-dimensional PAGE  
**Primary Learning Outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.  
**Teaching week:** 10 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Two Independent Properties
================================================================================
Topic: O'Farrell, 1975

  1st dimension: isoelectric focusing (IEF) -> separates by pI
  2nd dimension: SDS-PAGE                 -> separates by mass

Speaker Bullets:
* pI and mass are nearly independent, so spreading proteins over both axes
  resolves thousands of spots on one gel.
* Patrick O'Farrell resolved about 1,100 E. coli proteins in 1975.
```

```
================================================================================
SLIDE 2: Isoelectric Point
================================================================================
Topic: The pH of zero net charge

* Acidic groups: D, E, C-terminus (and C, Y at high pH)
* Basic groups: K, R, H, N-terminus
* Below pI: net positive. Above pI: net negative.

Speaker Bullets:
* In an immobilised pH gradient (IPG strip) a protein migrates until it
  reaches the pH equal to its pI, then stops.
```

```
================================================================================
SLIDE 3: The First Dimension in Practice
================================================================================
Topic: IPG strips

* Sample in urea, thiourea, non-ionic/zwitterionic detergent (CHAPS), DTT.
* Strip ranges: pH 3-10, 4-7, 6-11; narrow ranges for higher resolution.
* High voltage (thousands of volts) for hours.

Speaker Bullets:
* Denaturants keep proteins soluble and unfolded so that only sequence
  and modifications set the pI.
```

```
================================================================================
SLIDE 4: The Second Dimension
================================================================================
Topic: SDS-PAGE

* Strip equilibrated in SDS; SDS coats proteins with negative charge
  (~1.4 g SDS per g protein), so mobility depends on size.
* Strip laid on a polyacrylamide gel; molecular-weight markers alongside.

Speaker Bullets:
* Log(mass) is roughly linear with migration distance; gels are drawn with
  a log mass axis.
```

```
================================================================================
SLIDE 5: Detection and Image Analysis
================================================================================
* Stains: Coomassie (~10-50 ng), silver (~1 ng), fluorescent (SYPRO Ruby).
* DIGE: two samples labelled with Cy3 and Cy5 (internal standard Cy2) run on
  one gel, removing gel-to-gel variation.
* Software detects spots, matches gels, quantifies volumes.

Speaker Bullets:
* Spots of interest are cut out, digested with trypsin and identified by MS
  (Lectures 12-13).
```

```
================================================================================
SLIDE 6: A Virtual 2D Gel of E. coli (U02_C1)
================================================================================
Topic: 200 random K-12 proteins, pI and mass from sequence

  on a pH 4-7, 10-200 kDa gel:   110 of 200 (55 %)
  pI above 7:                     79
  smaller than 10 kDa:            25
  GRAVY > 0.3 (likely membrane):  34

Speaker Bullets:
* pI values are bimodal: an acidic and a basic cloud, few near pH 7.5.
* Landmarks: GroEL pI 4.85, 57.3 kDa; DnaK 4.83, 69.1 kDa; CRP 8.38, 23.6 kDa.
```

```
================================================================================
SLIDE 7: Blind Spots
================================================================================
  hydrophobic membrane proteins   insoluble in IEF buffer
  very basic proteins (pI > 9)    lost on standard strips
  very small (<10 kDa) / very large (>200 kDa)
  low-abundance proteins          below stain detection

Speaker Bullets:
* Gel-free LC-MS/MS (Lecture 11) avoids most of these, which is why it
  replaced 2D-PAGE for discovery work.
* 2D gels remain useful for seeing proteoforms (PTM spot trains).
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* 2D-PAGE = IEF (pI) then SDS-PAGE (mass).
* Spots are detected, quantified and cut for MS identification.
* About half of the E. coli proteome falls on a standard pH 4-7 gel.

Speaker Bullets:
* Practical S12 computes pI/Mw in Expasy; notebook U02_C1 draws the gel.
```

---

## Detailed Comprehensive Technical Notes

### 1. Principle

Two-dimensional polyacrylamide gel electrophoresis (2D-PAGE), introduced by O'Farrell (1975) and Klose (1975), separates proteins by two independent properties. **Isoelectric focusing** in the first dimension moves each protein through a pH gradient to the point where its net charge is zero. **SDS-PAGE** in the second dimension separates by apparent molecular mass. A gel can resolve 1,000–3,000 spots.

### 2. Isoelectric point

The net charge of a protein depends on the ionisation of its side chains and termini: the carboxylates of Asp (pKa ≈ 3.9) and Glu (≈ 4.1) and the C-terminus are negative above their pKa; Lys (≈ 10.5), Arg (≈ 12.5), His (≈ 6.0) and the N-terminus are positive below theirs. The pI is the pH where positive and negative charges balance. It can be computed from sequence (Expasy Compute pI/Mw, Biopython `ProteinAnalysis`), usually within about 0.1–0.2 pH units of the observed value for unmodified proteins.

### 3. Second dimension and mass

SDS binds proteins at about 1.4 g per g and gives a near-uniform charge-to-mass ratio, so gel sieving separates by size. Apparent mass is read from markers on a log scale. Glycoproteins, very acidic or very basic proteins and some membrane proteins migrate anomalously.

### 4. Detection and quantification

| Stain | Approximate detection limit | Notes |
|---|---|---|
| Coomassie Brilliant Blue | 10–50 ng | MS-compatible, linear |
| Silver | 0.5–1 ng | sensitive, narrow linear range |
| SYPRO Ruby (fluorescent) | 1–2 ng | wide linear range, MS-compatible |

**DIGE** (difference gel electrophoresis) labels two samples and a pooled internal standard with different fluorescent CyDyes, runs them on one gel and compares spot volumes within the gel.

### 5. Results from the course data

Notebook U02_C1 computes pI and average mass for 200 random *E. coli* K-12 proteins and 12 landmark proteins:

| Landmark | pI | Mass (kDa) |
|---|---|---|
| GroEL (*groL*) | 4.85 | 57.3 |
| DnaK | 4.83 | 69.1 |
| EF-Tu (*tufA*) | 5.30 | 43.3 |
| OmpA (precursor) | 5.99 | 37.2 |
| GapA | 6.61 | 35.5 |
| CRP | 8.38 | 23.6 |
| RplL (L7/L12) | 4.60 | 12.3 |

Of the 200 random proteins, 110 (55 %) fall within pH 4–7 and 10–200 kDa; 79 have a pI above 7. L7/L12 is one of the few acidic ribosomal proteins; most others have pI above 10.

### 6. Limits and the shift to gel-free methods

Membrane proteins, basic proteins, very small and very large proteins and low-abundance proteins are under-represented. Gels are labour-intensive and hard to automate. LC-MS/MS ("shotgun proteomics", Lecture 11) identifies thousands of proteins without gels. 2D gels are still used for proteoform analysis, because a phosphorylated form appears as a separate spot shifted towards the acidic end.

---

## Worked Example: Placing Proteins on a Gel

A gel uses a pH 4–7 strip and a 10–200 kDa range. Will each protein appear?

| Protein | pI | Mass (kDa) | On gel? | Reason |
|---|---|---|---|---|
| DnaK | 4.83 | 69.1 | yes | inside both ranges |
| CRP | 8.38 | 23.6 | no | too basic |
| LacZ | 5.28 | 116.5 | yes | |
| RpoB | 5.15 | 150.6 | yes (near top) | |
| a 7-kDa basic ribosomal protein | > 10 | 7 | no | too basic and too small |

---

## Formative In-Class Checks

### Question 1
What does SDS do in the second dimension?  
**Answer:** It denatures proteins and coats them with negative charge in proportion to length, so that separation depends on mass.

### Question 2
A protein is phosphorylated at two sites. How does its spot move?  
**Answer:** Towards lower pI (more acidic); the mass change of 160 Da is too small to see on the mass axis.

### Question 3
Give two reasons why gel-free LC-MS/MS replaced 2D-PAGE for discovery proteomics.  
**Answer:** It detects membrane, basic and low-abundance proteins that gels miss, and it is automated with higher throughput.
