# Lecture 23 — Parsimony

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** Parsimony
**Primary Learning Outcome:** LO5 — Build trees from characters with Fitch and Sankoff parsimony.
**Textbook:** Durbin et al. (1998) §7.4
**Notebook / Practical:** U04_C2_Parsimony · S12 PhyML

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: The fewest changes
================================================================================
Topic: Score of a tree = minimum number of substitutions needed to explain the data

Speaker Bullets:
* Small parsimony: score a given tree. Large parsimony: find the best tree.
* Works on the characters (alignment columns) directly, not on distances.
```

```
================================================================================
SLIDE 2: Fitch's algorithm (one site)
================================================================================
  leaf: set = {its residue}
  internal node: if L & R non-empty -> L & R
                 else               -> L | R, cost + 1

  ((human K, horse K), (chick R, tuna R)): 1 change
  ((human K, horse R), (chick K, tuna R)): 2 changes

Speaker Bullets:
* O(number of nodes) per site; sum over sites for the tree length.
```

```
================================================================================
SLIDE 3: Sankoff's weighted parsimony
================================================================================
Topic: S_k(a) = sum over children c of min_b [ S_c(b) + cost(a,b) ]

  DNA, transitions 1, transversions 2; leaves A, G | C, C:
  S_root = {A: 3, C: 3, G: 3, T: 4} -> 3   (Fitch with unit costs: 2)

Speaker Bullets:
* A DP over the tree; any cost matrix.
```

```
================================================================================
SLIDE 4: Informative sites
================================================================================
Topic: At least two states, each in at least two taxa

Speaker Bullets:
* Constant sites and singletons add the same count to every tree.
* 5 cytochromes c (104 gap-free columns): only 7 informative sites.
```

```
================================================================================
SLIDE 5: Exhaustive search on 5 taxa
================================================================================
Topic: human, horse, chicken, tuna, Drosophila: all 15 unrooted trees

  best 47 (unique): HUMAN,(HORSE,(CHICK,(KATPE,DROME)))   i.e. split mammals | rest
  worst 52

Speaker Bullets:
* The best tree matches accepted relationships.
* Best and worst differ by only 5 changes: few sites decide.
```

```
================================================================================
SLIDE 6: Large parsimony and its pitfalls
================================================================================
Speaker Bullets:
* NP-hard; branch and bound for ~20 taxa; heuristics (NNI, SPR, TBR) beyond.
* Long-branch attraction: two fast lineages share convergent changes and are
  grouped wrongly (Felsenstein zone).
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Fitch: sets, intersection or union + 1. Sankoff: weighted DP.
* Informative sites decide; LBA is the classic failure.
```

---

## Detailed Technical Notes

### 1. Fitch (1971)
Root the tree arbitrarily (the score does not depend on the root for symmetric costs). Traverse leaves to root; at each internal node compute the intersection of the children's state sets if non-empty, otherwise their union and add 1. The total added is the minimum number of changes at that site. A second, top-down pass recovers one optimal assignment of ancestral states.

### 2. Sankoff (1975)
For a cost matrix c(a, b), define S_k(a) = minimal cost of the subtree under node k given state a at k. Leaves: 0 for the observed state, ∞ otherwise. Internal: S_k(a) = Σ_children min_b [S_child(b) + c(a, b)]. The answer is min_a S_root(a). With unit costs Sankoff equals Fitch.

### 3. Search
Exhaustive enumeration is feasible to about 10 taxa (2 027 025 trees). Branch and bound adds taxa one at a time and abandons partial trees whose length already exceeds the best complete tree. Heuristics rearrange a good tree: NNI swaps subtrees across an internal branch, SPR prunes and regrafts a subtree, TBR bisects and reconnects.

### 4. Long-branch attraction
Parsimony assumes changes are rare. When two non-sister lineages have long branches, parallel changes at the same sites become common and parsimony groups them. Likelihood methods with a correct model avoid this asymptotically.

---

## Worked Example: Fitch on four sequences
Tree ((human, chimp), (mouse, rat)); sequences AKVGT, AKVGS, SRIGT, SRLGT.
- site 1 (A, A, S, S): {A} ∩ {A} = {A}; {S}; root {A} ∪ {S}: **1**.
- site 2 (K, K, R, R): **1**.
- site 3 (V, V, I, L): {V}; {I} ∪ {L} (+1); root {V} ∪ {I, L} (+1): **2**.
- site 4 (G, G, G, G): **0**.
- site 5 (T, S, T, T): {T} ∪ {S} (+1); {T}; root {T}: **1**.
Tree length = **5**. Sites 1 and 2 are informative; 3, 4, 5 are not.

---

## Formative In-Class Checks

### Question 1
**Prompt:** For leaves (A, C) and (A, A) on tree ((1,2),(3,4)), give the Fitch root set and cost.
**Model Answer:** Left {A} ∪ {C} cost 1; right {A}; root {A, C} ∩ {A} = {A}. Cost **1**.

### Question 2
**Prompt:** Why do constant sites not help choose a tree under parsimony?
**Model Answer:** They need 0 changes on every tree, so they add the same (zero) count to all trees.

### Question 3
**Prompt:** What is long-branch attraction?
**Model Answer:** The tendency of parsimony (and poorly modelled methods) to group two long branches together because convergent or parallel substitutions on them look like shared derived changes.

---

## Further Reading
- Durbin et al. (1998) §7.4.
- Fitch W.M. (1971) *Syst. Zool.* 20:406–416.
- Felsenstein J. (1978) Cases in which parsimony or compatibility methods will be positively misleading. *Syst. Zool.* 27:401–410.
