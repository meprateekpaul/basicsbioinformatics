---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 14: Multidimensional Dynamic Programming"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 14 — Multidimensional Dynamic Programming
**Unit 3: Multiple Sequence Alignment Methods**
Syllabus topic: Multidimensional dynamic programming
Learning outcome: LO4 — Explain why exact multidimensional DP does not scale.
Notes: `lectures/U03_Multiple_Alignment/L14_Multidimensional_Dynamic_Programming.md`

---

## 1. From a square to a cube

```text
Topic: Three sequences x, y, z: cell (i, j, k)

  7 predecessors: every non-empty subset of {i-1, j-1, k-1}
  F(i,j,k) = max over moves of F(prev) + SP(column)
```

- Each move emits one column: residues for the decremented indices, gaps elsewhere.
- Column score = sum of the three pair scores (gap-gap = 0).

---

## 2. Exact 3-way alignment

```text
Topic: HEAGAW, PAWHEA, HEAWGH; BLOSUM62, gap -8

  optimal SP = -11
  HEAGAW-
  -PAWHEA
  HEAWGH-
```

- Computed by msa3_dp in U03_C1; 7 x 7 x 7 = 343 cells.

---

## 3. The cost explodes

```text
Topic: N sequences of length 150

  N = 2: 2.3e4 cells     N = 3: 3.4e6     N = 4: 5.2e8
  N = 5: 7.9e10          N = 9: 4.1e19 cells, 511 moves each
```

- Time O(2^N L^N); memory O(L^N). NP-hard in general (SP objective).

---

## 4. Carrillo-Lipman bound

```text
Topic: Prune cells that cannot lie on an optimal path

  SP(optimal) <= sum of optimal pairwise scores
  a cell is kept only if its projections can still reach a known lower bound
```

- The MSA program (Lipman, Altschul, Kececioglu 1989) aligned ~6-8 proteins exactly.

---

## 5. What we do instead

- Progressive alignment (next lecture): N-1 pairwise profile alignments.
- Iterative refinement, consistency, profile HMMs.
- Exact DP remains the reference for small test cases.

---

## 6. Summary

- Exact MSA = DP in N dimensions, 2^N - 1 moves per cell.
- Feasible for 3-4 short sequences; heuristics for anything real.

