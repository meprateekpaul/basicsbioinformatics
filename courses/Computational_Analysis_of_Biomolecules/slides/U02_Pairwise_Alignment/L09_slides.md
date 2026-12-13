---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 9: Linear-Space Alignment"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 9 — Linear-Space Alignment
**Unit 2: Pairwise Alignment**
Syllabus topic: Linear space alignments
Learning outcome: LO2 — Explain how Hirschberg's divide-and-conquer recovers an optimal alignment in O(n + m) memory.
Notes: `lectures/U02_Pairwise_Alignment/L09_Linear_Space_Alignment.md`

---

## 1. Memory, not time, is the limit

```text
Topic: Full DP stores (n+1)(m+1) cells

  HBA x HBB: 143 x 148 = 21,164 cells          (trivial)
  titin x titin (~35,000 aa): ~1.2e9 cells      (gigabytes with pointers)
  two bacterial genomes (5 Mb): 2.5e13 cells     (impossible)
```

- Time O(nm) is often acceptable; storing the whole table is not.

---

## 2. The score needs only two rows

```text
Topic: Row i depends only on row i-1

  prev = row i-1;  cur = row i;  swap;  repeat
```

- Score in O(m) memory. But traceback needs the whole table... or does it?

---

## 3. Hirschberg's idea

```text
Topic: Where does the optimal path cross the middle row?

  mid = n/2
  forward:  F(mid, j)  for all j   (top half, two rows)
  backward: B(mid, j)  for all j   (bottom half on reversed sequences)
  split = argmax_j  F(mid, j) + B(mid, j)
```

- F + B at the split equals the optimal score.
- Recurse on (x[:mid], y[:split]) and (x[mid:], y[split:]).

---

## 4. Durbin's example

```text
Topic: HEAGAWGHEE / PAWHEAE, BLOSUM50, d = -8; mid = 5 (after HEAGA)

  j:        0    1    2    3    4    5    6    7
  forward -40  -33  -20  -15   -9   -9  -11  -12
  sum     -35  -20    1  -17  -20  -27  -37  -52

  split = 2: HEAGA aligns with PA, WGHEE with WHEAE; 1 = NW score
```

- The best path passes row 5 at column 2.

---

## 5. Cost

```text
Topic: Time about 2 nm, memory O(n + m)
```

- Each level of recursion does half the area of the previous one: nm + nm/2 + nm/4 + ... = 2nm.
- Myers & Miller (1988) extended it to affine gaps.

---

## 6. In practice

- EMBOSS stretcher is the linear-space version of needle.
- Our hirschberg() gives an alignment with exactly the NW score (264 for HBA/HBB).
- Banding and linear space combine in genome aligners.

---

## 7. Summary

- Score: two rows. Alignment: divide and conquer at the middle row.
- Same answer as full DP; twice the arithmetic; linear memory.

