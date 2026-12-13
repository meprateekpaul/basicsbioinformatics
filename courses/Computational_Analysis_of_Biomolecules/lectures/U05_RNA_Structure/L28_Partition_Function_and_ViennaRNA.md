# Lecture 28 — The Partition Function and ViennaRNA

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 5:** RNA Structure Analysis
**Syllabus Topic:** Secondary structure prediction
**Primary Learning Outcome:** LO6 — Interpret ensemble properties (base-pair probabilities, MFE frequency, diversity).
**Textbook:** Durbin et al. (1998) §10.2 (McCaskill); ViennaRNA documentation
**Notebook / Practical:** U05_C2_Energy_Models_and_ViennaRNA · S13 RNAfold WebServer

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: One structure or many?
================================================================================
Topic: Boltzmann ensemble

  P(S) = exp(-E(S)/RT) / Z,     Z = sum over all structures exp(-E/RT)
  RT = 0.61632 kcal/mol at 37 C

Speaker Bullets:
* An RNA samples many structures; the MFE is just the most probable one.
```

```
================================================================================
SLIDE 2: McCaskill's algorithm
================================================================================
Speaker Bullets:
* Replace min by sum and energies by Boltzmann weights in Zuker's recursions: Z in O(n^3).
* An outside pass gives base-pair probabilities P(i.j) for all pairs: the dot plot.
* Same idea as forward-backward for HMMs (Lecture 17).
```

```
================================================================================
SLIDE 3: RNAfold -p --MEA on tRNA-Phe (ViennaRNA 2.8.0)
================================================================================
  (((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))).... (-22.40)  MFE
  (((((({...,(({{{{,({.,,,,.||,||}}},.,.||||..||||,,{{{...,,}}}})))))))))).... [-24.13]  ensemble
  (((((((.....(((................)))...............................))))))).... {-3.01 d=16.21} centroid
  frequency of mfe structure in ensemble 0.060652; ensemble diversity 23.38

Speaker Bullets:
* Bracket line: pseudo-structure from pair probabilities (| , { strong/weak).
```

```
================================================================================
SLIDE 4: Reading the numbers
================================================================================
  ensemble free energy G = -RT ln Z = -24.13 kcal/mol (below the MFE)
  P(MFE) = exp(-(E_mfe - G)/RT) = exp(-1.73/0.61632) = 0.060
  diversity = average base-pair distance between two random structures = 23.4

Speaker Bullets:
* The MFE holds only 6 % of the ensemble: many close variants exist.
```

```
================================================================================
SLIDE 5: Centroid and MEA structures
================================================================================
Speaker Bullets:
* Centroid: pairs with P > 0.5. MEA: maximises expected accuracy.
* For tRNA-Phe they keep the acceptor stem but lose arms whose pairs are spread
  over alternatives: the ensemble is broad.
```

```
================================================================================
SLIDE 6: Practical S13: RNAfold WebServer
================================================================================
Speaker Bullets:
* rna.tbi.univie.ac.at -> RNAfold: paste the tRNA sequence, keep defaults
  (37 C, partition function, MEA).
* Read MFE, dot plot, mountain plot; view in forna.
* Replaces the GeneBee server named in the syllabus (no longer online).
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Partition function = sum over structures; pair probabilities from inside-outside.
* MFE frequency and diversity measure how well-defined the fold is.
```

---

## Detailed Technical Notes

### 1. Boltzmann ensemble
At equilibrium, P(S) ∝ exp(–E(S)/RT). The partition function Z sums these weights over all secondary structures; G_ens = –RT ln Z. For tRNA-Phe RNAfold reports G_ens = –24.13 kcal/mol, 1.73 kcal/mol below the MFE (–22.40).

### 2. McCaskill (1990)
The inside recursions are Zuker's with (min, +) replaced by (+, ×) on Boltzmann factors. An outside recursion gives, for each pair (i, j), the total weight of structures containing it; dividing by Z gives P(i·j). The dot plot shows these probabilities (upper triangle) and the MFE pairs (lower triangle).

### 3. Summaries of the ensemble
- MFE frequency: exp(–(E_MFE – G)/RT) = 0.0607 for tRNA-Phe.
- Ensemble diversity: expected base-pair distance between two structures drawn from the ensemble: 23.38.
- Centroid structure: pairs with P > 0.5 (distance d = 16.21 to the ensemble).
- MEA: maximises Σ (pair and unpaired probabilities) with a weight γ.

Single-sequence predictions of tRNAs are often less clean than here, because modified bases and Mg²⁺ stabilise the native structure; the yeast tRNA-Phe transcript happens to fold into the cloverleaf as its MFE.

---

## Worked Example: Boltzmann factor
Two structures differ by 1.0 kcal/mol at 37 °C. Their probability ratio is exp(1.0/0.61632) = **5.07**. A difference of 1.73 kcal/mol (MFE vs ensemble free energy) corresponds to a factor exp(1.73/0.61632) = 16.6, i.e. P(MFE) = 1/16.6 = 0.060.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why is the ensemble free energy always below (more negative than) the MFE?
**Model Answer:** Z includes the MFE's Boltzmann weight plus positive contributions from all other structures, so Z > exp(–E_MFE/RT) and –RT ln Z < E_MFE.

### Question 2
**Prompt:** What does an ensemble diversity of 23 for a 76-nt RNA tell you?
**Model Answer:** Two structures sampled from the ensemble differ on average by about 23 base pairs: the molecule's predicted ensemble is broad, so the single MFE should be treated with caution.

### Question 3
**Prompt:** Which HMM algorithm is the analogue of McCaskill's partition function?
**Model Answer:** The forward algorithm (sum over paths); with the outside pass it corresponds to forward–backward posterior probabilities.

---

## Further Reading
- McCaskill J.S. (1990) *Biopolymers* 29:1105–1119.
- Lorenz R. et al. (2011) ViennaRNA Package 2.0. *Algorithms Mol. Biol.* 6:26.
- Gruber A.R. et al. (2008) The Vienna RNA websuite. *Nucleic Acids Res.* 36:W70–W74.
