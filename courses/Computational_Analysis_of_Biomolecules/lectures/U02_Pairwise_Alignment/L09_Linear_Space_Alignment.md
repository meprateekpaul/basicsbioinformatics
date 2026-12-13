# Lecture 9 — Linear-Space Alignment

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Linear space alignments
**Primary Learning Outcome:** LO2 — Explain how Hirschberg's divide-and-conquer recovers an optimal alignment in O(n + m) memory.
**Textbook:** Durbin et al. (1998) §2.6
**Notebook / Practical:** U02_C4_Heuristics_and_Linear_Space · S06 BLASTp

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Memory, not time, is the limit
================================================================================
Topic: Full DP stores (n+1)(m+1) cells

  HBA x HBB: 143 x 148 = 21,164 cells          (trivial)
  titin x titin (~35,000 aa): ~1.2e9 cells      (gigabytes with pointers)
  two bacterial genomes (5 Mb): 2.5e13 cells     (impossible)

Speaker Bullets:
* Time O(nm) is often acceptable; storing the whole table is not.
```

```
================================================================================
SLIDE 2: The score needs only two rows
================================================================================
Topic: Row i depends only on row i-1

  prev = row i-1;  cur = row i;  swap;  repeat

Speaker Bullets:
* Score in O(m) memory. But traceback needs the whole table... or does it?
```

```
================================================================================
SLIDE 3: Hirschberg's idea
================================================================================
Topic: Where does the optimal path cross the middle row?

  mid = n/2
  forward:  F(mid, j)  for all j   (top half, two rows)
  backward: B(mid, j)  for all j   (bottom half on reversed sequences)
  split = argmax_j  F(mid, j) + B(mid, j)

Speaker Bullets:
* F + B at the split equals the optimal score.
* Recurse on (x[:mid], y[:split]) and (x[mid:], y[split:]).
```

```
================================================================================
SLIDE 4: Durbin's example
================================================================================
Topic: HEAGAWGHEE / PAWHEAE, BLOSUM50, d = -8; mid = 5 (after HEAGA)

  j:        0    1    2    3    4    5    6    7
  forward -40  -33  -20  -15   -9   -9  -11  -12
  sum     -35  -20    1  -17  -20  -27  -37  -52

  split = 2: HEAGA aligns with PA, WGHEE with WHEAE; 1 = NW score

Speaker Bullets:
* The best path passes row 5 at column 2.
```

```
================================================================================
SLIDE 5: Cost
================================================================================
Topic: Time about 2 nm, memory O(n + m)

Speaker Bullets:
* Each level of recursion does half the area of the previous one:
  nm + nm/2 + nm/4 + ... = 2nm.
* Myers & Miller (1988) extended it to affine gaps.
```

```
================================================================================
SLIDE 6: In practice
================================================================================
Speaker Bullets:
* EMBOSS stretcher is the linear-space version of needle.
* Our hirschberg() gives an alignment with exactly the NW score (264 for HBA/HBB).
* Banding and linear space combine in genome aligners.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Score: two rows. Alignment: divide and conquer at the middle row.
* Same answer as full DP; twice the arithmetic; linear memory.
```

---

## Detailed Technical Notes

### 1. Score in linear space
The NW recurrence for row i uses only row i–1 and the current row. Keeping two arrays of length m+1 gives the optimal score in O(m) memory (`nw_last_row` in algos.py).

### 2. Hirschberg (1975)
Let mid = ⌊n/2⌋. Compute the last row of the forward DP for x₁…x_mid against all of y, and the last row of the DP for the reversed second half of x against reversed y. For each column j, F(mid, j) + B(mid, j) is the best score of an alignment forced through cell (mid, j). Its maximum over j equals the optimal score, and the maximising j ("split") is a column where an optimal path crosses the middle row. Recursing on the two sub-problems, and solving base cases (one sequence of length ≤ 1) directly, returns a complete optimal alignment.

### 3. Complexity
The two half-problems together cover half the area of the original, so the total work is nm(1 + ½ + ¼ + …) = 2nm. Memory is O(m) for the rows plus O(n) for the recursion stack.

### 4. Affine gaps
With Gotoh's three states the middle-row split must also record whether the path crosses inside a gap; Myers & Miller (1988) handle this. EMBOSS `stretcher` implements it.

---

## Worked Example: verifying the split

From slide 4: at j = 2 the forward value is –20 (best alignment of HEAGA with PA) and the backward value is 21 (best alignment of WGHEE with WHEAE, computed on the reversed strings). Sum = 1 = the NW score. No other column reaches 1, so the optimal path passes (5, 2). Recursing on HEAGA/PA and WGHEE/WHEAE and joining gives HEAGAWGHE-E / --P-AW-HEAE.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why is the backward DP run on reversed sequences?

**Model Answer:** The best score of aligning the suffix x_{mid+1..n} with y_{j+1..m} equals the forward DP score of the reversed suffix with the reversed y-suffix; running the ordinary last-row DP on reversed strings computes these values for all j in one pass.

### Question 2
**Prompt:** How much memory does Hirschberg need for two sequences of 10,000 residues, compared with full DP?

**Model Answer:** Full DP: about 10⁸ cells. Hirschberg: two rows of 10,001 plus recursion stack (depth about log₂ 10,000 ≈ 14): about 2 × 10⁴ values.

### Question 3
**Prompt:** Does Hirschberg change which alignment is optimal?

**Model Answer:** No. It returns an alignment with the optimal score; if there are ties it may pick a different co-optimal alignment than full-table traceback.

---

## Further Reading
- Durbin et al. (1998) §2.6.
- Hirschberg D.S. (1975) A linear space algorithm for computing maximal common subsequences. *Commun. ACM* 18:341–343.
- Myers E.W., Miller W. (1988) Optimal alignments in linear space. *CABIOS* 4:11–17.
