# Lecture 25 — Simultaneous Alignment and Phylogeny

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** Simultaneous alignment and phylogeny
**Primary Learning Outcome:** LO5 — Explain why alignment and tree inference interact, and what joint methods do.
**Textbook:** Durbin et al. (1998) §8.5 (and §7.6)
**Notebook / Practical:** U04_C3 (discussion) · no lab

---

## Slide Deck Outline (6 Slides)

```
================================================================================
SLIDE 1: The circularity
================================================================================
  tree needs an alignment;  a good alignment needs the tree (guide tree)

Speaker Bullets:
* Standard pipeline: MSA -> fixed -> tree. Alignment errors become "data".
* Progressive aligners use a crude guide tree, then the tree is built from the MSA.
```

```
================================================================================
SLIDE 2: Sankoff's tree alignment
================================================================================
Topic: Given a tree, find ancestral sequences minimising the total edit cost on all branches

Speaker Bullets:
* DP over the tree and all sequences at once: exponential in the number of leaves.
* Generalises parsimony to include insertions and deletions.
```

```
================================================================================
SLIDE 3: An evolutionary model with indels: TKF91
================================================================================
Topic: Thorne, Kishino & Felsenstein (1991)

  links between residues: insertion rate lambda, deletion rate mu (< lambda)
  gives P(alignment | branch length) -> a pair HMM per branch

Speaker Bullets:
* Gap penalties become parameters of an evolutionary process.
* Statistical alignment: sum over alignments instead of fixing one.
```

```
================================================================================
SLIDE 4: Tools that act on this
================================================================================
Speaker Bullets:
* PRANK: phylogeny-aware gap placement; avoids collapsing independent insertions.
* BAli-Phy: Bayesian MCMC over alignments and trees jointly (slow, small data).
* Practical compromise: compare trees from several aligners; remove unreliable columns.
```

```
================================================================================
SLIDE 5: Evidence from our data
================================================================================
Speaker Bullets:
* ClustalW, Clustal Omega and MUSCLE gave different globin MSAs (L13).
* Trees from different MSAs of the same sequences can differ, especially on
  short internal branches.
```

```
================================================================================
SLIDE 6: Summary
================================================================================
Speaker Bullets:
* Alignment uncertainty propagates into trees.
* Joint methods exist (tree alignment, TKF91, BAli-Phy) but are expensive.
```

---

## Detailed Technical Notes

### 1. Why it matters
Tree inference treats alignment columns as observed homologies. If a column misaligns non-homologous residues, the tree method interprets them as substitutions. Alignment errors cluster in gap-rich, variable regions — exactly where phylogenetic signal is weak.

### 2. Tree alignment (Sankoff 1975)
Given a tree with sequences at the leaves, choose sequences for the internal nodes and pairwise alignments along every branch to minimise the total cost. It is the combination of parsimony (L23) with alignment (L5). Exact DP takes time exponential in the number of leaves; approximations exist.

### 3. TKF91 and statistical alignment
TKF91 models insertion and deletion as a birth–death process along the sequence. Over a branch of length t it defines a pair HMM whose transition probabilities depend on t. One can then compute P(x, y | t) by the forward algorithm (L7) and, on a tree, sum over all alignments. This is "statistical alignment". BAli-Phy samples trees and alignments together by MCMC with such models.

### 4. Practical advice
- Use a careful aligner; inspect the alignment in Jalview.
- Remove ambiguous columns (e.g. Gblocks, trimAl) or test their effect.
- Compare trees from different MSAs; trust splits that survive both.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why does fixing the MSA before inferring the tree bias support values?
**Model Answer:** The tree method treats the alignment as certain. Uncertainty in where gaps belong is ignored, so bootstrap support reflects only sampling of columns given that alignment, overstating confidence.

### Question 2
**Prompt:** In TKF91, what replaces the gap-open and gap-extend penalties?
**Model Answer:** Insertion and deletion rates (λ, μ) and the branch length t, which determine the transition probabilities of a pair HMM.

### Question 3
**Prompt:** Give one practical way to check whether your tree depends on the MSA.
**Model Answer:** Build trees from MSAs made by two or three aligners (or with/without trimming of gappy columns) and compare them by RF distance and support.

---

## Further Reading
- Durbin et al. (1998) §8.5.
- Thorne J.L., Kishino H., Felsenstein J. (1991) *J. Mol. Evol.* 33:114–124.
- Löytynoja A., Goldman N. (2008) Phylogeny-aware gap placement prevents errors in sequence alignment and evolutionary analysis. *Science* 320:1632–1635.
- Redelings B.D., Suchard M.A. (2005) Joint Bayesian estimation of alignment and phylogeny. *Syst. Biol.* 54:401–418.
