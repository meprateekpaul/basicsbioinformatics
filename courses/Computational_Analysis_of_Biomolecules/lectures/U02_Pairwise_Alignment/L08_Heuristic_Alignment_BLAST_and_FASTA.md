# Lecture 8 — Heuristic Alignment: BLAST and FASTA

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Heuristic alignment algorithms
**Primary Learning Outcome:** LO2 — Explain banded and seed-and-extend (BLAST, FASTA) speed-ups and what each gives up.
**Textbook:** Durbin et al. (1998) §2.5
**Notebook / Practical:** U02_C4_Heuristics_and_Linear_Space · S06 BLASTp

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: The cost of exact search
================================================================================
Topic: HBA (142 aa) against Swiss-Prot (NCBI copy, December 2026)

  488,044 sequences, 186,244,593 residues
  full Smith-Waterman: 142 x 1.86e8 = 2.6e10 DP cells per query

Speaker Bullets:
* Fast hardware can do this (SSEARCH, GPU SW), but not for millions of queries.
* Heuristics look only near promising short matches.
```

```
================================================================================
SLIDE 2: Banded DP
================================================================================
Topic: Fill only cells with |i - j| <= w

  HBA (142) vs HBB (147), BLOSUM62, d = -8
  w = 2  -> -inf (end cell outside the band)
  w = 5, 10, 20 -> 264 (= full DP)

Speaker Bullets:
* Time O(w n). Exact only if the optimal path stays inside the band.
* The band must at least cover the length difference |n - m|.
```

```
================================================================================
SLIDE 3: FASTA: k-tuples and diagonals
================================================================================
Topic: Pearson & Lipman (1988)

  HBA vs HBB, exact k-tuple hits per diagonal (j - i):
  ktup 1: 1541 hits on 261 diagonals, best +5 (44 hits)
  ktup 2:  141 hits on  87 diagonals, best +5 (18 hits)
  ktup 3:   16 hits on  10 diagonals, best +5 (6 hits)

Speaker Bullets:
* Steps: hits -> best diagonal regions (init1) -> join regions (initn)
  -> banded SW around the best (opt).
* Larger k: faster, fewer random hits, less sensitive.
```

```
================================================================================
SLIDE 4: BLAST: neighbourhood words
================================================================================
Topic: Altschul et al. (1990); words of length 3 scoring >= T (BLOSUM62)

  query word PQG (self-score 18)
  T = 11: 21 words    T = 13: 9 words    T = 15: 2 words

Speaker Bullets:
* blastp seeds on similar words, not only identical ones.
* Lower T: more seeds, more sensitive, slower.
```

```
================================================================================
SLIDE 5: Two-hit seeding and X-drop extension
================================================================================
Topic: From seed to HSP

  two hits on the same diagonal within A residues -> extend
  extend without gaps until score drops X below its best

  seed HGK (HBA 59 / HBB 64):
  X = 2: 140 over 55 residues;  X = 5, 10, 20: 196 over 83 residues

Speaker Bullets:
* Too small an X stops inside a real but noisy region.
* Gapped extension (X-drop DP) runs only from high-scoring ungapped HSPs.
```

```
================================================================================
SLIDE 6: What heuristics give up
================================================================================
Topic: Sensitivity for speed

Speaker Bullets:
* A homologue with no word scoring >= T in the right place is never found.
* Twilight-zone homologues (like LGB2 vs HBA) are where BLAST misses most.
* SSEARCH (full SW) is the reference for sensitivity; profile methods do better still.
```

```
================================================================================
SLIDE 7: Spaced seeds and modern variants
================================================================================
Topic: PatternHunter, DIAMOND, MMseqs2

  spaced seed 111010010100110111: hits need matches only at the 1s

Speaker Bullets:
* Spaced seeds are more sensitive than contiguous words at the same speed.
* DIAMOND and MMseqs2 search billions of proteins with reduced alphabets and
  spaced k-mers.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Banding: exact if the path fits.
