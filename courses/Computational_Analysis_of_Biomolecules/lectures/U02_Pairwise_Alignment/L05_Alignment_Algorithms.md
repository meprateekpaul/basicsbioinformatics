# Lecture 5 — Alignment Algorithms

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Alignment algorithms
**Primary Learning Outcome:** LO2 — Write the recurrences for global, local, overlap and repeated-match alignment and fill them by hand.
**Textbook:** Durbin et al. (1998) §2.3
**Notebook / Practical:** U02_C2_Global_Local_and_Overlap_DP · S05 Pairwise DP and EMBOSS

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Dynamic programming in one sentence
================================================================================
Topic: The best alignment of two prefixes ends in one of three ways

  x1..xi aligned to y1..yj ends with:
   (xi, yj)   or   (xi, -)   or   (-, yj)

Speaker Bullets:
* So F(i,j) depends only on F(i-1,j-1), F(i-1,j), F(i,j-1).
* Fill the table once: O(nm) time instead of ~10^59 alignments.
```

```
================================================================================
SLIDE 2: Global alignment (Needleman-Wunsch)
================================================================================
Topic: Recurrence and boundaries (linear gap d < 0 as a score)

  F(0,0) = 0,  F(i,0) = i d,  F(0,j) = j d
  F(i,j) = max { F(i-1,j-1) + s(xi,yj),  F(i-1,j) + d,  F(i,j-1) + d }
  answer: F(n,m); traceback from (n,m) to (0,0)

Speaker Bullets:
* Keep a pointer (or recompute) to know which case gave the maximum.
* Ties mean several equally good alignments.
```

```
================================================================================
SLIDE 3: Durbin's example, global
================================================================================
Topic: x = HEAGAWGHEE, y = PAWHEAE, BLOSUM50, d = -8

  score 1
  HEAGAWGHE-E
  --P-AW-HEAE

Speaker Bullets:
* Same as Durbin Figure 2.5; the notebook prints the full 11 x 8 table.
* Biopython PairwiseAligner (global, gap -8) also gives 1.
```

```
================================================================================
SLIDE 4: Local alignment (Smith-Waterman)
================================================================================
Topic: Add a fourth option: start fresh

  F(i,0) = F(0,j) = 0
  F(i,j) = max { 0, F(i-1,j-1) + s, F(i-1,j) + d, F(i,j-1) + d }
  answer: largest cell anywhere; traceback stops at a 0

  Durbin example: score 28,  AWGHE / AW-HE

Speaker Bullets:
* Works only if the expected score of random pairs is negative.
* Finds the best-scoring pair of substrings.
```

```
================================================================================
SLIDE 5: Repeated matches
================================================================================
Topic: Several local matches above a threshold T (x may repeat, y is matched in pieces)

  F(i,0) = max { F(i-1,0),  F(i-1,j) - T  for j = 1..m }
  F(i,j) = max { F(i,0), F(i-1,j-1) + s, F(i-1,j) + d, F(i,j-1) + d }

  Durbin example, T = 20: total 9

Speaker Bullets:
* Row 0 of the matrix is a "between matches" state.
* Each match contributes its score minus T.
```

```
================================================================================
SLIDE 6: Overlap (ends-free) alignment
================================================================================
Topic: Free end gaps on both sequences

  F(i,0) = F(0,j) = 0;  same recurrence as NW
  answer: max over the last row and last column

  Durbin example: 25

Speaker Bullets:
* For overlapping reads in assembly, or a short protein inside a longer one.
* Equivalent to Biopython global mode with end_gap_score = 0.
```

```
================================================================================
SLIDE 7: Globins, global vs local
================================================================================
Topic: BLOSUM62, linear gap -8

  pair          global   local
  HBA vs HBB     264      264
  HBA vs LGB2    -15       32

