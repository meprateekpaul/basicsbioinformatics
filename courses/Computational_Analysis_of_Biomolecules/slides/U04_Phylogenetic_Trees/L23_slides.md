---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 23: Parsimony"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 23 — Parsimony
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: Parsimony
Learning outcome: LO5 — Build trees from characters with Fitch and Sankoff parsimony.
Notes: `lectures/U04_Phylogenetic_Trees/L23_Parsimony.md`

---

## 1. The fewest changes

```text
Topic: Score of a tree = minimum number of substitutions needed to explain the data
```

- Small parsimony: score a given tree. Large parsimony: find the best tree.
- Works on the characters (alignment columns) directly, not on distances.

---

## 2. Fitch's algorithm (one site)

```text
  leaf: set = {its residue}
  internal node: if L & R non-empty -> L & R
                 else               -> L | R, cost + 1

  ((human K, horse K), (chick R, tuna R)): 1 change
  ((human K, horse R), (chick K, tuna R)): 2 changes
```

- O(number of nodes) per site; sum over sites for the tree length.

---

## 3. Sankoff's weighted parsimony

```text
Topic: S_k(a) = sum over children c of min_b [ S_c(b) + cost(a,b) ]

  DNA, transitions 1, transversions 2; leaves A, G | C, C:
  S_root = {A: 3, C: 3, G: 3, T: 4} -> 3   (Fitch with unit costs: 2)
```

- A DP over the tree; any cost matrix.

---

## 4. Informative sites

```text
Topic: At least two states, each in at least two taxa
```

- Constant sites and singletons add the same count to every tree.
- 5 cytochromes c (104 gap-free columns): only 7 informative sites.

---

## 5. Exhaustive search on 5 taxa

```text
Topic: human, horse, chicken, tuna, Drosophila: all 15 unrooted trees

  best 47 (unique): HUMAN,(HORSE,(CHICK,(KATPE,DROME)))   i.e. split mammals | rest
  worst 52
```

- The best tree matches accepted relationships.
- Best and worst differ by only 5 changes: few sites decide.

---

## 6. Large parsimony and its pitfalls

- NP-hard; branch and bound for ~20 taxa; heuristics (NNI, SPR, TBR) beyond.
- Long-branch attraction: two fast lineages share convergent changes and are grouped wrongly (Felsenstein zone).

---

## 7. Summary

- Fitch: sets, intersection or union + 1. Sankoff: weighted DP.
- Informative sites decide; LBA is the classic failure.

