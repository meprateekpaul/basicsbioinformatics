---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 11: Significance of Scores II: Shuffling and Empirical Statistics"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 11 — Significance of Scores II: Shuffling and Empirical Statistics
**Unit 2: Pairwise Alignment**
Syllabus topic: Significance of scores
Learning outcome: LO3 — Judge significance with shuffled-sequence (empirical) distributions.
Notes: `lectures/U02_Pairwise_Alignment/L11_Significance_of_Scores_II.md`

---

## 1. An empirical null distribution

```text
Topic: Shuffle, re-align, repeat

  observed: S(x, y)
  null:     S(x, shuffle(y)) for 200-1000 shuffles
```

- A shuffle keeps composition and length, destroys order (and homology).
- Works for any scoring scheme, gapped or not.

---

## 2. HBA vs LGB2, 200 shuffles

```text
Topic: Gotoh local, BLOSUM62, open -11, extend -1 (U02_C5)

  observed 39;  shuffles: mean 29.5, SD 5.03
  Z = 1.88;  12 of 200 shuffles >= 39
  Gumbel fit (moments): lambda 0.255, mu 27.28 -> P(S >= 39) = 0.049
```

- About 1 in 20 unrelated sequences of this composition scores this high.

---

## 3. Why not a Z-score?

```text
Topic: Maxima have a heavy right tail
```

- A normal distribution with the same mean and SD gives P(Z >= 1.88) = 0.030, smaller than the Gumbel 0.049: the normal tail is too thin.
- For large scores the gap between the two grows by orders of magnitude.

---

## 4. SSEARCH36 with 1000 shuffles

```text
Topic: ssearch36 -k 1000 (FASTA 36.3.8i; BLOSUM50, gaps -10/-2)

  s-w opt 56   Z-score 72.3   bits 19.4   E(1) 0.032
  MLE: lambda 0.1799, K 0.03484
  17.4 % identity in 132 aa overlap
```

- Different matrix and gaps -> different raw score, similar verdict.
- E(1) is the E-value for one comparison.

---

## 5. Single comparison vs database search

```text
Topic: Multiple testing

  P = 0.05 for one pair -> in a search of 488,000 sequences,
  about 24,000 unrelated sequences would score this high
```

- E-values already include the search size; P from one pair does not.
- Use E < 0.001 for database hits you will act on.

---

## 6. The Bayesian view

```text
Topic: Durbin 2.7

  P(related | S) = sigma(S' + log prior odds)
```

- A score is evidence; the prior (how many homologues expected in the database) decides the posterior.
- Prior log-odds for one homologue among N sequences ~ -log N: the same correction as the E-value.

---

## 7. Summary

- Shuffling gives an empirical null; fit a Gumbel, not a normal.
- HBA vs LGB2 is borderline (P ~ 0.05, E(1) ~ 0.03).
- Profile methods (Unit 3) resolve such cases.

