# Assignment 1 — Align, Score and Test (5 %)

**Issued:** week 6 · **Due:** week 9 · **LO2, LO3, LO7** · Individual work

Each student receives one row of `variants/variants.tsv` from the instructor: two globin domains from the Pfam PF00042 seed (`x`, `y`, gaps removed), a gap scheme (open, extend in Biopython's convention: a gap of g residues scores open + (g–1)·extend), and a hand sub-problem (`hand_x` = first 6 residues of x, `hand_y` = first 5 of y). Scoring matrix: BLOSUM62 throughout.

## Tasks

1. **By hand (4 marks).** Fill the three Gotoh matrices M, X, Y (global, with the boundary conditions of Lecture 6) for `hand_x` (rows) and `hand_y` (columns). Report M, X and Y in the end cell, the optimal score, and one optimal alignment by traceback. Scan or photograph your tables.
2. **Your code (3 marks).** Run your own Gotoh (from U02_C3 / U02_P1) on the hand sub-problem and on the full pair (global and local). Show that your numbers equal Biopython `PairwiseAligner` with the same settings.
3. **The tool (2 marks).** Run EMBOSS Needle at EBI on the full pair with gap open = –open, extend = –extend. Explain any difference from your global score (end gaps).
4. **Significance (4 marks).** Shuffle y 200 times, compute local scores, report mean, SD, Z, a Gumbel fit by moments and P(S ≥ observed). Plot the histogram with the fitted density and the observed score.
5. **Interpretation (2 marks).** In at most 150 words: is this pair demonstrably homologous from the pairwise evidence alone? What would you do next?

**Submit:** one notebook (`A1_<roll>.ipynb`) that runs top to bottom in under 2 minutes, plus the hand tables. Marks: 15, scaled to 5 %.

## Marking
The instructor's key (`variants/marking_key.md`, regenerated with `python assessments/assignment_1/make_variants.py`) gives the exact hand answer and full scores for each variant; shuffle statistics vary with the random seed, so method and plausibility are marked, not the exact digits.
