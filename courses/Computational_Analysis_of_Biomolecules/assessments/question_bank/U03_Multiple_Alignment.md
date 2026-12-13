# Question Bank — Unit 3: Multiple Alignment, HMMs and Profile HMMs (L13–L19)

## Section A — Multiple-choice (15)

1. [LO4, L13] A column of 5 sequences contributes how many SP pair scores? (a) 5 (b) 10 (c) 20 (d) 25
2. [LO4, L13] SP scores over-weight (a) closely related, redundant sequences (b) gaps (c) the first sequence (d) long sequences
3. [LO4, L13] The entropy of an invariant column is (a) 4.32 bits (b) 1 bit (c) 0 (d) undefined
4. [LO4, L14] Exact DP for N sequences of length L costs (a) O(NL²) (b) O(2^N L^N) (c) O(N²L) (d) O(L log L)
5. [LO4, L14] Each cell in 3-sequence DP has how many predecessors? (a) 3 (b) 6 (c) 8 (d) 7
6. [LO4, L15] "Once a gap, always a gap" describes (a) progressive alignment (b) Viterbi (c) BLAST (d) Hirschberg
7. [LO4, L15] The first pair merged among the nine human globins is (a) HBA–HBZ (b) MB–NGB (c) HBB–HBD (d) HBG1–HBE
8. [LO4, L15] MUSCLE improves on plain progressive alignment by (a) iterative refinement (b) exact DP (c) Nussinov (d) bootstrap
9. [LO4, L16] Viterbi computes (a) P(x) (b) the most probable state path (c) posteriors (d) new parameters
10. [LO4, L17] The forward algorithm replaces Viterbi's max by (a) min (b) product (c) sum (d) average
11. [LO4, L17] Posterior decoding maximises (a) the expected number of correctly labelled positions (b) P(x, π) (c) P(x) (d) the likelihood of parameters
12. [LO4, L17] Baum–Welch is an instance of (a) dynamic programming only (b) Gibbs sampling (c) the EM algorithm (d) Newton's method
13. [LO4, L18] Delete states in a profile HMM (a) emit at background (b) are silent (c) emit pairs (d) end the model
14. [LO4, L18] HMMER's model of PF00042 seed has LENG (a) 141 (b) 118 (c) 73 (d) 117
15. [LO4, L19] Columns with ≥ 50 % gaps usually become (a) insert columns (b) match states (c) delete states only (d) begin states

**Answers:** 1 b · 2 a · 3 c · 4 b · 5 d · 6 a · 7 c · 8 a · 9 b · 10 c · 11 a · 12 c · 13 b · 14 d · 15 a

## Section B — Short answer and hand calculation (7)

1. [LO4, L13] SP of column (L, L, I, V) with BLOSUM62. *Answer:* 4 + 2·2 + 1·2 + 3 = 13.
2. [LO4, L13] SP of (L, L, –, V), gap –8. *Answer:* 4 – 16 + 2 – 8 = –18.
3. [LO4, L13] Entropy of H,H,H,H,H,H,N,Q. *Answer:* 1.061 bits.
4. [LO4, L14] Cell (1,1,1) for H, P, H (BLOSUM62). *Answer:* –2 + 8 – 2 = 4.
5. [LO4, L16] Viterbi for rolls 2, 6, 6 (casino): give v_F and v_L at each roll and the path. *Answer:* (0.0833, 0.05), (0.01319, 0.0225), (0.002089, 0.010125); LLL.
6. [LO4, L17] P("66") by forward. *Answer:* 0.1319.
7. [LO4, L18] A match column has V×5, F, I (7 rows). Laplace e(V)? *Answer:* 6/27 = 0.222.

## Section C — Long answer (2)

1. [LO4, L13–L15] Compare Clustal Omega, ClustalW 2.1 and MUSCLE on the nine human globins (SP 4689, 5117, 5014; toy progressive 5378). Explain what SP measures, why the toy scores highest, and how you would judge alignment quality instead.
2. [LO4, L16–L18] Describe a profile HMM (states, transitions, emissions), how it is estimated from an MSA, how a sequence is scored, and why it found LGB2 with E = 3.4 × 10⁻²⁸ when SSEARCH gave E(1) = 0.032.
