# Lecture 21 — Making a Tree from Pairwise Distances I: Distances and UPGMA

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** Making a tree from pairwise distances
**Primary Learning Outcome:** LO5 — Compute corrected distances and build a UPGMA tree.
**Textbook:** Durbin et al. (1998) §7.3, §8.1
**Notebook / Practical:** U04_C1_Distances_and_Neighbour_Joining · S11

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Observed differences underestimate change
================================================================================
Topic: p-distance = differing sites / compared sites

  cytochrome c (Clustal Omega, 116 columns):
  human-horse 12/105 = 0.114;  human-yeast 39/104 = 0.375

Speaker Bullets:
* A site that changed twice (A->S->A) shows no difference; one that changed
  A->S->T shows one.
```

```
================================================================================
SLIDE 2: Corrections for multiple hits
================================================================================
  Poisson:         d = -ln(1 - p)
  Kimura protein:  d = -ln(1 - p - 0.2 p^2)
  Jukes-Cantor (DNA): d = -(3/4) ln(1 - 4p/3)

  human-yeast: p 0.375 -> Poisson 0.470, Kimura 0.516

Speaker Bullets:
* All agree for small p; diverge as p grows; undefined when the log argument <= 0.
```

```
================================================================================
SLIDE 3: Ultrametric trees and UPGMA
================================================================================
Topic: Join the closest clusters; average distances

  d(new, k) = (|i| d_ik + |j| d_jk) / (|i| + |j|);   node height = d_ij / 2

Speaker Bullets:
* All leaves end at the same distance from the root: assumes a molecular clock.
```

```
================================================================================
SLIDE 4: UPGMA on an additive matrix
================================================================================
Topic: A B C D with d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7 (true tree: A 1, B 2 | C 2, D 5, internal 1)

  UPGMA: (D:3.67,(C:2.25,(A:1.5,B:1.5):0.75):1.42)
  true:  ((A:1,B:2):1,(C:2,D:5))

Speaker Bullets:
* UPGMA groups C with (A,B) because D evolves fast: wrong topology.
```

```
================================================================================
SLIDE 5: Additive trees and the four-point condition
================================================================================
Topic: For any four leaves, of the three sums
       d_ij + d_kl,  d_ik + d_jl,  d_il + d_jk
       the two largest are equal

  example: AB+CD = 10, AC+BD = 12, AD+BC = 12  -> split AB|CD

Speaker Bullets:
* Additive distances fit a tree exactly; NJ (next lecture) recovers it.
```

```
================================================================================
SLIDE 6: Cytochrome c with UPGMA
================================================================================
Topic: RF distance to the PhyML LG tree = 20 (NJ: 6)

Speaker Bullets:
* Rates differ among lineages (e.g. rattlesnake), so the clock assumption fails.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Correct p for multiple hits; UPGMA needs a clock; additive trees satisfy
  the four-point condition.
```

---

## Detailed Technical Notes

### 1. Distances
The p-distance counts differences per compared site (gaps excluded pairwise). Under the Poisson model with equal rates among sites, the expected number of substitutions per site is d = –ln(1 – p). Kimura's empirical protein formula d = –ln(1 – p – 0.2p²) approximates the PAM model; it breaks down at p ≈ 0.854, where the argument reaches 0. Jukes–Cantor for DNA assumes four equally frequent bases.

### 2. UPGMA
Unweighted Pair Group Method with Arithmetic mean: at each step join the clusters i, j with smallest d_ij, place their parent at height d_ij/2, and set d(new, k) as the size-weighted average. It reconstructs the tree exactly if distances are ultrametric (clock-like). With unequal rates it can join the wrong pairs.

### 3. Additivity
A distance matrix is additive if it equals path lengths on some tree. The four-point condition characterises additivity. In the example matrix: d_AB + d_CD = 10, d_AC + d_BD = 12, d_AD + d_BC = 12: the two largest are equal, and the smallest sum identifies the split AB | CD.

---

## Worked Example: UPGMA on the 4-taxon matrix
1. Smallest distance: d_AB = 3 → join (A, B) at height 1.5.
2. New distances: d(AB, C) = (4 + 5)/2 = 4.5; d(AB, D) = (7 + 8)/2 = 7.5; d_CD = 7.
3. Smallest: 4.5 → join (AB, C) at height 2.25.
4. d(ABC, D) = (2 × 7.5 + 7)/3 = 7.33 → root at height 3.67.
Result (D, (C, (A, B))): C is placed with A and B, although on the true tree C is sister to D.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Two proteins differ at 30 of 100 sites. Compute the Poisson and Kimura distances.
**Model Answer:** Poisson: –ln 0.7 = **0.357**. Kimura: –ln(1 – 0.3 – 0.018) = –ln 0.682 = **0.383**.

### Question 2
**Prompt:** What assumption of UPGMA does the cytochrome c data violate?
**Model Answer:** A constant rate (molecular clock) across lineages; some lineages have evolved faster, so leaves are not equidistant from the root.

### Question 3
**Prompt:** Check the four-point condition for d_AB = 5, d_CD = 6, d_AC = 9, d_BD = 8, d_AD = 9, d_BC = 8.
**Model Answer:** Sums: AB+CD = 11, AC+BD = 17, AD+BC = 17. The two largest are equal: additive, split AB | CD.

---

## Further Reading
- Durbin et al. (1998) §7.3, §8.1.
- Felsenstein J. (2004) *Inferring Phylogenies*, chapter 11.
