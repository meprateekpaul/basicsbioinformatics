# Lecture 26 — RNA Secondary Structure and the Nussinov Algorithm

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 5:** RNA Structure Analysis
**Syllabus Topic:** Secondary structure prediction
**Primary Learning Outcome:** LO6 — Predict RNA secondary structure with the Nussinov algorithm and score predictions.
**Textbook:** Durbin et al. (1998) §10.1–10.2
**Notebook / Practical:** U05_C1_Nussinov_Algorithm · S13 RNA secondary structure

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: RNA folds on itself
================================================================================
  base pairs: G-C, A-U (Watson-Crick), G-U (wobble)
  elements: stems (helices), hairpin loops, bulges, interior loops, multiloops

Speaker Bullets:
* Function follows structure: tRNA, rRNA, riboswitches, miRNA precursors.
* Secondary structure = the set of base pairs, ignoring 3-D arrangement.
```

```
================================================================================
SLIDE 2: Yeast tRNA-Phe (PDB 1EHZ), 76 nt
================================================================================
  GCGGAUUUAGCUCAGUUGGGAGAGCGCCAGACUGAAGAUCUGGAGGUCCUGUGUUCGAUCCACAGAAUUCGCACCA
  (((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))))....

  21 pairs: acceptor 7, D arm 4, anticodon arm 5, T arm 5
  pair types: GC 6, CG 6, UA 5, AU 3, GU 1

Speaker Bullets:
* Reference derived from the crystal coordinates (base-pair geometry), agrees
  with Rfam's consensus and with RNAfold's MFE.
```

```
================================================================================
SLIDE 3: Dot-bracket and pseudoknots
================================================================================
Speaker Bullets:
* Nested pairs only: no i < k < j < l with pairs (i,j) and (k,l).
* Pseudoknots and tertiary pairs (e.g. G19-C56 in tRNA) are excluded:
  this is what makes O(n^3) DP possible.
```

```
================================================================================
SLIDE 4: Nussinov: maximise base pairs
================================================================================
  N(i,j) = max { N(i+1,j),  N(i,j-1),  N(i+1,j-1) + delta(i,j),
                 max_{i<k<j} N(i,k) + N(k+1,j) }
  minimum hairpin loop 3;  N(i,j) = 0 if j - i < 4

Speaker Bullets:
* i unpaired; j unpaired; i pairs with j; or bifurcation.
* O(n^3) time, O(n^2) memory; traceback from N(1,n).
```

```
================================================================================
SLIDE 5: Toy examples
================================================================================
  GGGAAAUCC          -> (((...)))           3 pairs
  GGGAAAUCCCAAAGGG   -> ..(...)(((...)))    4 pairs

Speaker Bullets:
* Fill along diagonals of increasing j - i.
```

```
================================================================================
SLIDE 6: Nussinov on tRNA-Phe
================================================================================
  (((((((((((...)))(((((((((.((((.(((...))(...)))).)))))))..))).)))).))))).... 28 pairs
  sensitivity 0.24 (5 of 21 reference pairs), PPV 0.18

Speaker Bullets:
* More pairs is not more stable: isolated pairs and GU pairs add nothing real.
* GeneBee (historic server) used energy-weighted stem assembly; now RNAfold.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Secondary structure = nested pairs; dot-bracket.
* Nussinov maximises pairs; a poor model but the template for all RNA DP.
* Sensitivity and PPV measure accuracy.
```

---

## Detailed Technical Notes

### 1. The reference structure
The data build derived base pairs from the 1EHZ coordinates: for each candidate pair the N1/N3 distance and pairing rules (WC or GU) were checked, crossing pairs removed, giving the 21-pair cloverleaf plus the tertiary pair G19–C56 (listed separately, not in the dot-bracket). Infernal `cmalign` against Rfam RF00005 gives the same 21 pairs; RNAfold 2.8.0's MFE structure is identical.

### 2. Nussinov (Nussinov & Jacobson 1980)
For a subsequence x_i…x_j, the best structure either leaves i unpaired, leaves j unpaired, pairs i with j, or splits into two independent substructures at some k. δ(i, j) = 1 if x_i, x_j can pair. The minimum hairpin of 3 unpaired bases is enforced by N(i, j) = 0 for j – i < 4. Traceback from (1, n) follows the case that produced each value, using a stack for bifurcations.

### 3. Accuracy measures
Sensitivity = TP/(reference pairs); PPV = TP/(predicted pairs). For tRNA-Phe Nussinov predicts 28 pairs, of which 5 are correct: sensitivity 5/21 = 0.24, PPV 5/28 = 0.18.

---

## Worked Example: filling GGGAAAUCC
Index 1–9: G G G A A A U C C. Pairs possible: G–C, G–U.
- Cells with j – i < 4 are 0.
- N(3, 7) (G…U, j – i = 4): G3–U7 can pair: N(4,6) + 1 = **1**.
- N(2, 8) (G…C): N(3,7) + 1 = **2**. N(1, 9): N(2,8) + 1 = **3**.
- No bifurcation does better. Traceback: 1–9, 2–8, 3–7 → (((...))).
(The notebook prints the full 9 × 9 matrix; its first row ends 0 0 1 2 3.)

---

## Formative In-Class Checks

### Question 1
**Prompt:** Are pairs (2, 20) and (10, 30) allowed together in a secondary structure?
**Model Answer:** No: 2 < 10 < 20 < 30, so they cross (a pseudoknot), which the DP excludes.

### Question 2
**Prompt:** A prediction has 12 pairs, 9 of them in a 21-pair reference. Give sensitivity and PPV.
**Model Answer:** Sensitivity 9/21 = **0.429**; PPV 9/12 = **0.75**.

### Question 3
**Prompt:** Why does maximising the number of base pairs predict tRNA structure poorly?
**Model Answer:** Stability comes mainly from stacking of adjacent pairs and is reduced by loops; Nussinov counts every pair equally, so it prefers many isolated or weak pairs over a few stacked helices.

---

## Further Reading
- Durbin et al. (1998) §10.1–10.2.
- Nussinov R., Jacobson A.B. (1980) *PNAS* 77:6309–6313.
- Shi H., Moore P.B. (2000) The crystal structure of yeast phenylalanine tRNA at 1.93 Å resolution. *RNA* 6:1091–1105 (PDB 1EHZ).
