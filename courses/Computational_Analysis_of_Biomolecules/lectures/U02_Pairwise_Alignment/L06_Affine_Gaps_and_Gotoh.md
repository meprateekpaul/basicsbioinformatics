# Lecture 6 — Affine Gaps and Gotoh's Algorithm

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Dynamic programming with more complex models
**Primary Learning Outcome:** LO2 — Write and fill the affine-gap (Gotoh) recurrences.
**Textbook:** Durbin et al. (1998) §2.4
**Notebook / Practical:** U02_C3_Affine_Gaps_Gotoh · S05 Pairwise DP and EMBOSS

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Why linear gaps are wrong for proteins
================================================================================
Topic: One indel event, several residues

  HBA lacks the D helix present in HBB: one multi-residue deletion
  linear:  gamma(g) = g d              5 residues, d = -8   -> -40
  affine:  gamma(g) = o + (g-1) e      o = -11, e = -1      -> -15

Speaker Bullets:
* Indel lengths in protein alignments roughly follow a geometric distribution
  after the first residue: an opening cost plus a per-residue cost fits.
```

```
================================================================================
SLIDE 2: General gap functions cost O(n^3)
================================================================================
Topic: Durbin 2.4

  F(i,j) = max { F(i-1,j-1) + s,  max_k F(k,j) + gamma(i-k),  max_k F(i,k) + gamma(j-k) }

Speaker Bullets:
* For an arbitrary gamma, each cell looks back along its row and column.
* Affine gamma lets us remember "are we inside a gap?" instead: O(nm).
```

```
================================================================================
SLIDE 3: Gotoh's three matrices
================================================================================
Topic: Biopython convention (o, e both negative; a gap of g scores o + (g-1)e)

  M(i,j) = s(xi,yj) + max { M, X, Y }(i-1, j-1)
  X(i,j) = max { M(i-1,j) + o,  X(i-1,j) + e,  Y(i-1,j) + o }     xi vs gap
  Y(i,j) = max { M(i,j-1) + o,  Y(i,j-1) + e,  X(i,j-1) + o }     yj vs gap

Speaker Bullets:
* M: last column is a pair; X: last column has a gap in y; Y: gap in x.
* Boundaries: M(0,0) = 0; X(i,0) = o + (i-1)e; Y(0,j) = o + (j-1)e; others -inf.
* Answer: max of the three at (n, m).
```

```
================================================================================
SLIDE 4: Worked example by hand
================================================================================
Topic: ACCCTG vs ATG, match +2, mismatch -1, o = -4, e = -1

  best alignment   ACCCTG / A---TG     = 3 x 2 + (-4 -1 -1) = 0
  linear d = -4:   same alignment      = 6 - 12 = -6

Speaker Bullets:
* The final cell M(6,3) = 0; Biopython gives 0.
* The three tables are printed in the notes below.
```

```
================================================================================
SLIDE 5: Globins with affine gaps
================================================================================
Topic: BLOSUM62, open -11, extend -1 (Biopython convention)

  pair          global   local
  HBA vs HBB     286      288
  HBA vs LGB2     15       39

Speaker Bullets:
* Our Gotoh equals Biopython in all four cases (U02_C3).
* Note: NCBI BLAST's "11/1" charges 11 + g, i.e. open -12 in this convention.
```

```
================================================================================
SLIDE 6: Reproducing EMBOSS Needle
================================================================================
Topic: needle -gapopen 10 -gapextend 0.5 (EMBOSS 6.6.0)

  pair          EMBOSS   Biopython (end gaps free)   our Gotoh (end gaps charged)
  HBA vs HBB     292.5        292.5                       292.5
  HBA vs LGB2     40.5         40.5                        27.5

Speaker Bullets:
* Needle does not penalise end gaps by default.
* HBA/HBB has no end gaps, so the numbers coincide; HBA/LGB2 does.
```

```
================================================================================
SLIDE 7: Gap parameters change twilight-zone alignments
================================================================================
Topic: HBA vs LGB2 local score over a grid of (open, extend)

Speaker Bullets:
* Cheaper gaps always give higher raw scores: compare raw scores only within
  one scoring system.
