# Question Bank — Unit 4: Phylogenetic Trees (L20–L25)

## Section A — Multiple-choice (15)

1. [LO5, L20] Unrooted binary trees for 6 taxa: (a) 15 (b) 945 (c) 105 (d) 720
2. [LO5, L20] Rooted binary trees for 4 taxa: (a) 15 (b) 3 (c) 12 (d) 24
3. [LO5, L20] In Newick, a number after ':' is (a) a branch length (b) a support value (c) a taxon ID (d) a rate
4. [LO5, L21] The Poisson distance for p = 0.375 is (a) 0.375 (b) 0.516 (c) 0.470 (d) 0.981
5. [LO5, L21] UPGMA assumes (a) additivity only (b) a molecular clock (c) parsimony (d) the LG model
6. [LO5, L21] The four-point condition characterises (a) ultrametric trees (b) bootstrap support (c) parsimony scores (d) additive distances
7. [LO5, L22] NJ joins the pair minimising (a) Q(i,j) = (n–2)d_ij – r_i – r_j (b) d_ij (c) r_i + r_j (d) the branch length
8. [LO5, L22] NJ on additive distances (a) recovers the true tree (b) always fails (c) needs a clock (d) returns a rooted tree
9. [LO5, L23] Fitch at a node with child sets {A,G} and {C}: (a) {A,G}, 0 (b) {}, 1 (c) {A,C,G}, +1 (d) {C}, +2
10. [LO5, L23] Parsimony-informative sites have (a) one state (b) at least two states each in at least two taxa (c) a gap (d) a unique state
11. [LO5, L23] Long-branch attraction groups (a) short branches (b) the outgroup with everything (c) sister taxa correctly (d) two fast-evolving lineages wrongly
12. [LO5, L24] Bootstrap support measures (a) robustness to resampling sites (b) probability the clade is true (c) the likelihood (d) the branch length
13. [LO5, L24] PhyML's log-likelihood for the cytochrome c data (LG) is about (a) –524.3 (b) –1756.7 (c) –6177.2 (d) –22.4
14. [LO5, L24] The Robinson–Foulds distance between the NJ and PhyML cytochrome c trees is (a) 0 (b) 20 (c) 32 (d) 6
15. [LO5, L25] TKF91 models (a) substitution rates only (b) insertions and deletions along a branch (c) RNA folding (d) bootstrap

**Answers:** 1 c · 2 a · 3 a · 4 c · 5 b · 6 d · 7 a · 8 a · 9 c · 10 b · 11 d · 12 a · 13 b · 14 d · 15 b

## Section B — Short answer and hand calculation (7)

1. [LO5, L21] p = 0.30: Poisson and Kimura distances. *Answer:* 0.357, 0.383.
2. [LO5, L21] UPGMA on d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7. *Answer:* (A,B) at 1.5; (AB,C) at 2.25; D joins at 3.67 → (D,(C,(A,B))).
3. [LO5, L22] Same matrix with NJ: r, Q values, first join, branch lengths. *Answer:* r = 14,16,16,22; Q(AB) = Q(CD) = –24 (others –22); join A,B: l_A = 1, l_B = 2; final ((A:1,B:2),(C:2,D:5)) with internal branch 1.
4. [LO5, L22] d_AB 5, AC 9, AD 9, BC 8, BD 8, CD 6: Q(A,B), Q(A,C), l_A, l_B. *Answer:* –34, –28, 3, 2.
5. [LO5, L23] Fitch length of ((human, chimp),(mouse, rat)) for AKVGT, AKVGS, SRIGT, SRLGT. *Answer:* 5.
6. [LO5, L23] Sankoff with transitions 1, transversions 2; leaves (A, G), (C, C). *Answer:* root costs A 3, C 3, G 3, T 4 → 3.
7. [LO5, L24] Bootstrap replicate from columns (5,1,1,4,3) of the four sequences in Q5. *Answer:* TAAGV, SAAGV, TSSGI, TSSGL.

## Section C — Long answer (2)

1. [LO5, L21–L22] Compare UPGMA and NJ: algorithms, assumptions, behaviour on the 4-taxon additive matrix, and on cytochrome c (RF to PhyML: UPGMA 20, NJ 6).
2. [LO5, L24] Explain the non-parametric bootstrap and what support does and does not mean, using the cytochrome c result that *Arabidopsis* + *Neurospora* has NJ support 97 % and PhyML 73.
