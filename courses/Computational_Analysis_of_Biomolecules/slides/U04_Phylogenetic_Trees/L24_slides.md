---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 24: Assessing Trees: the Bootstrap, and Likelihood Trees"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 24 — Assessing Trees: the Bootstrap, and Likelihood Trees
**Unit 4: Building Phylogenetic Trees**
Syllabus topic: Assessing the trees: the bootstrap
Learning outcome: LO5 — Assess trees with the bootstrap and read a PhyML tree.
Notes: `lectures/U04_Phylogenetic_Trees/L24_Bootstrap_and_Likelihood_Trees.md`

---

## 1. The bootstrap (Felsenstein 1985)

```text
  1. sample L columns with replacement from the L-column alignment
  2. rebuild the tree with the same method
  3. repeat 100-1000 times; support of a split = % of replicates containing it
```

- Measures how stable a split is to sampling of sites.

---

## 2. NJ bootstrap of cytochrome c (100 replicates)

```text
  97  ARATH + NEUCR          95  HUMAN + MACMU
  91  fungi + plants + protists (vs animals)
  67  CROAT + HUMAN + MACMU   62  other mammals
  32-37 several deep splits
```

- High support for a plant + fungus pair is still biologically wrong.
- Rattlesnake with primates: a known oddity of cytochrome c data.

---

## 3. What support does not mean

- 95 % is not P(clade is true) = 0.95.
- Bootstrap cannot detect systematic error (wrong model, alignment errors, compositional bias, long-branch attraction): those give high support to wrong splits.

---

## 4. Likelihood trees in brief

```text
Topic: P(alignment | tree, branch lengths, model)

  substitution model: rate matrix Q (JC, LG, WAG for proteins)
  P(t) = e^(Q t);  Felsenstein's pruning sums over ancestral states per site
```

- ML chooses the tree and branch lengths that maximise the likelihood.
- PhyML: fast hill-climbing (NNI/SPR) in tree space.

---

## 5. Reading PhyML output (S12)

```text
Topic: PhyML 3.3, LG, 100 bootstraps, seed 2026

  Model of amino acids substitution: LG
  Log-likelihood: -1756.737
  tree with bootstrap labels, e.g. (CYC_ARATH,CYC_NEUCR)73
```

- Compare log-likelihoods only between trees/models on the same alignment.

---

## 6. Comparing trees

```text
Topic: Robinson-Foulds = splits in one tree but not the other

  NJ vs PhyML: 6     UPGMA vs PhyML: 20     (max 32 for 19 taxa)
```

- Disagreements fall on short branches with low support.

---

## 7. Summary

- Bootstrap = resample columns; support = sampling stability.
- ML trees: explicit model; PhyML reports log-likelihood and support.
- RF distance compares topologies.

