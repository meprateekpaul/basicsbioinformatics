---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 12: Deriving Score Parameters from Alignment Data"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 12 — Deriving Score Parameters from Alignment Data
**Unit 2: Pairwise Alignment**
Syllabus topic: Deriving score parameters from alignment data
Learning outcome: LO3 — Derive a substitution matrix from aligned data.
Notes: `lectures/U02_Pairwise_Alignment/L12_Deriving_Score_Parameters.md`

---

## 1. Where do the numbers come from?

```text
Topic: Count pairs in trusted alignments, compare with chance

  s(a,b) = (1/lambda) log ( q_ab / e_ab )      q observed, e expected
```

- Two classic recipes: PAM (Dayhoff 1978) and BLOSUM (Henikoff 1992).
- They differ in which alignments are counted and how distance is handled.

---

## 2. PAM: extrapolate from close relatives

```text
Topic: PAM1 = 1 accepted point mutation per 100 residues

  PAM-n mutation matrix = (PAM1)^n
  toy 4-letter PAM1 (stay 0.99): identity 0.990, 0.633, 0.446, 0.276
                                 at PAM 1, 50, 100, 250
```

- Counts from alignments > 85 % identical, then a Markov chain extrapolation.
- PAM250: 250 changes per 100 sites, yet ~28 % identity remains in the toy (about 20 % for real proteins): multiple hits.

---

## 3. BLOSUM: count distant blocks directly

```text
Topic: Henikoff & Henikoff (1992), ~2000 ungapped blocks (BLOCKS database)

  1. cluster sequences >= L % identical; each cluster counts as one
  2. count weighted pairs in each column between clusters
  3. q_ab, p_a = q_aa + sum_{b != a} q_ab / 2
  4. e_aa = p_a^2, e_ab = 2 p_a p_b;   s = round(2 log2 q/e)
```

- BLOSUM62: clusters at 62 %. Lower L (BLOSUM45) -> more distant pairs.
- Note the numbering runs opposite to PAM.

---

## 4. A toy block by hand

```text
Topic: 4 sequences x 3 columns: AAI, AAL, ASL, GSV (no clustering)

  q_IL = 0.111, p_I = 0.083, p_L = 0.167
  s_IL = round(2 log2 (0.111 / (2 x 0.083 x 0.167))) = 4
```

- 18 pairs in total (6 per column); one column gives the I/L/V pairs.

---

## 5. A globin-only matrix

```text
Topic: Pfam PF00042 seed, 73 sequences x 141 columns, clustered at 62 %

  210 of 210 pairs scored; correlation with BLOSUM62 = 0.84
  largest differences: CW (-2 vs -9), HW (-2 vs -7), HF (-1 vs -5)
```

- Broadly the same, but noisy for rare residues (W, C).
- Family-specific information is better used per column: profiles (Unit 3).

---

## 6. Gap parameters from data

- Indel length distributions in structural alignments are roughly geometric after the first residue: estimate delta and epsilon (Lecture 7).
- In practice gap costs are tuned with the matrix on benchmark searches.

---

## 7. Summary

- PAM: model-based extrapolation; BLOSUM: direct counting at each distance.
- Choose the matrix for the expected distance: BLOSUM80 close, BLOSUM45 far.

