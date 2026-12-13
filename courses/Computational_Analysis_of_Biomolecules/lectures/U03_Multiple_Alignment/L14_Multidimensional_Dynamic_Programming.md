# Lecture 14 — Multidimensional Dynamic Programming

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods
**Syllabus Topic:** Multidimensional dynamic programming
**Primary Learning Outcome:** LO4 — Explain why exact multidimensional DP does not scale.
**Textbook:** Durbin et al. (1998) §6.4
**Notebook / Practical:** U03_C1_Scoring_MSA_and_Multidimensional_DP · S09

---

## Slide Deck Outline (6 Slides)

```
================================================================================
SLIDE 1: From a square to a cube
================================================================================
Topic: Three sequences x, y, z: cell (i, j, k)

  7 predecessors: every non-empty subset of {i-1, j-1, k-1}
  F(i,j,k) = max over moves of F(prev) + SP(column)

Speaker Bullets:
* Each move emits one column: residues for the decremented indices, gaps elsewhere.
* Column score = sum of the three pair scores (gap-gap = 0).
```

```
================================================================================
SLIDE 2: Exact 3-way alignment
================================================================================
Topic: HEAGAW, PAWHEA, HEAWGH; BLOSUM62, gap -8

  optimal SP = -11
  HEAGAW-
  -PAWHEA
  HEAWGH-

Speaker Bullets:
* Computed by msa3_dp in U03_C1; 7 x 7 x 7 = 343 cells.
```

```
================================================================================
SLIDE 3: The cost explodes
================================================================================
Topic: N sequences of length 150

  N = 2: 2.3e4 cells     N = 3: 3.4e6     N = 4: 5.2e8
  N = 5: 7.9e10          N = 9: 4.1e19 cells, 511 moves each

Speaker Bullets:
* Time O(2^N L^N); memory O(L^N). NP-hard in general (SP objective).
```

```
================================================================================
SLIDE 4: Carrillo-Lipman bound
================================================================================
Topic: Prune cells that cannot lie on an optimal path

  SP(optimal) <= sum of optimal pairwise scores
  a cell is kept only if its projections can still reach a known lower bound

Speaker Bullets:
* The MSA program (Lipman, Altschul, Kececioglu 1989) aligned ~6-8 proteins exactly.
```

```
================================================================================
SLIDE 5: What we do instead
================================================================================
Speaker Bullets:
* Progressive alignment (next lecture): N-1 pairwise profile alignments.
* Iterative refinement, consistency, profile HMMs.
* Exact DP remains the reference for small test cases.
```

```
================================================================================
SLIDE 6: Summary
================================================================================
Speaker Bullets:
* Exact MSA = DP in N dimensions, 2^N - 1 moves per cell.
* Feasible for 3-4 short sequences; heuristics for anything real.
```

---

## Detailed Technical Notes

### 1. The recurrence
For three sequences, let F(i, j, k) be the best SP score of aligning prefixes x₁..x_i, y₁..y_j, z₁..z_k. The last column uses residues from some non-empty subset of the three sequences, giving 7 cases. Each case adds the SP score of that column. The general N-sequence version has 2^N – 1 cases per cell and ∏(L_k + 1) cells.

### 2. Complexity
For N sequences of length L, time is O(2^N L^N). Finding an optimal SP alignment is NP-hard (Wang & Jiang 1994), so no algorithm is expected to scale polynomially in N.

### 3. Carrillo–Lipman
The SP score of an MSA is the sum of the scores of its induced pairwise alignments, each at most the optimal pairwise score. Given any lower bound on the optimum (from a heuristic MSA), cells whose best possible completion falls below the bound are skipped. This made exact alignment of a handful of proteins feasible.

---

## Worked Example: one cell of the cube
Durbin-style toy, BLOSUM62, gap –8: from F(0,0,0) = 0, the cell (1,1,1) for H, P, H can be reached only by the move (1,1,1), emitting column (H, P, H): s(H,P) + s(H,H) + s(P,H) = –2 + 8 – 2 = **4**. The cell (1,0,1) emits (H, –, H): –8 + 8 – 8 = **–8**.

---

## Formative In-Class Checks

### Question 1
**Prompt:** How many predecessor cells does each cell have when aligning 4 sequences?
**Model Answer:** 2⁴ – 1 = **15**.

### Question 2
**Prompt:** Why is the optimal 3-way SP score never larger than the sum of the three optimal pairwise scores?
**Model Answer:** The SP score equals the sum of the three induced pairwise alignment scores, and each induced alignment scores at most the pairwise optimum.

### Question 3
**Prompt:** Estimate the memory for exact DP on 5 sequences of length 100 at 8 bytes per cell.
**Model Answer:** 101⁵ ≈ 1.05 × 10¹⁰ cells × 8 B ≈ **84 GB**.

---

## Further Reading
- Durbin et al. (1998) §6.4.
- Lipman D.J., Altschul S.F., Kececioglu J.D. (1989) *PNAS* 86:4412–4415.
