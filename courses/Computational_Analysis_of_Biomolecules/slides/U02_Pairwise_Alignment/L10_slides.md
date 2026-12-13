---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 10: Significance of Scores I: Karlin–Altschul Statistics"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 10 — Significance of Scores I: Karlin–Altschul Statistics
**Unit 2: Pairwise Alignment**
Syllabus topic: Significance of scores
Learning outcome: LO3 — Judge the significance of an alignment score with λ, K, bit scores and E-values.
Notes: `lectures/U02_Pairwise_Alignment/L10_Significance_of_Scores_I.md`

---

## 1. How high is high?

```text
Topic: The best local score of two random sequences is not zero
```

- Smith-Waterman returns a maximum over ~mn starting points.
- Maxima of many random variables follow an extreme-value distribution, not a normal distribution.

---

## 2. The Karlin-Altschul result (ungapped)

```text
Topic: Expected number of HSPs with score >= S

  E = K m n e^(-lambda S)
  P(at least one) = 1 - e^(-E)
```

- m, n: sequence (or query and database) lengths.
- lambda: scale of the scoring system; K: a correction for correlated starts.
- Proven for ungapped alignment (Karlin & Altschul 1990).

---

## 3. Finding lambda

```text
Topic: The unique positive root of

  sum_ab q_a q_b e^(lambda s_ab) = 1

  BLOSUM62, course background: lambda = 0.3102 nats (0.448 bits) per score unit
  toy DNA, +1/-1, uniform q:   lambda = ln 3 = 1.0986
```

- Needs a negative expected score and at least one positive score.
- Then q_a q_b e^(lambda s_ab) are the target frequencies the matrix is tuned for.

---

## 4. Bit scores

```text
Topic: Normalise away lambda and K

  S' = (lambda S - ln K) / ln 2          E = m n 2^(-S')

  BLAST HBA self-hit: S = 733, lambda 0.267, K 0.041 -> S' = 287.0 bits
```

- Bit scores are comparable across scoring systems; raw scores are not.
- Each extra bit halves E.

---

## 5. Relative entropy

```text
Topic: Information per aligned pair

  H = sum_ab p_ab lambda s_ab   (bits)

  BLOSUM62 (course background): 0.547 bits per pair
  DNA +1/-1: 0.79 bits;  DNA +1/-3: 1.89 bits
```

- Minimum length of a detectable alignment ~ (log2 mn) / H.
- High-H matrices suit close relatives; low-H matrices (BLOSUM45) distant ones.

---

## 6. Gapped alignments

```text
Topic: No closed-form theory
```

- lambda and K are estimated by simulation for each matrix + gap pair.
- BLAST tabulates them (BLOSUM62 with 11/1: lambda 0.267, K 0.041).
- Edge effects: effective lengths m' and n' replace m and n.

---

## 7. Reading a BLAST report

```text
Topic: blastp HBA_HUMAN vs swissprot (BLASTP 2.18.0+, Dec 2026)

  P69905  S 733  287.0 bits  E 2e-100
  P01923  S 721  282.3 bits  E 1.1e-98
```

- Recompute bits from S with lambda and K: matches to one decimal.
- E also depends on database size: it grows as the database grows.

---

## 8. Summary

- E = K m n e^(-lambda S); P = 1 - e^(-E).
- lambda from the scoring system; bit score S' = (lambda S - ln K)/ln 2.
- Next lecture: empirical significance by shuffling.

