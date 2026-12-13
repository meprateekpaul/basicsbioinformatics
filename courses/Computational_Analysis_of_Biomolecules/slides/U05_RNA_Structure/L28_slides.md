---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 28: The Partition Function and ViennaRNA"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 28 — The Partition Function and ViennaRNA
**Unit 5: RNA Structure Analysis**
Syllabus topic: Secondary structure prediction
Learning outcome: LO6 — Interpret ensemble properties (base-pair probabilities, MFE frequency, diversity).
Notes: `lectures/U05_RNA_Structure/L28_Partition_Function_and_ViennaRNA.md`

---

## 1. One structure or many?

```text
Topic: Boltzmann ensemble

  P(S) = exp(-E(S)/RT) / Z,     Z = sum over all structures exp(-E/RT)
  RT = 0.61632 kcal/mol at 37 C
```

- An RNA samples many structures; the MFE is just the most probable one.

---

## 2. McCaskill's algorithm

- Replace min by sum and energies by Boltzmann weights in Zuker's recursions: Z in O(n^3).
- An outside pass gives base-pair probabilities P(i.j) for all pairs: the dot plot.
- Same idea as forward-backward for HMMs (Lecture 17).

---

## 3. RNAfold -p --MEA on tRNA-Phe (ViennaRNA 2.8.0)

```text
  (((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))).... (-22.40)  MFE
  (((((({...,(({{{{,({.,,,,.||,||}}},.,.||||..||||,,{{{...,,}}}})))))))))).... [-24.13]  ensemble
  (((((((.....(((................)))...............................))))))).... {-3.01 d=16.21} centroid
  frequency of mfe structure in ensemble 0.060652; ensemble diversity 23.38
```

- Bracket line: pseudo-structure from pair probabilities (| , { strong/weak).

---

## 4. Reading the numbers

```text
  ensemble free energy G = -RT ln Z = -24.13 kcal/mol (below the MFE)
  P(MFE) = exp(-(E_mfe - G)/RT) = exp(-1.73/0.61632) = 0.060
  diversity = average base-pair distance between two random structures = 23.4
```

- The MFE holds only 6 % of the ensemble: many close variants exist.

---

## 5. Centroid and MEA structures

- Centroid: pairs with P > 0.5. MEA: maximises expected accuracy.
- For tRNA-Phe they keep the acceptor stem but lose arms whose pairs are spread over alternatives: the ensemble is broad.

---

## 6. Practical S13: RNAfold WebServer

- rna.tbi.univie.ac.at -> RNAfold: paste the tRNA sequence, keep defaults (37 C, partition function, MEA).
- Read MFE, dot plot, mountain plot; view in forna.
- Replaces the GeneBee server named in the syllabus (no longer online).

---

## 7. Summary

- Partition function = sum over structures; pair probabilities from inside-outside.
- MFE frequency and diversity measure how well-defined the fold is.

