---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 27: Energy Minimisation (Zuker)"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 27 — Energy Minimisation (Zuker)
**Unit 5: RNA Structure Analysis**
Syllabus topic: Secondary structure prediction
Learning outcome: LO6 — Predict RNA structure with a nearest-neighbour energy model.
Notes: `lectures/U05_RNA_Structure/L27_Energy_Minimisation_Zuker.md`

---

## 1. Free energy, not pair count

```text
Topic: The structure with minimum free energy (MFE) is the most probable at equilibrium
```

- Energies measured by optical melting of short duplexes (Turner lab).
- Nearest-neighbour model: energy = sum over loops.

---

## 2. Loop decomposition

```text
  every structure decomposes uniquely into loops closed by base pairs
  stacked pair (0 unpaired), hairpin, bulge, interior loop, multiloop, exterior loop
```

- Each loop's energy depends on its type, size and closing pairs.

---

## 3. Turner 2004 numbers (from ViennaRNA rna_turner2004.par)

```text
  stack 5'GG/3'CC  -3.3     5'GC/3'CG  -3.4     5'CG/3'GC  -2.4 kcal/mol
  hairpin 3 nt +5.4 | 4 nt +5.6 | 5 nt +5.7
  multiloop a = 9.3, b (per branch) = -0.9, c (per unpaired) = 0
```

- Stacks are negative (stabilising); loops positive (entropy cost).

---

## 4. A hairpin by hand

```text
  GGGGAAACCCC  ((((...))))
  3 x stack(GC/GC) = 3 x -3.3 = -9.9;  hairpin(3) = +5.4;  total -4.5 kcal/mol
```

- Our simple_energy_eval gives -4.5; simple_energy_fold finds this structure.

---

## 5. Zuker's recursions

```text
  V(i,j)  = best energy with i.j paired:
            min { hairpin(i,j), stack/bulge/interior + V(p,q), multiloop }
  WM(i,j) = inside a multiloop (>= 1 branch)
  W(j)    = exterior: min { W(j-1), min_i W(i-1) + V(i,j) }
```

- Interior loops limited to 30 nt -> O(n^3).

---

## 6. Reduced model vs RNAfold on tRNA-Phe

```text
  our reduced model: -23.7, sensitivity 0.33, PPV 0.32  (not the cloverleaf)
  cloverleaf in the same model: -13.7
  RNAfold 2.8.0 (full Turner 2004): -22.40, cloverleaf, sensitivity = PPV = 1.0
```

- Dangles, terminal mismatches, special hairpins, AU/GU closure terms matter.
- The DP is only as good as the energy function.

---

## 7. Summary

- Energy = sum of loop energies; stacking dominates stability.
- Zuker DP: V, WM, W; O(n^3).
- Parameters matter: full model recovers tRNA, reduced model does not.

