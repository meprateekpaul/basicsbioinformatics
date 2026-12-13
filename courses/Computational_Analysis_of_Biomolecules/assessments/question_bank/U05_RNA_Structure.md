# Question Bank — Unit 5: RNA Secondary Structure (L26–L30)

## Section A — Multiple-choice (15)

1. [LO6, L26] Which is NOT a canonical pair in secondary-structure prediction? (a) G–C (b) A–U (c) A–G (d) G–U
2. [LO6, L26] Pairs (2,20) and (10,30) together form (a) a pseudoknot (b) a multiloop (c) a bulge (d) a stem
3. [LO6, L26] The yeast tRNA-Phe cloverleaf (1EHZ) has how many secondary pairs? (a) 28 (b) 21 (c) 24 (d) 76
4. [LO6, L26] Nussinov maximises (a) stacking energy (b) the partition function (c) the number of base pairs (d) covariation
5. [LO6, L26] Nussinov time complexity: (a) O(n²) (b) O(n) (c) O(2ⁿ) (d) O(n³)
6. [LO6, L26] Sensitivity of a prediction = (a) TP / reference pairs (b) TP / predicted pairs (c) predicted / reference (d) 1 – PPV
7. [LO6, L27] Most of a helix's stability comes from (a) hairpin loops (b) stacking of adjacent pairs (c) dangling ends (d) the CCA tail
8. [LO6, L27] Turner 2004 5'GG/3'CC stacking energy is (a) +3.3 (b) –2.4 (c) –3.3 (d) –1.4 kcal/mol
9. [LO6, L27] GGGGAAACCCC as ((((...)))) in the reduced model: (a) –9.9 (b) –4.5 (c) +5.4 (d) –3.6
10. [LO6, L27] Zuker's matrix V(i,j) holds (a) the best energy with i paired to j (b) the number of pairs (c) pair probabilities (d) multiloop energies only
11. [LO6, L28] RNAfold's MFE for tRNA-Phe is (a) –24.13 (b) –13.7 (c) –23.7 (d) –22.40 kcal/mol
12. [LO6, L28] The ensemble free energy is always (a) equal to the MFE (b) higher than the MFE (c) lower than or equal to the MFE (d) positive
13. [LO6, L28] McCaskill's algorithm is the RNA analogue of (a) the forward algorithm (b) Viterbi (c) NJ (d) BLAST
14. [LO6, L29] Covariance models are (a) profile HMMs (b) profile SCFGs (c) substitution matrices (d) distance trees
15. [LO6, L29] Mutual information between two invariant columns is (a) 0 (b) 1 bit (c) 2 bits (d) undefined

**Answers:** 1 c · 2 a · 3 b · 4 c · 5 d · 6 a · 7 b · 8 c · 9 b · 10 a · 11 d · 12 c · 13 a · 14 b · 15 a

## Section B — Short answer and hand calculation (7)

1. [LO6, L26] Fill N(3,7), N(2,8), N(1,9) (1-based) for GGGAAAUCC. *Answer:* 1, 2, 3; structure (((...))).
2. [LO6, L26] Nussinov on tRNA-Phe: 28 pairs, 5 correct of 21. Sensitivity and PPV? *Answer:* 0.238, 0.179.
3. [LO6, L27] Energy of GCGCAAAAGCGC as ((((....)))) (stacks –3.4, –2.4, –3.4; hairpin 4 = +5.6). *Answer:* –3.6.
4. [LO6, L27] Energy of GGGAAAAUCCC as ((((...)))) (GC/GC –3.3 twice, GC/AU –2.4, hairpin 3 = +5.4). *Answer:* –3.6.
5. [LO6, L28] P(MFE) with E_MFE = –22.40, G = –24.13, RT = 0.61632. *Answer:* 0.060.
6. [LO6, L28] Probability ratio of two structures 1.0 kcal/mol apart at 37 °C. *Answer:* 5.07.
7. [LO6, L29] MI of columns (G,G,A,A) and (C,C,U,U). *Answer:* 1 bit.

## Section C — Long answer (2)

1. [LO6, L26–L28] Compare Nussinov, a reduced energy model and RNAfold on tRNA-Phe (sensitivity/PPV 0.24/0.18; 0.33/0.32; 1.0/1.0) and explain the differences in terms of the scoring model.
2. [LO6, L29] Explain covariation, SCFGs and covariance models; relate CYK/inside/outside to Viterbi/forward/backward; describe how Rfam/Infernal confirmed the tRNA cloverleaf (21 of 21 pairs) and what RF00005 MI values show (paired columns mean 1.24 bits vs 0.10 for random column pairs).
