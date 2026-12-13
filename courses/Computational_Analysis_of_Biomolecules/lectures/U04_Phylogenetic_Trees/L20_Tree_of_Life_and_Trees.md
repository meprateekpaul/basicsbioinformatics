# Lecture 20 — The Tree of Life and Background on Trees

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** The tree of life; background on trees
**Primary Learning Outcome:** LO5 — Describe trees (rooted, unrooted, Newick) and count them.
**Textbook:** Durbin et al. (1998) §7.1–7.2
**Notebook / Practical:** U04_C1_Distances_and_Neighbour_Joining · S11 Distance trees

---

## Slide Deck Outline (6 Slides)

```
================================================================================
SLIDE 1: Molecules as historical documents
================================================================================
Topic: From Darwin's sketch to molecular trees

  1967  Fitch & Margoliash: cytochrome c distance tree of 20 species
  1977  Woese & Fox: SSU rRNA -> archaebacteria as a third primary kingdom
  1990  Woese, Kandler & Wheelis: three domains (Bacteria, Archaea, Eukarya)

Speaker Bullets:
* Sequence differences accumulate over time; trees reconstruct the branching.
* Our 19 cytochromes c revisit the 1967 idea with modern methods.
```

```
================================================================================
SLIDE 2: Tree vocabulary
================================================================================
  leaves (taxa) | internal nodes (ancestors) | branches (lengths = change)
  rooted: has a common ancestor and a direction of time
  unrooted: only relationships; most methods return unrooted trees
  binary: every internal node has 3 neighbours (unrooted)

Speaker Bullets:
* Rooting needs extra information: an outgroup or a clock.
```

```
================================================================================
SLIDE 3: Newick format
================================================================================
Topic: ((HUMAN:0.01,MACMU:0.01):0.05,HORSE:0.07,CHICK:0.09);

Speaker Bullets:
* Parentheses = clades; numbers after ':' = branch lengths; labels after ')' = support.
* PhyML, Clustal (.dnd) and Biopython all read and write Newick.
```

```
================================================================================
SLIDE 4: How many trees?
================================================================================
Topic: Unrooted binary trees on n taxa: (2n - 5)!! = 1 x 3 x 5 x ... x (2n - 5)

  n = 4: 3     5: 15     6: 105     7: 945     10: 2,027,025
  n = 19 (our cytochromes c): 6.3 x 10^18
  rooted trees: (2n - 3)!!

Speaker Bullets:
* Adding the k-th taxon: 2k - 5 branches to attach to.
* Exhaustive search stops around 10-11 taxa.
```

```
================================================================================
SLIDE 5: Gene trees and species trees
================================================================================
Speaker Bullets:
* A gene tree follows the gene: duplications (paralogues) and horizontal transfer
  make it differ from the species tree.
* Single-copy orthologues (cytochrome c) approximate the species tree.
* Mitochondrial genes reflect the endosymbiont; but cytochrome c is nuclear-encoded.
```

```
================================================================================
SLIDE 6: Summary
================================================================================
Speaker Bullets:
* Rooted vs unrooted; Newick; (2n-5)!! unrooted trees.
* Methods ahead: distances (L21-22), parsimony (L23), likelihood + bootstrap (L24).
```

---

## Detailed Technical Notes

### 1. Trees as hypotheses
A phylogenetic tree is a hypothesis of branching history. Branch lengths usually measure expected substitutions per site; under a molecular clock they are proportional to time. Most reconstruction methods (NJ, parsimony, ML with reversible models) cannot locate the root; it is added with an outgroup (here *Euglena* for display) or by midpoint rooting.

### 2. Counting trees
Start with the single unrooted tree of 3 taxa (3 branches). Each new taxon can be attached to any of the existing 2k – 5 branches (k = number of taxa after attaching), creating two new branches. Hence U(n) = 1 × 3 × 5 × … × (2n – 5). A rooted tree on n taxa corresponds to an unrooted tree on n + 1 taxa (the root is the extra leaf), so R(n) = (2n – 3)!!. The function `all_unrooted_trees` in algos.py generates exactly these by stepwise addition.

### 3. Gene vs species trees
Duplication followed by differential loss, incomplete lineage sorting and horizontal gene transfer all make gene trees differ from species trees. Cytochrome c is a nuclear-encoded single-copy gene in most species (some, like *Drosophila* and yeast, have two copies — note the names CYC2_DROME and CYC1_YEAST in our set).

---

## Worked Example: counting
For 8 taxa: 1 × 3 × 5 × 7 × 9 × 11 = **10,395** unrooted trees; rooted trees on 8 taxa: 10,395 × 13 = **135,135**.

---

## Formative In-Class Checks

### Question 1
**Prompt:** How many rooted binary trees exist for 4 taxa?
**Model Answer:** (2·4 – 3)!! = 5!! = 1 × 3 × 5 = **15**.

### Question 2
**Prompt:** Write the Newick string for an unrooted tree where A and B are sisters and C and D are sisters.
**Model Answer:** ((A,B),C,D); — or equivalently ((A,B),(C,D)); as a rooted rendering.

### Question 3
**Prompt:** Why can a tree of a duplicated gene family not be read directly as a species tree?
**Model Answer:** Paralogues diverged at duplication events, not speciation; the tree mixes duplication and speciation nodes, and losses can make species appear in the wrong places.

---

## Further Reading
- Durbin et al. (1998) §7.1–7.2.
- Fitch W.M., Margoliash E. (1967) Construction of phylogenetic trees. *Science* 155:279–284.
- Felsenstein J. (2004) *Inferring Phylogenies*, chapter 3.
