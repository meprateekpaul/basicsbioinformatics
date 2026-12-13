---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 26: RNA Secondary Structure and the Nussinov Algorithm"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 26 — RNA Secondary Structure and the Nussinov Algorithm
**Unit 5: RNA Structure Analysis**
Syllabus topic: Secondary structure prediction
Learning outcome: LO6 — Predict RNA secondary structure with the Nussinov algorithm and score predictions.
Notes: `lectures/U05_RNA_Structure/L26_RNA_Structure_and_Nussinov.md`

---

## 1. RNA folds on itself

```text
  base pairs: G-C, A-U (Watson-Crick), G-U (wobble)
  elements: stems (helices), hairpin loops, bulges, interior loops, multiloops
```

- Function follows structure: tRNA, rRNA, riboswitches, miRNA precursors.
- Secondary structure = the set of base pairs, ignoring 3-D arrangement.

---

## 2. Yeast tRNA-Phe (PDB 1EHZ), 76 nt

```text
  GCGGAUUUAGCUCAGUUGGGAGAGCGCCAGACUGAAGAUCUGGAGGUCCUGUGUUCGAUCCACAGAAUUCGCACCA
  (((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))))....

  21 pairs: acceptor 7, D arm 4, anticodon arm 5, T arm 5
  pair types: GC 6, CG 6, UA 5, AU 3, GU 1
```

- Reference derived from the crystal coordinates (base-pair geometry), agrees with Rfam's consensus and with RNAfold's MFE.

---

## 3. Dot-bracket and pseudoknots

- Nested pairs only: no i < k < j < l with pairs (i,j) and (k,l).
- Pseudoknots and tertiary pairs (e.g. G19-C56 in tRNA) are excluded: this is what makes O(n^3) DP possible.

---

## 4. Nussinov: maximise base pairs

```text
  N(i,j) = max { N(i+1,j),  N(i,j-1),  N(i+1,j-1) + delta(i,j),
                 max_{i<k<j} N(i,k) + N(k+1,j) }
  minimum hairpin loop 3;  N(i,j) = 0 if j - i < 4
```

- i unpaired; j unpaired; i pairs with j; or bifurcation.
- O(n^3) time, O(n^2) memory; traceback from N(1,n).

---

## 5. Toy examples

```text
  GGGAAAUCC          -> (((...)))           3 pairs
  GGGAAAUCCCAAAGGG   -> ..(...)(((...)))    4 pairs
```

- Fill along diagonals of increasing j - i.

---

## 6. Nussinov on tRNA-Phe

```text
  (((((((((((...)))(((((((((.((((.(((...))(...)))).)))))))..))).)))).))))).... 28 pairs
  sensitivity 0.24 (5 of 21 reference pairs), PPV 0.18
```

- More pairs is not more stable: isolated pairs and GU pairs add nothing real.
- GeneBee (historic server) used energy-weighted stem assembly; now RNAfold.

---

## 7. Summary

- Secondary structure = nested pairs; dot-bracket.
- Nussinov maximises pairs; a poor model but the template for all RNA DP.
- Sensitivity and PPV measure accuracy.

