# Lecture 27 — Energy Minimisation (Zuker)

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 5:** RNA Structure Analysis
**Syllabus Topic:** Secondary structure prediction
**Primary Learning Outcome:** LO6 — Predict RNA structure with a nearest-neighbour energy model.
**Textbook:** Durbin et al. (1998) §10.2
**Notebook / Practical:** U05_C2_Energy_Models_and_ViennaRNA · S13

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Free energy, not pair count
================================================================================
Topic: The structure with minimum free energy (MFE) is the most probable at equilibrium

Speaker Bullets:
* Energies measured by optical melting of short duplexes (Turner lab).
* Nearest-neighbour model: energy = sum over loops.
```

```
================================================================================
SLIDE 2: Loop decomposition
================================================================================
  every structure decomposes uniquely into loops closed by base pairs
  stacked pair (0 unpaired), hairpin, bulge, interior loop, multiloop, exterior loop

Speaker Bullets:
* Each loop's energy depends on its type, size and closing pairs.
```

```
================================================================================
SLIDE 3: Turner 2004 numbers (from ViennaRNA rna_turner2004.par)
================================================================================
  stack 5'GG/3'CC  -3.3     5'GC/3'CG  -3.4     5'CG/3'GC  -2.4 kcal/mol
  hairpin 3 nt +5.4 | 4 nt +5.6 | 5 nt +5.7
  multiloop a = 9.3, b (per branch) = -0.9, c (per unpaired) = 0

Speaker Bullets:
* Stacks are negative (stabilising); loops positive (entropy cost).
```

```
================================================================================
SLIDE 4: A hairpin by hand
================================================================================
  GGGGAAACCCC  ((((...))))
  3 x stack(GC/GC) = 3 x -3.3 = -9.9;  hairpin(3) = +5.4;  total -4.5 kcal/mol

Speaker Bullets:
* Our simple_energy_eval gives -4.5; simple_energy_fold finds this structure.
```

```
================================================================================
SLIDE 5: Zuker's recursions
================================================================================
  V(i,j)  = best energy with i.j paired:
            min { hairpin(i,j), stack/bulge/interior + V(p,q), multiloop }
  WM(i,j) = inside a multiloop (>= 1 branch)
  W(j)    = exterior: min { W(j-1), min_i W(i-1) + V(i,j) }

Speaker Bullets:
* Interior loops limited to 30 nt -> O(n^3).
```

```
================================================================================
SLIDE 6: Reduced model vs RNAfold on tRNA-Phe
================================================================================
  our reduced model: -23.7, sensitivity 0.33, PPV 0.32  (not the cloverleaf)
  cloverleaf in the same model: -13.7
  RNAfold 2.8.0 (full Turner 2004): -22.40, cloverleaf, sensitivity = PPV = 1.0

Speaker Bullets:
* Dangles, terminal mismatches, special hairpins, AU/GU closure terms matter.
* The DP is only as good as the energy function.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Energy = sum of loop energies; stacking dominates stability.
* Zuker DP: V, WM, W; O(n^3).
* Parameters matter: full model recovers tRNA, reduced model does not.
```

---

## Detailed Technical Notes

### 1. Nearest-neighbour model
The free energy change of folding is approximated as a sum over loops. Stacked pairs contribute a stacking energy that depends on both pairs (e.g. 5'GC/3'CG = –3.4 kcal/mol, 5'CG/3'GC = –2.4). Hairpins, bulges and interior loops have length-dependent penalties, extrapolated logarithmically beyond tabulated lengths. Multiloops use a linear approximation a + b·(branches) + c·(unpaired). The full Turner 2004 model also includes terminal mismatches, dangling ends, special tetraloops, asymmetry and AU/GU closure penalties, and coaxial stacking in some programs.

### 2. The course's reduced model
`turner2004_simplified.json` was extracted from ViennaRNA 2.8.0's `rna_turner2004.par`: the stacking table, hairpin/bulge/interior energies by length (0–30) and multiloop parameters. Everything else is left out on purpose. `simple_energy_fold` implements Zuker-style recursions on this model; `simple_energy_eval` scores a given structure.

### 3. Zuker's algorithm (Zuker & Stiegler 1981)
V(i, j) is the minimum energy of x_i..x_j given that i pairs with j. Cases: hairpin closed by (i, j); (i, j) stacked on or enclosing an interior loop/bulge with inner pair (p, q) plus V(p, q); a multiloop closed by (i, j), built from WM entries. WM(i, j) holds the best energy of a multiloop segment with at least one branch. The exterior loop is a one-dimensional W. Limiting interior loop size to 30 keeps the time O(n³).

### 4. tRNA result
Our reduced model finds a long irregular structure at –23.7 kcal/mol (by its own energy function), while the cloverleaf scores only –13.7 in the same function. RNAfold with the complete parameter set returns the cloverleaf at –22.40 kcal/mol. The missing terms favour the real structure.

---

## Worked Example: a hairpin with mixed stacks
GCGCAAAAGCGC folding as ((((....)))): pairs G1–C12, C2–G11, G3–C10, C4–G9.
Stacks: (G1C12 / C2G11) = 5'GC/3'CG = –3.4; (C2G11 / G3C10) = 5'CG/3'GC = –2.4; (G3C10 / C4G9) = –3.4. Hairpin of 4 closed by C4–G9: +5.6. Total = –9.2 + 5.6 = **–3.6 kcal/mol** (reduced model).

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why are stacking energies negative and loop energies positive?
**Model Answer:** Stacking of adjacent base pairs (π-stacking and hydrogen bonding) releases free energy; closing a loop restricts the conformational freedom of the backbone, an entropy cost.

### Question 2
**Prompt:** In GGGGAAACCCC, replace the inner G·C pair by A·U (GGGAAAAUCCC). Does the hairpin become more or less stable? Why?
**Model Answer:** Less stable: the innermost stack becomes G3·C9 on A4·U8 (5'GA/3'CU, –2.4 kcal/mol in the table) instead of GC/GC (–3.3), so the total rises from –4.5 to –3.6 kcal/mol in the reduced model.

### Question 3
**Prompt:** What makes Zuker's algorithm O(n³) rather than O(n⁴)?
**Model Answer:** Interior loops are limited to a maximum size (30 nt), so the search over inner pairs (p, q) for each (i, j) is bounded; the multiloop decomposition uses a single split point per cell.

---

## Further Reading
- Durbin et al. (1998) §10.2.
- Zuker M., Stiegler P. (1981) *Nucleic Acids Res.* 9:133–148.
- Mathews D.H. et al. (2004) Incorporating chemical modification constraints into a dynamic programming algorithm for prediction of RNA secondary structure. *PNAS* 101:7287–7292.
- Turner D.H., Mathews D.H. (2010) NNDB. *Nucleic Acids Res.* 38:D280–D282.
