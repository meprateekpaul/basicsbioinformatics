# Question Bank — Unit 2: Pairwise Alignment (L4–L12)

LO tags as in `SYLLABUS.md`. Numbers computed with `builder/algos.py`, Biopython 1.88 or the saved tool outputs in `data/expected/`.

## Section A — Multiple-choice (18)

1. [LO3, L4] BLOSUM62 scores are in (a) bits (b) nats (c) half-bits (d) percent
2. [LO3, L4] s(W,W) = 11 in BLOSUM62 means W–W pairs are about how many times more frequent than chance? (a) 11 (b) 2.8 (c) 22 (d) 45
3. [LO3, L4] The expected score of BLOSUM62 on the course background is (a) –0.93 (b) 0 (c) +0.55 (d) –11
4. [LO2, L5] Smith–Waterman differs from Needleman–Wunsch by (a) affine gaps (b) a 0 option, maximum anywhere, traceback to 0 (c) a band (d) using BLOSUM50
5. [LO2, L5] For HEAGAWGHEE vs PAWHEAE (BLOSUM50, d = –8), the global score is (a) 28 (b) 25 (c) 1 (d) 9
6. [LO2, L5] Overlap (ends-free) alignment is computed by (a) zero first row/column and max over last row/column (b) zero first row only (c) adding 0 to every cell (d) a threshold T
7. [LO2, L6] Gotoh's algorithm uses (a) one matrix (b) two matrices (c) four matrices (d) three matrices
8. [LO2, L6] In Biopython's convention (open –11, extend –1) a 3-residue gap scores (a) –13 (b) –33 (c) –14 (d) –12
9. [LO2, L6] NCBI BLAST's "existence 11, extension 1" charges a 1-residue gap (a) 11 (b) 12 (c) 10 (d) 1
10. [LO2, L7] In a pair HMM the gap-extension score is (a) –log ε (b) log δ (c) log(1–2δ) (d) s(a,b)
11. [LO2, L8] Lowering BLAST's T (a) speeds the search (b) changes λ (c) increases the number of seed words and sensitivity (d) has no effect
12. [LO2, L8] For HBA (142) vs HBB (147) a banded global alignment needs band width at least (a) 1 (b) 3 (c) 10 (d) 5
13. [LO2, L9] Hirschberg's algorithm finds (a) the column where an optimal path crosses the middle row (b) the best diagonal (c) the X-drop point (d) the band width
14. [LO3, L10] λ solves (a) Σ q_a q_b s_ab = 0 (b) Σ q_a q_b e^{λ s_ab} = 1 (c) λ = ln 2 (d) Σ s_ab = 1
15. [LO3, L10] For match +1, mismatch –1, uniform DNA, λ = (a) ln 2 (b) 1 (c) ln 3 (d) ln 4
16. [LO3, L11] The null distribution of maximal local scores is (a) normal (b) Poisson (c) uniform (d) Gumbel (extreme value)
17. [LO3, L12] BLOSUM62 clusters sequences at (a) 62 % identity (b) 62 PAM (c) 62 blocks (d) E = 62
18. [LO3, L12] PAM250 = (a) 250 × PAM1 scores (b) (PAM1 mutation matrix)^250 (c) BLOSUM250 (d) PAM1 clustered at 250 %

**Answers:** 1 c · 2 d · 3 a · 4 b · 5 c · 6 a · 7 d · 8 a · 9 b · 10 a · 11 c · 12 d · 13 a · 14 b · 15 c · 16 d · 17 a · 18 b

## Section B — Short answer and hand calculation (8)

1. [LO2, L5] Fill F(1,1), F(1,2), F(2,1), F(2,2) for x = HE…, y = PA… (BLOSUM50, d = –8).
   *Answer:* F(1,1) = –2; F(1,2) = –10; F(2,1) = –9; F(2,2) = –3.
2. [LO2, L5] NW score of ACGT vs AGT (match +1, mismatch –1, d = –2).
   *Answer:* +1 (ACGT / A-GT).
3. [LO2, L6] Gotoh: ACCCTG vs ATG, match +2, mismatch –1, open –4, extend –1. Give the optimal score and alignment; compare with linear d = –4.
   *Answer:* 0, ACCCTG / A---TG; linear: –6 for the same alignment.
4. [LO2, L6] Compute X(2,1) and Y(2,1) for the same example (M(1,1) = 2, X(1,1) = –8, Y(1,1) = –8, X(2,0) = –5).
   *Answer:* X(2,1) = max(2–4, –8–1, –8–4) = –2; Y(2,1) = max(–∞, –∞, –5–4) = –9.
5. [LO2, L8] List the BLOSUM62 neighbourhood of PQG at T = 15.
   *Answer:* PQG (18) and PEG (15).
6. [LO3, L10] BLAST: S = 733, λ = 0.267, K = 0.041. Bit score?
   *Answer:* (195.71 + 3.194)/0.6931 = 287.0.
7. [LO3, L11] 200 shuffles: mean 29.54, SD 5.03; observed 39. Give Z and the Gumbel λ, μ by moments.
   *Answer:* Z = 1.88; λ = π/(5.03√6) = 0.255; μ = 29.54 – 0.5772/0.255 = 27.28.
8. [LO3, L12] q_IL = 0.0120, p_I = 0.068, p_L = 0.099: BLOSUM-style score in half-bits?
   *Answer:* e = 0.01346; 2 log₂(0.891) = –0.33 → 0.

## Section C — Long answer (3)

1. [LO2, L5–L6] Write the Gotoh recurrences (global) with boundary conditions, explain each state, and show how EMBOSS Needle's 292.5 for HBA vs HBB was reproduced (end gaps free; Biopython open –10, extend –0.5). Why does HBA vs LGB2 give 40.5 in Needle but 27.5 in a textbook Gotoh?
2. [LO3, L10–L11] Explain the Karlin–Altschul result, derive λ for +1/–1 DNA, define bit score and E, and use the HBA–LGB2 example (local score 39; shuffles P ≈ 0.049; SSEARCH E(1) = 0.032) to argue whether the pair is demonstrably homologous by sequence alone.
3. [LO3, L12] Describe the BLOSUM procedure and apply it to the block AAI, AAL, ASL, GSV (no clustering): compute q_IL, p_I, p_L and s_IL.
   *Answer:* 18 pairs; q_IL = 2/18 = 0.111, p_I = 0.083, p_L = 0.167, e = 0.0278, s = round(2 log₂ 4) = 4.