* For close pairs the alignment hardly changes; for distant pairs gaps move.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Affine gaps: o + (g-1)e; three states; still O(nm).
* Know the convention of each tool before comparing numbers.
* Next lecture: the same three states as a finite-state machine and a pair HMM.
```

---

## Detailed Technical Notes

### 1. Gap functions

For a general gap score γ(g), the best alignment ending in a gap of length k in y requires looking back k cells, giving O(n²m + nm²) ≈ O(n³) time (Durbin §2.4). Two special cases are cheap: linear γ(g) = gd (one matrix) and affine γ(g) = o + (g–1)e (three matrices). Concave functions (e.g. logarithmic) can be done in O(nm log n) but are rarely used.

### 2. Gotoh's recurrence

Gotoh (1982) keeps three values per cell:
- M(i, j): best score with x_i aligned to y_j;
- X(i, j): best score with x_i aligned to a gap (the alignment ends inside a gap in y);
- Y(i, j): best score with y_j aligned to a gap.

The recurrences are on slide 3. An opening move (from M, or from the other gap state) adds o; staying in the same gap state adds e. Allowing X → Y directly (a gap in y followed immediately by a gap in x) is optional; Durbin's version forbids it, ours charges an opening for it. For typical scores it is never optimal, so results agree.

Local Gotoh adds 0 to the options of M (an alignment may start with a pair) and takes the maximum M over the table.

### 3. The three tables for ACCCTG vs ATG

Match +2, mismatch –1, o = –4, e = –1. Rows: –, A, C, C, C, T, G. Columns: –, A, T, G. (–∞ written as ·.)

| M | – | A | T | G |
|---|---|---|---|---|
| – | 0 | · | · | · |
| A | · | 2 | –5 | –6 |
| C | · | –5 | 1 | –3 |
| C | · | –6 | –3 | 0 |
| C | · | –7 | –4 | –4 |
| T | · | –8 | –2 | –5 |
| G | · | –9 | –6 | **0** |

| X (x_i vs gap) | – | A | T | G |
|---|---|---|---|---|
| – | · | · | · | · |
| A | –4 | –8 | –9 | –10 |
| C | –5 | –2 | –6 | –7 |
| C | –6 | –3 | –3 | –7 |
| C | –7 | –4 | –4 | –4 |
| T | –8 | –5 | –5 | –5 |
| G | –9 | –6 | –6 | –6 |

| Y (y_j vs gap) | – | A | T | G |
|---|---|---|---|---|
| – | · | –4 | –5 | –6 |
| A | · | –8 | –2 | –3 |
| C | · | –9 | –6 | –3 |
| C | · | –10 | –7 | –7 |
| C | · | –11 | –8 | –8 |
| T | · | –12 | –9 | –6 |
| G | · | –13 | –10 | –10 |

The optimum is M(6, 3) = 0. Traceback: M(6,3) came from M(5,2) = –2 (G/G +2); M(5,2) from X(4,1) = –4 (T/T +2); X(4,1) = X(3,1) – 1 = X(2,1) – 2, and X(2,1) = M(1,1) – 4 = 2 – 4; M(1,1) = 2 (A/A). Alignment: A/A, C/–, C/–, C/–, T/T, G/G.

### 4. Matching EMBOSS

EMBOSS Needle with `-gapopen 10 -gapextend 0.5` scores a gap of g residues as –(10 + 0.5(g–1)), the same convention as Biopython's open –10, extend –0.5. By default Needle does not charge end gaps (`-endweight` is off). Biopython reproduces Needle's 292.5 (HBA/HBB) and 40.5 (HBA/LGB2) when `end_gap_score = 0`. Our textbook Gotoh charges end gaps, which changes HBA/LGB2 to 27.5 but leaves HBA/HBB unchanged because its optimal alignment has no end gaps.

### 5. Choosing parameters

Gap parameters are chosen together with the substitution matrix (BLOSUM62 with 11/1 in BLAST, BLOSUM50 with 10/2 in FASTA/SSEARCH). The statistics of Lecture 10 (λ, K) must be estimated for each combination; this is why BLAST only offers certain pairs.

---

## Worked Example: one cell of each matrix

In the tables above, cell (2, 1) — x₂ = C, y₁ = A:
- M(2,1) = s(C,A) + max(M(1,0), X(1,0), Y(1,0)) = –1 + max(–∞, –4, –∞) = **–5**.
- X(2,1) = max(M(1,1) + o, X(1,1) + e, Y(1,1) + o) = max(2 – 4, –8 – 1, –8 – 4) = **–2**.
- Y(2,1) = max(M(2,0) + o, Y(2,0) + e, X(2,0) + o) = max(–∞, –∞, –5 – 4) = **–9**.

---

## Formative In-Class Checks

### Question 1
**Prompt:** With o = –11, e = –1, what is the score of a gap of length 4? With NCBI's "existence 11, extension 1"?

**Model Answer:** Biopython/EMBOSS convention: –11 – 3 = **–14**. NCBI convention: –(11 + 4) = **–15**.

### Question 2
**Prompt:** Why is a single matrix not enough for affine gaps?

**Model Answer:** The cost of extending a gap by one residue depends on whether the previous column was already a gap (e) or a pair (o). A single F(i, j) forgets how the alignment ended; the X and Y matrices remember that state.

### Question 3
**Prompt:** Needle reports 40.5 for HBA vs LGB2, but your own Gotoh with the same parameters gives 27.5. Which setting explains the difference?

**Model Answer:** End gaps. Needle does not penalise gaps at the ends of the alignment by default; the textbook Gotoh does. With free end gaps (Biopython `end_gap_score = 0`) the score is 40.5.

---

## Further Reading
- Durbin et al. (1998) §2.4.
- Gotoh O. (1982) An improved algorithm for matching biological sequences. *J. Mol. Biol.* 162:705–708.
- EMBOSS needle documentation (gap and end-gap options).
