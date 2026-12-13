---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 21: Making a Tree from Pairwise Distances I: Distances and UPGMA"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 21 — Making a Tree from Pairwise Distances I: Distances and UPGMA
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: Making a tree from pairwise distances
Learning outcome: LO5 — Compute corrected distances and build a UPGMA tree.
Notes: `lectures/U04_Phylogenetic_Trees/L21_Distances_and_UPGMA.md`

---

## 1. Observed differences underestimate change

```text
Topic: p-distance = differing sites / compared sites

  cytochrome c (Clustal Omega, 116 columns):
  human-horse 12/105 = 0.114;  human-yeast 39/104 = 0.375
```

- A site that changed twice (A->S->A) shows no difference; one that changed A->S->T shows one.

---

## 2. Corrections for multiple hits

```text
  Poisson:         d = -ln(1 - p)
  Kimura protein:  d = -ln(1 - p - 0.2 p^2)
  Jukes-Cantor (DNA): d = -(3/4) ln(1 - 4p/3)

  human-yeast: p 0.375 -> Poisson 0.470, Kimura 0.516
```

- All agree for small p; diverge as p grows; undefined when the log argument <= 0.

---

## 3. Ultrametric trees and UPGMA

```text
Topic: Join the closest clusters; average distances

  d(new, k) = (|i| d_ik + |j| d_jk) / (|i| + |j|);   node height = d_ij / 2
```

- All leaves end at the same distance from the root: assumes a molecular clock.

---

## 4. UPGMA on an additive matrix

```text
Topic: A B C D with d_AB 3, AC 4, AD 7, BC 5, BD 8, CD 7 (true tree: A 1, B 2 | C 2, D 5, internal 1)

  UPGMA: (D:3.67,(C:2.25,(A:1.5,B:1.5):0.75):1.42)
  true:  ((A:1,B:2):1,(C:2,D:5))
```

- UPGMA groups C with (A,B) because D evolves fast: wrong topology.

---

## 5. Additive trees and the four-point condition

```text
Topic: For any four leaves, of the three sums
       d_ij + d_kl,  d_ik + d_jl,  d_il + d_jk
       the two largest are equal

  example: AB+CD = 10, AC+BD = 12, AD+BC = 12  -> split AB|CD
```

- Additive distances fit a tree exactly; NJ (next lecture) recovers it.

---

## 6. Cytochrome c with UPGMA

```text
Topic: RF distance to the PhyML LG tree = 20 (NJ: 6)
```

- Rates differ among lineages (e.g. rattlesnake), so the clock assumption fails.

---

## 7. Summary

- Correct p for multiple hits; UPGMA needs a clock; additive trees satisfy the four-point condition.

