---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 22: Making a Tree from Pairwise Distances II: Neighbour Joining"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 22 — Making a Tree from Pairwise Distances II: Neighbour Joining
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: Making a tree from pairwise distances
Learning outcome: LO5 — Build a tree by neighbour joining and root it.
Notes: `lectures/U04_Phylogenetic_Trees/L22_Neighbour_Joining.md`

---

## 1. Join neighbours, not the closest pair

```text
Topic: Saitou & Nei (1987)

  r_i = sum_k d_ik
  Q(i,j) = (n - 2) d_ij - r_i - r_j      -> join the pair with the smallest Q
```

- Subtracting r_i corrects for long branches: a fast-evolving leaf is far from everything, not just from its neighbour.

---

## 2. Branch lengths and distance update

```text
  l_i = d_ij / 2 + (r_i - r_j) / (2(n - 2));    l_j = d_ij - l_i
  d(u, k) = (d_ik + d_jk - d_ij) / 2
```

- Repeat until two nodes remain; connect them.

---

## 3. The 4-taxon example

```text
Topic: d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7;  r = 14, 16, 16, 22

  Q: AB -24  AC -22  AD -22  BC -22  BD -22  CD -24
  join A,B: l_A = 1.5 + (14 - 16)/4 = 1,  l_B = 2
  result: ((A:1,B:2):0.5,(C:2,D:5):0.5)  -> internal branch 1 = true tree
```

- UPGMA got this wrong (L21); NJ recovers the additive tree exactly.

---

## 4. NJ is exact for additive distances

- If d is additive, NJ returns the true tree (Saitou & Nei; Studier & Keppler 1988).
- With noisy distances it is a fast, consistent heuristic: O(n^3).

---

## 5. Cytochrome c NJ tree (Kimura distances)

```text
  our NJ vs Biopython NJ: RF = 0
  our NJ vs PhyML (LG) : RF = 6 of max 32
```

- NJ and ML share 13 of 16 internal splits; they differ on short, poorly supported internal branches.

---

## 6. Rooting

- Outgroup rooting: place the root on the branch to a taxon known to lie outside the group (here Euglena, for display).
- Midpoint rooting: centre of the longest leaf-to-leaf path; assumes rough clock.

---

## 7. Summary

- NJ: Q criterion, branch lengths, distance update; no clock assumed.
- Exact on additive data; robust and fast in practice.

