# CBBI-507 End-Semester Examination — All units (weighted to Units 3–5)

**Time:** 3 hours · **Marks:** 60 · Answer all of Section A and B, and two of Section C.

## Section A — 10 × 1 mark
1. Expected score of a log-odds matrix is (a) zero (b) positive (c) undefined (d) negative
2. Exact DP for 5 sequences: predecessors per cell (a) 5 (b) 10 (c) 31 (d) 32
3. ClustalW's guide tree is built by (a) UPGMA (b) neighbour joining (c) maximum likelihood (d) parsimony
4. Viterbi and forward differ by (a) max vs sum (b) logs vs probabilities (c) states (d) emissions
5. Baum–Welch never decreases (a) the Viterbi score (b) the number of states (c) the log-likelihood of the training data (d) the posterior of state 1
6. The PF00042 HMMER model found how many of the 8 control proteins in the course library? (a) 0 (b) 1 (c) 4 (d) 8
7. Unrooted binary trees for 10 taxa: (a) 945 (b) 2 027 025 (c) 34 459 425 (d) 10!
8. NJ needs (a) a molecular clock (b) additive or near-additive distances (c) an outgroup (d) bootstrap
9. Nussinov on tRNA-Phe predicts 28 pairs; the cloverleaf has (a) 21 (b) 28 (c) 7 (d) 76
10. A covariance model is to RNA what a ___ is to proteins. (a) substitution matrix (b) guide tree (c) profile HMM (d) dot plot

## Section B — 5 × 4 marks
11. SP score of columns (L, L, I, V) and (L, L, –, V) (BLOSUM62: LL 4, LI 2, LV 1, IV 3; gap –8).
12. Casino HMM: P("66") by the forward algorithm, and the Viterbi path.
13. NJ: d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7 — Q values, first join, branch lengths of the joined pair; is the matrix additive (four-point condition)?
14. Fitch length of ((human, chimp), (mouse, rat)) for AKVGT, AKVGS, SRIGT, SRLGT; which sites are informative?
15. Energy of GGGGAAACCCC as ((((...)))) with stack GC/GC = –3.3 and hairpin(3) = +5.4; then P(MFE) for E_MFE = –22.40, G = –24.13, RT = 0.61632.

## Section C — 2 × 15 marks (choose two)
16. Profile HMMs: architecture, estimation from an MSA, Viterbi recurrences, scoring against a null model; explain the LGB2 result (pairwise E(1) 0.032 vs profile E 3.4 × 10⁻²⁸).
17. Trees: compare UPGMA, NJ, parsimony and ML; describe the bootstrap; discuss the cytochrome c results (RF NJ–ML 6; *Arabidopsis*–*Neurospora* supported 97/73).
18. RNA: Nussinov vs Zuker vs McCaskill vs covariance models, with the tRNA-Phe numbers (sensitivity/PPV 0.24/0.18, 0.33/0.32, 1.0/1.0; MFE frequency 0.061, diversity 23.4).
