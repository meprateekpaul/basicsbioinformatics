---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 5: Alignment Algorithms"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 5 — Alignment Algorithms
**Unit 2: Pairwise Alignment**
Syllabus topic: Alignment algorithms
Learning outcome: LO2 — Write the recurrences for global, local, overlap and repeated-match alignment and fill them by hand.
Notes: `lectures/U02_Pairwise_Alignment/L05_Alignment_Algorithms.md`

---

## 1. Dynamic programming in one sentence

```text
Topic: The best alignment of two prefixes ends in one of three ways

  x1..xi aligned to y1..yj ends with:
   (xi, yj)   or   (xi, -)   or   (-, yj)
```

- So F(i,j) depends only on F(i-1,j-1), F(i-1,j), F(i,j-1).
- Fill the table once: O(nm) time instead of ~10^59 alignments.

---

## 2. Global alignment (Needleman-Wunsch)

```text
Topic: Recurrence and boundaries (linear gap d < 0 as a score)

  F(0,0) = 0,  F(i,0) = i d,  F(0,j) = j d
  F(i,j) = max { F(i-1,j-1) + s(xi,yj),  F(i-1,j) + d,  F(i,j-1) + d }
  answer: F(n,m); traceback from (n,m) to (0,0)
```

- Keep a pointer (or recompute) to know which case gave the maximum.
- Ties mean several equally good alignments.

---

## 3. Durbin's example, global

```text
Topic: x = HEAGAWGHEE, y = PAWHEAE, BLOSUM50, d = -8

  score 1
  HEAGAWGHE-E
  --P-AW-HEAE
```

- Same as Durbin Figure 2.5; the notebook prints the full 11 x 8 table.
- Biopython PairwiseAligner (global, gap -8) also gives 1.

---

## 4. Local alignment (Smith-Waterman)

```text
Topic: Add a fourth option: start fresh

  F(i,0) = F(0,j) = 0
  F(i,j) = max { 0, F(i-1,j-1) + s, F(i-1,j) + d, F(i,j-1) + d }
  answer: largest cell anywhere; traceback stops at a 0

  Durbin example: score 28,  AWGHE / AW-HE
```

- Works only if the expected score of random pairs is negative.
- Finds the best-scoring pair of substrings.

---

## 5. Repeated matches

```text
Topic: Several local matches above a threshold T (x may repeat, y is matched in pieces)

  F(i,0) = max { F(i-1,0),  F(i-1,j) - T  for j = 1..m }
  F(i,j) = max { F(i,0), F(i-1,j-1) + s, F(i-1,j) + d, F(i,j-1) + d }

  Durbin example, T = 20: total 9
```

- Row 0 of the matrix is a "between matches" state.
- Each match contributes its score minus T.

---

## 6. Overlap (ends-free) alignment

```text
Topic: Free end gaps on both sequences

  F(i,0) = F(0,j) = 0;  same recurrence as NW
  answer: max over the last row and last column

  Durbin example: 25
```

- For overlapping reads in assembly, or a short protein inside a longer one.
- Equivalent to Biopython global mode with end_gap_score = 0.

---

## 7. Globins, global vs local

```text
Topic: BLOSUM62, linear gap -8

  pair          global   local
  HBA vs HBB     264      264
  HBA vs LGB2    -15       32
```

- HBA/HBB: the best local alignment already spans almost the whole length.
- HBA/LGB2: only part aligns well; the global score is dragged negative.
- Is 32 meaningful? Lectures 10-11.

---

## 8. Summary

- One recurrence; boundaries and the answer cell define the mode.
- O(nm) time and memory; linear-space versions in Lecture 9.
- Notebook U02_C2 checks each mode against Biopython; P1 asks you to write NW and SW.

