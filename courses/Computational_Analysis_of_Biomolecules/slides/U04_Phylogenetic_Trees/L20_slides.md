---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 20: The Tree of Life and Background on Trees"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 20 — The Tree of Life and Background on Trees
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: The tree of life; background on trees
Learning outcome: LO5 — Describe trees (rooted, unrooted, Newick) and count them.
Notes: `lectures/U04_Phylogenetic_Trees/L20_Tree_of_Life_and_Trees.md`

---

## 1. Molecules as historical documents

```text
Topic: From Darwin's sketch to molecular trees

  1967  Fitch & Margoliash: cytochrome c distance tree of 20 species
  1977  Woese & Fox: SSU rRNA -> archaebacteria as a third primary kingdom
  1990  Woese, Kandler & Wheelis: three domains (Bacteria, Archaea, Eukarya)
```

- Sequence differences accumulate over time; trees reconstruct the branching.
- Our 19 cytochromes c revisit the 1967 idea with modern methods.

---

## 2. Tree vocabulary

```text
  leaves (taxa) | internal nodes (ancestors) | branches (lengths = change)
  rooted: has a common ancestor and a direction of time
  unrooted: only relationships; most methods return unrooted trees
  binary: every internal node has 3 neighbours (unrooted)
```

- Rooting needs extra information: an outgroup or a clock.

---

## 3. Newick format

```text
Topic: ((HUMAN:0.01,MACMU:0.01):0.05,HORSE:0.07,CHICK:0.09);
```

- Parentheses = clades; numbers after ':' = branch lengths; labels after ')' = support.
- PhyML, Clustal (.dnd) and Biopython all read and write Newick.

---

## 4. How many trees?

```text
Topic: Unrooted binary trees on n taxa: (2n - 5)!! = 1 x 3 x 5 x ... x (2n - 5)

  n = 4: 3     5: 15     6: 105     7: 945     10: 2,027,025
  n = 19 (our cytochromes c): 6.3 x 10^18
  rooted trees: (2n - 3)!!
```

- Adding the k-th taxon: 2k - 5 branches to attach to.
- Exhaustive search stops around 10-11 taxa.

---

## 5. Gene trees and species trees

- A gene tree follows the gene: duplications (paralogues) and horizontal transfer make it differ from the species tree.
- Single-copy orthologues (cytochrome c) approximate the species tree.
- Mitochondrial genes reflect the endosymbiont; but cytochrome c is nuclear-encoded.

---

## 6. Summary

- Rooted vs unrooted; Newick; (2n-5)!! unrooted trees.
- Methods ahead: distances (L21-22), parsimony (L23), likelihood + bootstrap (L24).

