---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 6: Affine Gaps and Gotoh's Algorithm"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 6 — Affine Gaps and Gotoh's Algorithm
**Unit 2: Pairwise Alignment**
Syllabus topic: Dynamic programming with more complex models
Learning outcome: LO2 — Write and fill the affine-gap (Gotoh) recurrences.
Notes: `lectures/U02_Pairwise_Alignment/L06_Affine_Gaps_and_Gotoh.md`

---

## 1. Why linear gaps are wrong for proteins

```text
Topic: One indel event, several residues

  HBA lacks the D helix present in HBB: one multi-residue deletion
  linear:  gamma(g) = g d              5 residues, d = -8   -> -40
  affine:  gamma(g) = o + (g-1) e      o = -11, e = -1      -> -15
```

- Indel lengths in protein alignments roughly follow a geometric distribution after the first residue: an opening cost plus a per-residue cost fits.

---

## 2. General gap functions cost O(n^3)

```text
Topic: Durbin 2.4

  F(i,j) = max { F(i-1,j-1) + s,  max_k F(k,j) + gamma(i-k),  max_k F(i,k) + gamma(j-k) }
```

- For an arbitrary gamma, each cell looks back along its row and column.
- Affine gamma lets us remember "are we inside a gap?" instead: O(nm).

---

## 3. Gotoh's three matrices

```text
Topic: Biopython convention (o, e both negative; a gap of g scores o + (g-1)e)

  M(i,j) = s(xi,yj) + max { M, X, Y }(i-1, j-1)
  X(i,j) = max { M(i-1,j) + o,  X(i-1,j) + e,  Y(i-1,j) + o }     xi vs gap
  Y(i,j) = max { M(i,j-1) + o,  Y(i,j-1) + e,  X(i,j-1) + o }     yj vs gap
```

- M: last column is a pair; X: last column has a gap in y; Y: gap in x.
- Boundaries: M(0,0) = 0; X(i,0) = o + (i-1)e; Y(0,j) = o + (j-1)e; others -inf.
- Answer: max of the three at (n, m).

---

## 4. Worked example by hand

```text
Topic: ACCCTG vs ATG, match +2, mismatch -1, o = -4, e = -1

  best alignment   ACCCTG / A---TG     = 3 x 2 + (-4 -1 -1) = 0
  linear d = -4:   same alignment      = 6 - 12 = -6
```

- The final cell M(6,3) = 0; Biopython gives 0.
- The three tables are printed in the notes below.

---

## 5. Globins with affine gaps

```text
Topic: BLOSUM62, open -11, extend -1 (Biopython convention)

  pair          global   local
  HBA vs HBB     286      288
  HBA vs LGB2     15       39
```

- Our Gotoh equals Biopython in all four cases (U02_C3).
- Note: NCBI BLAST's "11/1" charges 11 + g, i.e. open -12 in this convention.

---

## 6. Reproducing EMBOSS Needle

```text
Topic: needle -gapopen 10 -gapextend 0.5 (EMBOSS 6.6.0)

  pair          EMBOSS   Biopython (end gaps free)   our Gotoh (end gaps charged)
  HBA vs HBB     292.5        292.5                       292.5
  HBA vs LGB2     40.5         40.5                        27.5
```

- Needle does not penalise end gaps by default.
- HBA/HBB has no end gaps, so the numbers coincide; HBA/LGB2 does.

---

## 7. Gap parameters change twilight-zone alignments

```text
Topic: HBA vs LGB2 local score over a grid of (open, extend)
```

- Cheaper gaps always give higher raw scores: compare raw scores only within one scoring system.
- For close pairs the alignment hardly changes; for distant pairs gaps move.

---

## 8. Summary

- Affine gaps: o + (g-1)e; three states; still O(nm).
- Know the convention of each tool before comparing numbers.
- Next lecture: the same three states as a finite-state machine and a pair HMM.

