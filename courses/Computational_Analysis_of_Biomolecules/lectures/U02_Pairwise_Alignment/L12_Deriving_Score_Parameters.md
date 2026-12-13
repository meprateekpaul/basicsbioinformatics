# Lecture 12 — Deriving Score Parameters from Alignment Data

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Deriving score parameters from alignment data
**Primary Learning Outcome:** LO3 — Derive a substitution matrix from aligned data.
**Textbook:** Durbin et al. (1998) §2.8
**Notebook / Practical:** U02_C6_Deriving_Score_Parameters · S08 Deriving substitution scores

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Where do the numbers come from?
================================================================================
Topic: Count pairs in trusted alignments, compare with chance

  s(a,b) = (1/lambda) log ( q_ab / e_ab )      q observed, e expected

Speaker Bullets:
* Two classic recipes: PAM (Dayhoff 1978) and BLOSUM (Henikoff 1992).
* They differ in which alignments are counted and how distance is handled.
```

```
================================================================================
SLIDE 2: PAM: extrapolate from close relatives
================================================================================
Topic: PAM1 = 1 accepted point mutation per 100 residues

  PAM-n mutation matrix = (PAM1)^n
  toy 4-letter PAM1 (stay 0.99): identity 0.990, 0.633, 0.446, 0.276
                                 at PAM 1, 50, 100, 250

Speaker Bullets:
* Counts from alignments > 85 % identical, then a Markov chain extrapolation.
* PAM250: 250 changes per 100 sites, yet ~28 % identity remains in the toy
  (about 20 % for real proteins): multiple hits.
```

```
================================================================================
SLIDE 3: BLOSUM: count distant blocks directly
================================================================================
Topic: Henikoff & Henikoff (1992), ~2000 ungapped blocks (BLOCKS database)

  1. cluster sequences >= L % identical; each cluster counts as one
  2. count weighted pairs in each column between clusters
  3. q_ab, p_a = q_aa + sum_{b != a} q_ab / 2
  4. e_aa = p_a^2, e_ab = 2 p_a p_b;   s = round(2 log2 q/e)

Speaker Bullets:
* BLOSUM62: clusters at 62 %. Lower L (BLOSUM45) -> more distant pairs.
* Note the numbering runs opposite to PAM.
```

```
================================================================================
SLIDE 4: A toy block by hand
================================================================================
Topic: 4 sequences x 3 columns: AAI, AAL, ASL, GSV (no clustering)

  q_IL = 0.111, p_I = 0.083, p_L = 0.167
  s_IL = round(2 log2 (0.111 / (2 x 0.083 x 0.167))) = 4

Speaker Bullets:
* 18 pairs in total (6 per column); one column gives the I/L/V pairs.
```

```
================================================================================
SLIDE 5: A globin-only matrix
================================================================================
Topic: Pfam PF00042 seed, 73 sequences x 141 columns, clustered at 62 %

  210 of 210 pairs scored; correlation with BLOSUM62 = 0.84
  largest differences: CW (-2 vs -9), HW (-2 vs -7), HF (-1 vs -5)

Speaker Bullets:
* Broadly the same, but noisy for rare residues (W, C).
* Family-specific information is better used per column: profiles (Unit 3).
```

```
================================================================================
SLIDE 6: Gap parameters from data
================================================================================
Speaker Bullets:
* Indel length distributions in structural alignments are roughly geometric
  after the first residue: estimate delta and epsilon (Lecture 7).
* In practice gap costs are tuned with the matrix on benchmark searches.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* PAM: model-based extrapolation; BLOSUM: direct counting at each distance.
* Choose the matrix for the expected distance: BLOSUM80 close, BLOSUM45 far.
```

---

## Detailed Technical Notes

### 1. Dayhoff PAM
Dayhoff counted accepted substitutions on phylogenetic trees of closely related sequences (> 85 % identical), normalised them to a mutation probability matrix M with 1 % expected change (PAM1), and obtained more distant matrices as powers Mⁿ. Scores are s_ab = 10 log₁₀(M^n_ab / q_b) (PAM250 in tenth-log units, later in third-bits). The extrapolation assumes a time-homogeneous Markov process and that close-relative changes represent distant ones.

### 2. Henikoff BLOSUM
BLOSUM avoids extrapolation by counting directly in distantly related aligned blocks. Clustering at L % prevents closely related sequences from dominating: sequences in the same cluster are not compared, and each cluster's pair counts are weighted by 1/(cluster size). The matrix is in half-bits; the expected identity and relative entropy fall as L falls.

### 3. The course's globin matrix
`blosum_from_alignment` applied to the Pfam PF00042 seed (73 globins, 141 columns, cluster threshold 62 %) scores all 210 residue pairs. Correlation with BLOSUM62 is 0.84; the diagonal mostly agrees (W–W 10 vs 11; L–I 2 vs 2). The largest differences involve Trp and Cys, estimated from few pairs. A good matrix needs many independent blocks.

### 4. The toy block
Rows AAI, AAL, ASL, GSV. Column 1: A,A,A,G → AA×3, AG×3. Column 2: A,A,S,S → AA, SS, AS×4. Column 3: I,L,L,V → LL, IL×2, IV, LV×2. Total 18 pairs: q_AA = 4/18, q_AG = 3/18, q_AS = 4/18, q_SS = 1/18, q_IL = 2/18, q_IV = 1/18, q_LL = 1/18, q_LV = 2/18. p_I = (2+1)/36 = 0.083, p_L = (2·1 + 2 + 2)/36 = 0.167. e_IL = 2 × 0.083 × 0.167 = 0.0278; s_IL = round(2 log₂ 4.0) = **4**. The code gives the same values (AA 1, AG 3, AS 1, IL 4, IV 4, LL 2, LV 4, SS 2).

---

## Formative In-Class Checks

### Question 1
**Prompt:** Which matrix would you use to search for distant homologues: BLOSUM80 or BLOSUM45? PAM30 or PAM250?
**Model Answer:** BLOSUM45 and PAM250: built from (or extrapolated to) more divergent pairs; lower relative entropy, so shorter, weaker similarities still score positively.

### Question 2
**Prompt:** q_IL = 0.0120, p_I = 0.068, p_L = 0.099. Compute s_IL in half-bits.
**Model Answer:** e = 2 × 0.068 × 0.099 = 0.01346; ratio 0.891; 2 log₂ 0.891 = –0.33 → **0**.

### Question 3
**Prompt:** Why does BLOSUM cluster sequences before counting?
**Model Answer:** Near-identical sequences would contribute many identical pairs and bias the matrix toward close relationships. Clustering at L % and weighting clusters equally makes the counts reflect substitutions between sequences less than L % identical.

---

## Further Reading
- Durbin et al. (1998) §2.8.
- Henikoff S., Henikoff J.G. (1992) *PNAS* 89:10915–10919.
- Dayhoff M.O., Schwartz R.M., Orcutt B.C. (1978) In *Atlas of Protein Sequence and Structure* 5 suppl. 3.
