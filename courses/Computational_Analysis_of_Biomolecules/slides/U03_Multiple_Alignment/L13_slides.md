---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 13: What a Multiple Alignment Means and How to Score It"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 13 — What a Multiple Alignment Means and How to Score It
**Unit 3: Multiple Sequence Alignment Methods**
Syllabus topic: What a multiple alignment means; scoring a multiple alignment
Learning outcome: LO4 — Score a multiple alignment (sum-of-pairs, entropy).
Notes: `lectures/U03_Multiple_Alignment/L13_What_a_Multiple_Alignment_Means.md`

---

## 1. One column, one ancestral position

```text
Topic: Positional homology across N sequences
```

- An MSA extends the pairwise claim: every residue in a column descends from one ancestral residue.
- Structural MSAs superpose 3-D structures; evolutionary MSAs model history. They agree in the core and differ in loops.

---

## 2. Uses of an MSA

- Conserved sites (haem-binding histidines in globins).
- Profiles and profile HMMs for database search (Pfam).
- Phylogenetic trees (Unit 4); RNA consensus structure (Unit 5).

---

## 3. Sum-of-pairs score

```text
Topic: SP(column) = sum over pairs k < l of s(m_k, m_l)

  column L L I V  -> LL 4 + LI 2 x2 + LV 1 x2 + IV 3 = 13  (BLOSUM62)
```

- gap vs residue scores d; gap vs gap scores 0.
- N sequences: N(N-1)/2 pairs per column.

---

## 4. Three programs, nine human globins

```text
Topic: SP with BLOSUM62, gap -8

  Clustal Omega 1.2.4   191 columns   SP 4689
  ClustalW 2.1          191 columns   SP 5117
  MUSCLE 5              196 columns   SP 5014
```

- None of them optimises this SP score.
- A higher SP is not proof of a better alignment: structural benchmarks decide.

---

## 5. SP over-counts related sequences

```text
Topic: Five haemoglobins dominate the pairs
```

- Of 36 pairs among 9 globins, 15 are between the six haemoglobin chains, which are close relatives of each other.
- Sequence weighting (Durbin 5.8) down-weights redundant sequences.

---

## 6. Column entropy

```text
Topic: H = - sum_a p_a log2 p_a (gaps ignored)

  9 columns identical in all nine human globins (Clustal Omega): W G R P F H V H F
```

- Entropy 0 = invariant; log2 20 = 4.32 = uniform.
- The two histidines are the haem-pocket histidines (distal E7, proximal F8).

---

## 7. Summary

- MSA = positional homology hypothesis for many sequences.
- SP is simple and biased; entropy marks conservation.
- Next: exact DP for N sequences and why it fails.

