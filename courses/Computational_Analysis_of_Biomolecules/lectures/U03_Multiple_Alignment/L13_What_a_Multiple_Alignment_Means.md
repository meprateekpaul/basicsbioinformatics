# Lecture 13 — What a Multiple Alignment Means and How to Score It

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods
**Syllabus Topic:** What a multiple alignment means; scoring a multiple alignment
**Primary Learning Outcome:** LO4 — Score a multiple alignment (sum-of-pairs, entropy).
**Textbook:** Durbin et al. (1998) §6.1–6.3
**Notebook / Practical:** U03_C1_Scoring_MSA_and_Multidimensional_DP · S09 Clustal/MUSCLE

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: One column, one ancestral position
================================================================================
Topic: Positional homology across N sequences

Speaker Bullets:
* An MSA extends the pairwise claim: every residue in a column descends from
  one ancestral residue.
* Structural MSAs superpose 3-D structures; evolutionary MSAs model history.
  They agree in the core and differ in loops.
```

```
================================================================================
SLIDE 2: Uses of an MSA
================================================================================
Speaker Bullets:
* Conserved sites (haem-binding histidines in globins).
* Profiles and profile HMMs for database search (Pfam).
* Phylogenetic trees (Unit 4); RNA consensus structure (Unit 5).
```

```
================================================================================
SLIDE 3: Sum-of-pairs score
================================================================================
Topic: SP(column) = sum over pairs k < l of s(m_k, m_l)

  column L L I V  -> LL 4 + LI 2 x2 + LV 1 x2 + IV 3 = 13  (BLOSUM62)

Speaker Bullets:
* gap vs residue scores d; gap vs gap scores 0.
* N sequences: N(N-1)/2 pairs per column.
```

```
================================================================================
SLIDE 4: Three programs, nine human globins
================================================================================
Topic: SP with BLOSUM62, gap -8

  Clustal Omega 1.2.4   191 columns   SP 4689
  ClustalW 2.1          191 columns   SP 5117
  MUSCLE 5              196 columns   SP 5014

Speaker Bullets:
* None of them optimises this SP score.
* A higher SP is not proof of a better alignment: structural benchmarks decide.
```

```
================================================================================
SLIDE 5: SP over-counts related sequences
================================================================================
Topic: Five haemoglobins dominate the pairs

Speaker Bullets:
* Of 36 pairs among 9 globins, 15 are between the six haemoglobin chains,
  which are close relatives of each other.
* Sequence weighting (Durbin 5.8) down-weights redundant sequences.
```

```
================================================================================
SLIDE 6: Column entropy
================================================================================
Topic: H = - sum_a p_a log2 p_a (gaps ignored)

  9 columns identical in all nine human globins (Clustal Omega): W G R P F H V H F

Speaker Bullets:
* Entropy 0 = invariant; log2 20 = 4.32 = uniform.
* The two histidines are the haem-pocket histidines (distal E7, proximal F8).
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* MSA = positional homology hypothesis for many sequences.
* SP is simple and biased; entropy marks conservation.
* Next: exact DP for N sequences and why it fails.
```

---

## Detailed Technical Notes

### 1. Meaning
An MSA of N sequences is a matrix with N rows; each column is a set of residues (and gaps) asserted to be homologous at the residue level. Alignments made from structure superposition and from sequence evolution coincide in conserved cores; in loops there may be no single correct answer.

### 2. Scoring schemes (Durbin §6.3)
- **Sum of pairs**: S(m) = Σ_columns Σ_{k<l} s(m^k, m^l), with gap scores; affine gaps make SP computation more involved ("quasi-natural" gap costs).
- **Weighted SP**: each pair multiplied by w_k w_l to reduce redundancy.
- **Minimum entropy**: S(column) = –Σ_a c_a log p_a, with counts c_a; ideal for profile thinking.
- Probabilistic scores from a tree (Unit 4) would be best but are expensive.

SP has a known defect: if one sequence is very different, each of its residues is penalised N–1 times, while a mismatch among many identical residues counts as many times as the identical pairs.

### 3. The three human-globin MSAs
The nine human globins (HBA, HBB, HBD, HBG1, HBE, HBZ, MB, NGB, CYGB) were aligned in the data build with Clustal Omega 1.2.4, ClustalW 2.1 and MUSCLE 5. Under one SP scheme (BLOSUM62, gap –8, gap–gap 0) they score 4689, 5117 and 5014. The toy progressive aligner of U03_C2, which optimises exactly this SP at each merge, scores 5378 — and has visibly worse gap placement near the N-terminus. Optimising a crude objective harder does not give a better alignment.

---

## Worked Example: SP of a gapped column
Column (L, L, –, V), BLOSUM62, d = –8: pairs LL 4, L– –8 (×2), LV 1 (×2), –V –8. SP = 4 – 16 + 2 – 8 = **–18**.

---

## Formative In-Class Checks

### Question 1
**Prompt:** How many pair scores does one column of a 9-sequence MSA contribute to SP?
**Model Answer:** 9 × 8 / 2 = **36**.

### Question 2
**Prompt:** Compute the entropy of a column H,H,H,H,H,H,N,Q.
**Model Answer:** p_H = 0.75, p_N = p_Q = 0.125: H = –(0.75 log₂0.75 + 2 × 0.125 log₂0.125) = 0.311 + 0.75 = **1.061 bits**.

### Question 3
**Prompt:** ClustalW's MSA has a higher SP score than Clustal Omega's. Does that make it better?
**Model Answer:** Not necessarily. SP with a linear gap penalty is one arbitrary objective that neither tool optimises; accuracy should be judged against structure-based reference alignments.

---

## Further Reading
- Durbin et al. (1998) §6.1–6.3.
- Thompson J.D. et al. (1999) BAliBASE. *Nucleic Acids Res.* 27:2682–2690.