* FASTA: k-tuple diagonals -> banded SW.
* BLAST: neighbourhood words, two hits, X-drop, gapped extension.
* S06: read your BLASTp report with these steps in mind.
```

---

## Detailed Technical Notes

### 1. Banded dynamic programming

If two sequences are similar and of similar length, the optimal path stays near the main diagonal. Restricting the DP to |i – j| ≤ w gives O(wn) time. The end cell (n, m) lies on diagonal m – n, so w must be at least |n – m| for any global alignment to exist: for HBA (142) and HBB (147), w = 2 gives no alignment, and w ≥ 5 already reproduces the full-DP score of 264. In general banding is exact only if the optimal path fits; FASTA centres a band on its best diagonal.

### 2. FASTA (Pearson & Lipman 1988)

1. Build a lookup table of all k-tuples in the query (ktup 2 for proteins, 6 for DNA by default).
2. For each database sequence, find exact k-tuple matches and count them per diagonal.
3. Rescore the ten best diagonal regions with the substitution matrix (best = **init1**).
4. Join compatible regions allowing gaps (**initn**).
5. Run banded Smith–Waterman around the best region (**opt**).
6. Estimate significance from the distribution of opt scores in the database (FASTA fits the extreme-value parameters to the scores of unrelated sequences it sees during the search).

For HBA vs HBB the best ktup-2 diagonal is +5 with 18 hits: over the C-terminal part of the proteins residue i of HBA lies opposite residue i + 5 of HBB, because HBB's five extra residues sit near the N-terminus and the D helix.

### 3. BLAST (Altschul et al. 1990, 1997)

1. **Words.** For every position of the query, list all words of length W (3 for proteins) scoring at least T against the query word. For PQG: 21 words at T = 11, 9 at T = 13, 2 at T = 15 (PQG and PEG).
2. **Scan.** Find database positions matching any listed word (a finite automaton or lookup table).
3. **Two-hit rule (BLAST 2).** Extend only when two non-overlapping hits fall on the same diagonal within a window A (40 residues). This lets T be lowered without many more extensions.
4. **Ungapped X-drop extension.** Extend in both directions, tracking the best score; stop when the running score falls more than X below it. The result is a high-scoring segment pair (HSP).
5. **Gapped extension.** For HSPs above a threshold, run an X-drop gapped DP from a seed point.
6. **Statistics.** Report bit scores and E-values from λ and K pre-computed for the matrix and gap costs (Lecture 10).

### 4. What is lost

A heuristic misses a homologue when no seed falls in the right place. For divergent pairs, conserved stretches are short and similarity is spread out, so there may be no three-residue word scoring ≥ T. SSEARCH (full Smith–Waterman with FASTA's statistics) shows how much is missed. In S07 the FASTA and SSEARCH hit lists for LGB2 against the 90-sequence course library are compared directly.

---

## Worked Example: a neighbourhood word

Query word PQG; candidate word PEG. BLOSUM62: s(P,P) = 7, s(Q,E) = 2, s(G,G) = 6. Total = **15**, so PEG is in the neighbourhood at T = 11, 13 and 15. Candidate PRG: 7 + s(Q,R) = 1 + 6 = **14**: in the list at T = 11 and 13, not at 15.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why must the band width for a global alignment of sequences of lengths 142 and 147 be at least 5?

**Model Answer:** The end cell (142, 147) lies on diagonal j – i = 5. Cells outside |i – j| ≤ w are not computed, so with w < 5 the end cell cannot be reached and no global alignment exists.

### Question 2
**Prompt:** What is the effect of raising BLAST's T from 11 to 13?

**Model Answer:** Fewer neighbourhood words (21 → 9 for PQG), so fewer seeds and extensions: faster but less sensitive. Distant homologues whose best words score 11–12 are lost.

### Question 3
**Prompt:** FASTA with ktup = 1 vs ktup = 3 on HBA vs HBB: which finds more hits, and which is faster?

**Model Answer:** ktup 1 finds far more hits (1541 vs 16) and is more sensitive; ktup 3 is faster because it processes and rescores far fewer hits.

---

## Further Reading
- Durbin et al. (1998) §2.5.
- Altschul S.F. et al. (1990) Basic local alignment search tool. *J. Mol. Biol.* 215:403–410.
- Altschul S.F. et al. (1997) Gapped BLAST and PSI-BLAST. *Nucleic Acids Res.* 25:3389–3402.
- Pearson W.R., Lipman D.J. (1988) Improved tools for biological sequence comparison. *PNAS* 85:2444–2448.
