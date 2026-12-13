---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 30: Synthesis and Review"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 30 — Synthesis and Review
**Unit 5: RNA Structure Analysis (and course review)**
Syllabus topic: All units
Learning outcome: LO1–LO7
Notes: `lectures/U05_RNA_Structure/L30_Synthesis_and_Review.md`

---

## 1. One idea, five units

```text
  probabilistic model -> log-odds score -> dynamic programming -> statistics

  Unit 1  i.i.d. and Markov models, Bayes
  Unit 2  pair scores (log-odds), NW/SW/Gotoh, BLAST, E-values
  Unit 3  SP, progressive MSA, HMMs, profile HMMs
  Unit 4  distances, NJ, parsimony (DP on trees), bootstrap, ML
  Unit 5  Nussinov, Zuker, McCaskill, SCFGs
```

---

## 2. The DP family

```text
  NW/SW/Gotoh          O(nm)      lattice of two sequences
  Viterbi/forward      O(nK^2)    states x positions
  profile HMM          O(nL)      model positions x sequence
  Fitch/Sankoff/pruning O(n)      tree nodes per site
  Nussinov/Zuker/CYK   O(n^3)     subsequences (i, j)
```

- Max gives the best object; sum gives the total probability.

---

## 3. Max vs sum

```text
  best alignment (Gotoh)          <-> P(x,y) over alignments (pair-HMM forward)
  Viterbi path                    <-> forward / posterior
  MFE structure (Zuker)           <-> partition function (McCaskill)
  most parsimonious / ML tree     <-> (Bayesian) posterior over trees
```

---

## 4. One thread end to end: leghaemoglobin

```text
  HBA vs LGB2: 16.4 % identity (Needle) -> local score 39 -> shuffle P 0.049, SSEARCH E(1) 0.032
  -> Pfam profile HMM: E = 3.4e-28 -> member of the globin family
```

- Evidence from many sequences (profiles) beats evidence from one pair.

---

## 5. Checking numbers against tools

```text
  our Gotoh = Biopython; Biopython (free end gaps) = EMBOSS 292.5
  our bit score = BLAST 287.0;  our NJ = Biopython NJ (RF 0)
  RNAfold MFE = 1EHZ cloverleaf = Rfam consensus
```

- Habit to keep: always reproduce a tool's number once before trusting it.

---

## 6. What comes next

- Biological Databases (CBBI-508); Pattern Analysis (CBBI-603, more HMMs); Phyloinformatics (CBBI-604, likelihood and Bayesian trees); Molecular Structure Prediction I/II.

---

## 7. Revision checklist

- Hand calculations: NW/Gotoh cell, lambda for a toy matrix, bit score and E, SP column, Viterbi/forward step, NJ Q value, Fitch count, Nussinov cell, stacking energy.
- Use the four cheat sheets in references/cheatsheets/.

