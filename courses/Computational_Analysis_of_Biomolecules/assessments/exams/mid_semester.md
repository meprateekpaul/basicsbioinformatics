# CBBI-507 Mid-Semester Test — Units 1–2 (L1–L12)

**Time:** 90 minutes · **Marks:** 40 · Calculators allowed · BLOSUM62/BLOSUM50 extracts are printed at the end of the paper.

## Section A — 10 × 1 mark (MCQ)
1. Homology is (a) a percentage (b) common ancestry (c) a BLOSUM score (d) a structural similarity score
2. Prior P(loaded) = 0.01; after "666" the posterior is 0.214. The likelihood ratio is (a) 3 (b) 9 (c) 27 (d) 216
3. Laplace estimate of a residue seen 0 times in 142 (20 letters): (a) 0 (b) 0.0062 (c) 0.0070 (d) 0.05
4. β_CG for the course CpG model is (a) 1.782 (b) 0.157 (c) 0.272 (d) –0.760
5. Local alignment requires the expected score to be (a) positive (b) zero (c) negative (d) above T
6. Gotoh's three states M, X, Y represent (a) match/mismatch/gap (b) three sequences (c) three scoring matrices (d) last column a pair / gap in y / gap in x
7. Hirschberg reduces memory to (a) O(n + m) (b) O(nm) (c) O(n log m) (d) O(1)
8. Bit score S' = (λS – ln K)/ln 2; doubling the database (a) halves S' (b) doubles S' (c) leaves S' unchanged and doubles E (d) halves E
9. The extreme-value distribution matters because (a) scores are maxima over many alignments (b) gaps are affine (c) BLOSUM is symmetric (d) sequences are short
10. Lower BLOSUM numbers (e.g. BLOSUM45) are for (a) close relatives (b) distant relatives (c) DNA (d) RNA

## Section B — 4 × 5 marks
11. Fill the NW matrix for AGT vs ACGT (match +1, mismatch –1, gap –2); give the score and alignment.
12. Gotoh (match +2, mismatch –1, open –4, extend –1): for ACCCTG vs ATG give the optimal alignment and score, and compute the cost of the same alignment with a linear gap of –4.
13. Solve λ for match +1, mismatch –1 and uniform base frequencies; then compute the bit score of a raw score of 20 with K = 0.1.
14. A BLAST hit has 40 bits; query 142 residues, database 1.86 × 10⁸ residues. Compute E (textbook formula) and P. What happens to E if the database doubles?

## Section C — 1 × 10 marks (answer one)
15. Explain the BLOSUM procedure, apply it to the block AAI, AAL, ASL, GSV (no clustering) to obtain s_IL, and contrast BLOSUM with PAM.
16. Explain significance testing by shuffling. Using the HBA–LGB2 data (local score 39; 200 shuffles mean 29.5, SD 5.03), compute Z and the Gumbel P (moments fit), and discuss the conclusion with SSEARCH's E(1) = 0.032.
