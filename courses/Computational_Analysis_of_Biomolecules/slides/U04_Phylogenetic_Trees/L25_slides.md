---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 25: Simultaneous Alignment and Phylogeny"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 25 — Simultaneous Alignment and Phylogeny
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: Simultaneous alignment and phylogeny
Learning outcome: LO5 — Explain why alignment and tree inference interact, and what joint methods do.
Notes: `lectures/U04_Phylogenetic_Trees/L25_Simultaneous_Alignment_and_Phylogeny.md`

---

## 1. The circularity

```text
  tree needs an alignment;  a good alignment needs the tree (guide tree)
```

- Standard pipeline: MSA -> fixed -> tree. Alignment errors become "data".
- Progressive aligners use a crude guide tree, then the tree is built from the MSA.

---

## 2. Sankoff's tree alignment

```text
Topic: Given a tree, find ancestral sequences minimising the total edit cost on all branches
```

- DP over the tree and all sequences at once: exponential in the number of leaves.
- Generalises parsimony to include insertions and deletions.

---

## 3. An evolutionary model with indels: TKF91

```text
Topic: Thorne, Kishino & Felsenstein (1991)

  links between residues: insertion rate lambda, deletion rate mu (< lambda)
  gives P(alignment | branch length) -> a pair HMM per branch
```

- Gap penalties become parameters of an evolutionary process.
- Statistical alignment: sum over alignments instead of fixing one.

---

## 4. Tools that act on this

- PRANK: phylogeny-aware gap placement; avoids collapsing independent insertions.
- BAli-Phy: Bayesian MCMC over alignments and trees jointly (slow, small data).
- Practical compromise: compare trees from several aligners; remove unreliable columns.

---

## 5. Evidence from our data

- ClustalW, Clustal Omega and MUSCLE gave different globin MSAs (L13).
- Trees from different MSAs of the same sequences can differ, especially on short internal branches.

---

## 6. Summary

- Alignment uncertainty propagates into trees.
- Joint methods exist (tree alignment, TKF91, BAli-Phy) but are expensive.