Speaker Bullets:
* HBA/HBB: the best local alignment already spans almost the whole length.
* HBA/LGB2: only part aligns well; the global score is dragged negative.
* Is 32 meaningful? Lectures 10-11.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* One recurrence; boundaries and the answer cell define the mode.
* O(nm) time and memory; linear-space versions in Lecture 9.
* Notebook U02_C2 checks each mode against Biopython; P1 asks you to write NW and SW.
```

---

## Detailed Technical Notes

### 1. Global alignment

Let F(i, j) be the best score of an alignment of x₁…x_i with y₁…y_j. The last column of such an alignment is (x_i, y_j), (x_i, –) or (–, y_j), and what precedes it must itself be optimal for the shorter prefixes. Hence

$$F(i,j) = \max\begin{cases} F(i-1,j-1) + s(x_i,y_j)\\ F(i-1,j) + d\\ F(i,j-1) + d\end{cases}$$

with F(i, 0) = i·d and F(0, j) = j·d (d is a negative score). The table has (n+1)(m+1) cells and each costs a constant, so time and memory are O(nm).

**Traceback.** From (n, m), move to whichever predecessor produced the value. A diagonal move emits (x_i, y_j); up emits (x_i, –); left emits (–, y_j). When several predecessors give the same value, each choice gives an optimal alignment; programs pick one by a fixed rule (our code prefers diagonal, then up).

### 2. Local alignment

Smith & Waterman (1981) add 0 to the maximum, so that an alignment may start at any cell; the answer is the largest F(i, j), and traceback ends at a cell with value 0. Two conditions are needed for meaningful local alignments: some s(a, b) > 0 (otherwise the empty alignment wins) and the expected score Σ q_a q_b s(a, b) < 0 (otherwise random sequences give long alignments).

### 3. Repeated matches and overlap alignments

Durbin §2.3 gives two more variants with the same inner recurrence:
- **Repeated matches** find several non-overlapping local matches between x and y, each scoring above T, by adding an unmatched state F(i, 0) that can jump to the end of any match at a cost of T. Durbin's example with T = 20 gives a total of 9.
- **Overlap matches** allow free gaps at both ends of both sequences: initialise row 0 and column 0 with zeros and take the maximum over the last row and last column. Durbin's example gives 25.

### 4. Checking implementations

The notebooks compare every implementation with Biopython's `PairwiseAligner`:
- `mode = "global"`, `open_gap_score = extend_gap_score = d` → NW;
- `mode = "local"` → SW;
- global with `end_gap_score = 0` → overlap.

Scores agree exactly (U02_C2). Comparing alignments, not just scores, is harder because of ties.

---

## Worked Example: first cells of Durbin's table

x = HEAGAWGHEE (rows), y = PAWHEAE (columns), BLOSUM50, d = –8.

Row 0: 0, –8, –16, –24, –32, –40, –48, –56. Column 0 likewise.

Cell (1,1), H vs P: s(H,P) = –2.
F(1,1) = max(0 – 2, –8 – 8, –8 – 8) = **–2** (diagonal).

Cell (1,2), H vs A: s(H,A) = –2.
F(1,2) = max(F(0,1) – 2, F(0,2) – 8, F(1,1) – 8) = max(–10, –24, –10) = **–10** (tie: diagonal and left).

Cell (2,2), E vs A: s(E,A) = –1.
F(2,2) = max(F(1,1) – 1, F(1,2) – 8, F(2,1) – 8) = max(–3, –18, –17) = **–3**, using F(2,1) = max(–8 + s(E,P) = –8 – 1, –16 – 8, –2 – 8) = –9.

The full table (printed in U02_C2) ends at F(10, 7) = 1.

For the local version the same cells become max(0, …): (1,1) = 0, (1,2) = 0; the maximum of the whole table is 28, at the cell for x₉ = E and y₅ = E, from which the traceback gives AWGHE / AW-HE.

---

## Formative In-Class Checks

### Question 1
**Prompt:** With match +1, mismatch –1, d = –2, compute the NW score of ACGT vs AGT and give the alignment.

**Model Answer:** Best alignment ACGT / A-GT: three matches (+3) and one gap (–2) = **+1**. The alternative ACGT / AGT- has A/A +1, C/G –1, G/T –1, gap –2 = –3.

### Question 2
**Prompt:** Why does Smith–Waterman start traceback at the maximum cell and stop at a zero?

**Model Answer:** Because the local alignment may end anywhere (the best end is the maximum cell) and may begin anywhere (a zero means "start a fresh alignment here": nothing before it raised the score).

### Question 3
**Prompt:** HBA vs LGB2 scores –15 globally and +32 locally (BLOSUM62, d = –8). What does the difference tell you?

**Model Answer:** Only part of the two sequences aligns with positive score; the ends and some internal regions are dissimilar, so forcing an end-to-end alignment costs 47 score units. For distantly related proteins a local alignment is the better question.

---

## Further Reading
- Durbin et al. (1998) §2.3.
- Needleman S.B., Wunsch C.D. (1970) *J. Mol. Biol.* 48:443–453.
- Smith T.F., Waterman M.S. (1981) *J. Mol. Biol.* 147:195–197.
