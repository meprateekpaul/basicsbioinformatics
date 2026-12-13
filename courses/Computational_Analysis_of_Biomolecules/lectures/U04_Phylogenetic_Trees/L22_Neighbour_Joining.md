# Lecture 22 — Making a Tree from Pairwise Distances II: Neighbour Joining

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** Making a tree from pairwise distances
**Primary Learning Outcome:** LO5 — Build a tree by neighbour joining and root it.
**Textbook:** Durbin et al. (1998) §7.3
**Notebook / Practical:** U04_C1_Distances_and_Neighbour_Joining · S11

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Join neighbours, not the closest pair
================================================================================
Topic: Saitou & Nei (1987)

  r_i = sum_k d_ik
  Q(i,j) = (n - 2) d_ij - r_i - r_j      -> join the pair with the smallest Q

Speaker Bullets:
* Subtracting r_i corrects for long branches: a fast-evolving leaf is far from
  everything, not just from its neighbour.
```

```
================================================================================
SLIDE 2: Branch lengths and distance update
================================================================================
  l_i = d_ij / 2 + (r_i - r_j) / (2(n - 2));    l_j = d_ij - l_i
  d(u, k) = (d_ik + d_jk - d_ij) / 2

Speaker Bullets:
* Repeat until two nodes remain; connect them.
```

```
================================================================================
SLIDE 3: The 4-taxon example
================================================================================
Topic: d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7;  r = 14, 16, 16, 22

  Q: AB -24  AC -22  AD -22  BC -22  BD -22  CD -24
  join A,B: l_A = 1.5 + (14 - 16)/4 = 1,  l_B = 2
  result: ((A:1,B:2):0.5,(C:2,D:5):0.5)  -> internal branch 1 = true tree

Speaker Bullets:
* UPGMA got this wrong (L21); NJ recovers the additive tree exactly.
```

```
================================================================================
SLIDE 4: NJ is exact for additive distances
================================================================================
Speaker Bullets:
* If d is additive, NJ returns the true tree (Saitou & Nei; Studier & Keppler 1988).
* With noisy distances it is a fast, consistent heuristic: O(n^3).
```

```
================================================================================
SLIDE 5: Cytochrome c NJ tree (Kimura distances)
================================================================================
  our NJ vs Biopython NJ: RF = 0
  our NJ vs PhyML (LG) : RF = 6 of max 32

Speaker Bullets:
* NJ and ML share 13 of 16 internal splits; they differ on short,
  poorly supported internal branches.
```

```
================================================================================
SLIDE 6: Rooting
================================================================================
Speaker Bullets:
* Outgroup rooting: place the root on the branch to a taxon known to lie outside
  the group (here Euglena, for display).
* Midpoint rooting: centre of the longest leaf-to-leaf path; assumes rough clock.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* NJ: Q criterion, branch lengths, distance update; no clock assumed.
* Exact on additive data; robust and fast in practice.
```

---

## Detailed Technical Notes

### 1. The algorithm
Given n nodes with distances d: compute r_i; find (i, j) minimising Q(i, j) = (n–2)d_ij – r_i – r_j; create node u with branch lengths l_i, l_j as on slide 2; replace i, j by u with d(u, k) = ½(d_ik + d_jk – d_ij); repeat while n > 2. Our `neighbor_joining` follows exactly these steps and gives the same topology as Biopython's `DistanceTreeConstructor().nj` (RF = 0 on cytochrome c).

### 2. Worked numbers
For the matrix on slide 3, Q has two minima (–24) at AB and CD, corresponding to the two cherries of the true tree; either choice gives the same final tree. After joining A and B into u: d(u, C) = (4 + 5 – 3)/2 = 3, d(u, D) = (7 + 8 – 3)/2 = 6, d_CD = 7. With three nodes left (n = 3), the remaining branch lengths follow from the three distances: u–centre 1, C 2, D 5 (our code reports the internal branch split as 0.5 + 0.5).

### 3. Cytochrome c
With Kimura distances from the 116-column Clustal Omega alignment, the NJ tree differs from the PhyML maximum-likelihood tree by RF = 6 (3 splits in each tree not in the other). Rattlesnake groups with primates in NJ, a known oddity of this protein's data (L24).

---

## Formative In-Class Checks

### Question 1
**Prompt:** For n = 4, d_AB = 5, d_AC = 9, d_AD = 9, d_BC = 8, d_BD = 8, d_CD = 6, compute Q(A,B) and Q(A,C).
**Model Answer:** r_A = 23, r_B = 21, r_C = 23, r_D = 23. Q(A,B) = 2·5 – 23 – 21 = **–34**; Q(A,C) = 2·9 – 23 – 23 = **–28**. Join A and B.

### Question 2
**Prompt:** Compute the branch lengths l_A and l_B for that join.
**Model Answer:** l_A = 5/2 + (23 – 21)/(2·2) = 2.5 + 0.5 = **3**; l_B = 5 – 3 = **2**.

### Question 3
**Prompt:** Why does NJ not need a molecular clock while UPGMA does?
**Model Answer:** NJ's Q criterion subtracts each node's total distance to all others, so a long branch does not make a leaf look unrelated to its true neighbour; the resulting tree is unrooted with unequal branch lengths allowed.

---

## Further Reading
- Durbin et al. (1998) §7.3.
- Saitou N., Nei M. (1987) The neighbor-joining method. *Mol. Biol. Evol.* 4:406–425.
- Studier J.A., Keppler K.J. (1988) *Mol. Biol. Evol.* 5:729–731.
