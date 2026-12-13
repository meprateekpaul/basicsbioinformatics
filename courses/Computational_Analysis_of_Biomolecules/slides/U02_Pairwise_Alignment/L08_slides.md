---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 8: Heuristic Alignment: BLAST and FASTA"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 8 — Heuristic Alignment: BLAST and FASTA
**Unit 2: Pairwise Alignment**
Syllabus topic: Heuristic alignment algorithms
Learning outcome: LO2 — Explain banded and seed-and-extend (BLAST, FASTA) speed-ups and what each gives up.
Notes: `lectures/U02_Pairwise_Alignment/L08_Heuristic_Alignment_BLAST_and_FASTA.md`

---

## 1. The cost of exact search

```text
Topic: HBA (142 aa) against Swiss-Prot (NCBI copy, December 2026)

  488,044 sequences, 186,244,593 residues
  full Smith-Waterman: 142 x 1.86e8 = 2.6e10 DP cells per query
```

- Fast hardware can do this (SSEARCH, GPU SW), but not for millions of queries.
- Heuristics look only near promising short matches.

---

## 2. Banded DP

```text
Topic: Fill only cells with |i - j| <= w

  HBA (142) vs HBB (147), BLOSUM62, d = -8
  w = 2  -> -inf (end cell outside the band)
  w = 5, 10, 20 -> 264 (= full DP)
```

- Time O(w n). Exact only if the optimal path stays inside the band.
- The band must at least cover the length difference |n - m|.

---

## 3. FASTA: k-tuples and diagonals

```text
Topic: Pearson & Lipman (1988)

  HBA vs HBB, exact k-tuple hits per diagonal (j - i):
  ktup 1: 1541 hits on 261 diagonals, best +5 (44 hits)
  ktup 2:  141 hits on  87 diagonals, best +5 (18 hits)
  ktup 3:   16 hits on  10 diagonals, best +5 (6 hits)
```

- Steps: hits -> best diagonal regions (init1) -> join regions (initn) -> banded SW around the best (opt).
- Larger k: faster, fewer random hits, less sensitive.

---

## 4. BLAST: neighbourhood words

```text
Topic: Altschul et al. (1990); words of length 3 scoring >= T (BLOSUM62)

  query word PQG (self-score 18)
  T = 11: 21 words    T = 13: 9 words    T = 15: 2 words
```

- blastp seeds on similar words, not only identical ones.
- Lower T: more seeds, more sensitive, slower.

---

## 5. Two-hit seeding and X-drop extension

```text
Topic: From seed to HSP

  two hits on the same diagonal within A residues -> extend
  extend without gaps until score drops X below its best

  seed HGK (HBA 59 / HBB 64):
  X = 2: 140 over 55 residues;  X = 5, 10, 20: 196 over 83 residues
```

- Too small an X stops inside a real but noisy region.
- Gapped extension (X-drop DP) runs only from high-scoring ungapped HSPs.

---

## 6. What heuristics give up

```text
Topic: Sensitivity for speed
```

- A homologue with no word scoring >= T in the right place is never found.
- Twilight-zone homologues (like LGB2 vs HBA) are where BLAST misses most.
- SSEARCH (full SW) is the reference for sensitivity; profile methods do better still.

---

## 7. Spaced seeds and modern variants

```text
Topic: PatternHunter, DIAMOND, MMseqs2

  spaced seed 111010010100110111: hits need matches only at the 1s
```

- Spaced seeds are more sensitive than contiguous words at the same speed.
- DIAMOND and MMseqs2 search billions of proteins with reduced alphabets and spaced k-mers.

---

## 8. Summary

- Banding: exact if the path fits.
- FASTA: k-tuple diagonals -> banded SW.
- BLAST: neighbourhood words, two hits, X-drop, gapped extension.
- S06: read your BLASTp report with these steps in mind.

