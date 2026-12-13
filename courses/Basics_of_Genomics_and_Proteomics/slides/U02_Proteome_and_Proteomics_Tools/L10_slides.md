---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 10: Separation I: Two-Dimensional PAGE"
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
# Lecture 10 — Separation I: Two-Dimensional PAGE
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.


---

## Slide 1: Two Independent Properties

```text
Topic: O'Farrell, 1975

  1st dimension: isoelectric focusing (IEF) -> separates by pI
  2nd dimension: SDS-PAGE                 -> separates by mass
```

**Speaker notes:**
* pI and mass are nearly independent, so spreading proteins over both axes
  resolves thousands of spots on one gel.
* Patrick O'Farrell resolved about 1,100 E. coli proteins in 1975.

<!--
* pI and mass are nearly independent, so spreading proteins over both axes
  resolves thousands of spots on one gel.
* Patrick O'Farrell resolved about 1,100 E. coli proteins in 1975.
-->


---

## Slide 2: Isoelectric Point

```text
Topic: The pH of zero net charge

* Acidic groups: D, E, C-terminus (and C, Y at high pH)
* Basic groups: K, R, H, N-terminus
* Below pI: net positive. Above pI: net negative.
```

**Speaker notes:**
* In an immobilised pH gradient (IPG strip) a protein migrates until it
  reaches the pH equal to its pI, then stops.

<!--
* In an immobilised pH gradient (IPG strip) a protein migrates until it
  reaches the pH equal to its pI, then stops.
-->


---

## Slide 3: The First Dimension in Practice

```text
Topic: IPG strips

* Sample in urea, thiourea, non-ionic/zwitterionic detergent (CHAPS), DTT.
* Strip ranges: pH 3-10, 4-7, 6-11; narrow ranges for higher resolution.
* High voltage (thousands of volts) for hours.
```

**Speaker notes:**
* Denaturants keep proteins soluble and unfolded so that only sequence
  and modifications set the pI.

<!--
* Denaturants keep proteins soluble and unfolded so that only sequence
  and modifications set the pI.
-->


---

## Slide 4: The Second Dimension

```text
Topic: SDS-PAGE

* Strip equilibrated in SDS; SDS coats proteins with negative charge
  (~1.4 g SDS per g protein), so mobility depends on size.
* Strip laid on a polyacrylamide gel; molecular-weight markers alongside.
```

**Speaker notes:**
* Log(mass) is roughly linear with migration distance; gels are drawn with
  a log mass axis.

<!--
* Log(mass) is roughly linear with migration distance; gels are drawn with
  a log mass axis.
-->


---

## Slide 5: Detection and Image Analysis

```text
* Stains: Coomassie (~10-50 ng), silver (~1 ng), fluorescent (SYPRO Ruby).
* DIGE: two samples labelled with Cy3 and Cy5 (internal standard Cy2) run on
  one gel, removing gel-to-gel variation.
* Software detects spots, matches gels, quantifies volumes.
```

**Speaker notes:**
* Spots of interest are cut out, digested with trypsin and identified by MS
  (Lectures 12-13).

<!--
* Spots of interest are cut out, digested with trypsin and identified by MS
  (Lectures 12-13).
-->


---

## Slide 6: A Virtual 2D Gel of E. coli (U02_C1)

```text
Topic: 200 random K-12 proteins, pI and mass from sequence

  on a pH 4-7, 10-200 kDa gel:   110 of 200 (55 %)
  pI above 7:                     79
  smaller than 10 kDa:            25
  GRAVY > 0.3 (likely membrane):  34
```

**Speaker notes:**
* pI values are bimodal: an acidic and a basic cloud, few near pH 7.5.
* Landmarks: GroEL pI 4.85, 57.3 kDa; DnaK 4.83, 69.1 kDa; CRP 8.38, 23.6 kDa.

<!--
* pI values are bimodal: an acidic and a basic cloud, few near pH 7.5.
* Landmarks: GroEL pI 4.85, 57.3 kDa; DnaK 4.83, 69.1 kDa; CRP 8.38, 23.6 kDa.
-->


---

## Slide 7: Blind Spots

```text
  hydrophobic membrane proteins   insoluble in IEF buffer
  very basic proteins (pI > 9)    lost on standard strips
  very small (<10 kDa) / very large (>200 kDa)
  low-abundance proteins          below stain detection
```

**Speaker notes:**
* Gel-free LC-MS/MS (Lecture 11) avoids most of these, which is why it
  replaced 2D-PAGE for discovery work.
* 2D gels remain useful for seeing proteoforms (PTM spot trains).

<!--
* Gel-free LC-MS/MS (Lecture 11) avoids most of these, which is why it
  replaced 2D-PAGE for discovery work.
* 2D gels remain useful for seeing proteoforms (PTM spot trains).
-->


---

## Slide 8: Summary

```text
* 2D-PAGE = IEF (pI) then SDS-PAGE (mass).
* Spots are detected, quantified and cut for MS identification.
* About half of the E. coli proteome falls on a standard pH 4-7 gel.
```

**Speaker notes:**
* Practical S12 computes pI/Mw in Expasy; notebook U02_C1 draws the gel.

<!--
* Practical S12 computes pI/Mw in Expasy; notebook U02_C1 draws the gel.
-->
