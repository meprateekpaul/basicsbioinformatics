# Lecture 30 — Synthesis and Review

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 5:** RNA Structure Analysis (and course review)
**Syllabus Topic:** All units
**Primary Learning Outcome:** LO1–LO7
**Textbook:** Durbin et al. (1998) chapters 1–10
**Notebook / Practical:** all quiz notebooks · S15 practical exam

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: One idea, five units
================================================================================
  probabilistic model -> log-odds score -> dynamic programming -> statistics

  Unit 1  i.i.d. and Markov models, Bayes
  Unit 2  pair scores (log-odds), NW/SW/Gotoh, BLAST, E-values
  Unit 3  SP, progressive MSA, HMMs, profile HMMs
  Unit 4  distances, NJ, parsimony (DP on trees), bootstrap, ML
  Unit 5  Nussinov, Zuker, McCaskill, SCFGs
```

```
================================================================================
SLIDE 2: The DP family
================================================================================
  NW/SW/Gotoh          O(nm)      lattice of two sequences
  Viterbi/forward      O(nK^2)    states x positions
  profile HMM          O(nL)      model positions x sequence
  Fitch/Sankoff/pruning O(n)      tree nodes per site
  Nussinov/Zuker/CYK   O(n^3)     subsequences (i, j)

Speaker Bullets:
* Max gives the best object; sum gives the total probability.
```

```
================================================================================
SLIDE 3: Max vs sum
================================================================================
  best alignment (Gotoh)          <-> P(x,y) over alignments (pair-HMM forward)
  Viterbi path                    <-> forward / posterior
  MFE structure (Zuker)           <-> partition function (McCaskill)
  most parsimonious / ML tree     <-> (Bayesian) posterior over trees
```

```
================================================================================
SLIDE 4: One thread end to end: leghaemoglobin
================================================================================
  HBA vs LGB2: 16.4 % identity (Needle) -> local score 39 -> shuffle P 0.049, SSEARCH E(1) 0.032
  -> Pfam profile HMM: E = 3.4e-28 -> member of the globin family

Speaker Bullets:
* Evidence from many sequences (profiles) beats evidence from one pair.
```

```
================================================================================
SLIDE 5: Checking numbers against tools
================================================================================
  our Gotoh = Biopython; Biopython (free end gaps) = EMBOSS 292.5
  our bit score = BLAST 287.0;  our NJ = Biopython NJ (RF 0)
  RNAfold MFE = 1EHZ cloverleaf = Rfam consensus

Speaker Bullets:
* Habit to keep: always reproduce a tool's number once before trusting it.
```

```
================================================================================
SLIDE 6: What comes next
================================================================================
Speaker Bullets:
* Biological Databases (CBBI-508); Pattern Analysis (CBBI-603, more HMMs);
  Phyloinformatics (CBBI-604, likelihood and Bayesian trees);
  Molecular Structure Prediction I/II.
```

```
================================================================================
SLIDE 7: Revision checklist
================================================================================
Speaker Bullets:
* Hand calculations: NW/Gotoh cell, lambda for a toy matrix, bit score and E,
  SP column, Viterbi/forward step, NJ Q value, Fitch count, Nussinov cell,
  stacking energy.
* Use the four cheat sheets in references/cheatsheets/.
```

---

## Detailed Technical Notes

### 1. The common structure
Every unit followed the pattern: write a probabilistic model, convert it to an additive log-odds score, find the optimum (or sum) by dynamic programming over a suitable index set, then ask how likely the result is by chance. Recognising this lets you read new methods quickly: a new gene finder is an HMM; a new RNA family search is a CM; a new aligner is a pair HMM or a profile method with heuristics.

### 2. Where each algorithm was verified
| Algorithm | Check in the notebooks |
|---|---|
| NW, SW, overlap, Gotoh | Biopython `PairwiseAligner` (exact scores) |
| EMBOSS Needle score | 292.5 reproduced with free end gaps |
| Bit scores | BLAST 2.18.0+ report (287.0) |
| Viterbi, forward | brute-force enumeration (7 rolls, 128 paths) |
| Profile HMM | rank agreement with HMMER 3.4 (Spearman 0.89) |
| NJ | Biopython NJ, RF = 0 |
| RNA folding | RNAfold 2.8.0; 1EHZ; Rfam CM |

### 3. Exam advice
Know the recurrences (cheat sheets), be able to fill small tables, and be able to explain each number in a tool's output: which algorithm produced it and what it assumes.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Match each "max" algorithm to its "sum" counterpart: Viterbi, Zuker, Gotoh.
**Model Answer:** Viterbi ↔ forward; Zuker ↔ McCaskill; Gotoh ↔ pair-HMM forward.

### Question 2
**Prompt:** Give the time complexity of Nussinov, Viterbi (K states) and NW, for sequence length n.
**Model Answer:** O(n³), O(nK²), O(n²) (for two sequences of length n).

### Question 3
**Prompt:** Why did the profile HMM find LGB2 with E ≈ 10⁻²⁸ when the best pairwise comparison gave E(1) ≈ 0.03?
**Model Answer:** The profile combines information from 73 diverse globins: conserved positions get high scores and variable positions little weight, and gaps are placed where the family has them. LGB2 matches the family's conserved pattern even where it differs from HBA.

---

## Further Reading
- Durbin et al. (1998), revisit chapters 2, 3, 5, 7 and 10.
- The four cheat sheets in `references/cheatsheets/`.
