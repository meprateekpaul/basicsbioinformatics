---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 15: Progressive Alignment"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 15 — Progressive Alignment
**Unit 3: Multiple Sequence Alignment Methods**
Syllabus topic: Progressive alignment methods
Learning outcome: LO4 — Carry out progressive alignment and explain its weaknesses.
Notes: `lectures/U03_Multiple_Alignment/L15_Progressive_Alignment.md`

---

## 1. Align the closest first

```text
Topic: Feng & Doolittle (1987)

  1. all pairwise alignments -> distances
  2. guide tree (UPGMA or NJ)
  3. merge sequences / groups in tree order
```

- N(N-1)/2 pairwise alignments + N-1 merges: fast.

---

## 2. Distances for the nine human globins

```text
Topic: 1 - identity of NW alignments (BLOSUM62, gap -8)

  HBB-HBD 0.07   HBG1-HBE 0.20   HBB-HBG1 0.27   HBA-HBZ 0.40
  MYG-NGB 0.80 (most distant pair)
```

- UPGMA joins HBB+HBD first, then HBG1+HBE, and adds NGB last.

---

## 3. Profile-profile alignment

```text
Topic: Align columns of two groups with NW

  score(column A, column B) = average s over all residue pairs across groups
```

- A gap inserted into a group is inserted in every row of the group.
- "Once a gap, always a gap": earlier gaps are never moved.

---

## 4. ClustalW refinements

```text
Topic: Thompson, Higgins & Gibson (1994)
```

- NJ guide tree; sequence weights from the tree.
- Matrix chosen by divergence (BLOSUM series).
- Position-specific gap penalties: lower in hydrophilic stretches (loops), higher near existing gaps.

---

## 5. Beyond ClustalW

- MUSCLE: k-mer distances, progressive, then iterative refinement (re-split the tree).
- T-Coffee: consistency with a library of pairwise alignments.
- Clustal Omega: mBed guide trees, HMM-HMM alignment (HHalign); scales to 10^5 sequences.

---

## 6. Comparing the tools

```text
Topic: Nine human globins, SP (BLOSUM62, gap -8)

  toy progressive 5378 | ClustalW 5117 | MUSCLE 5014 | Clustal Omega 4689
```

- The toy optimises this very SP at each merge and places gaps poorly at the N-terminus: a better score under a crude model, a worse alignment.

---

## 7. Summary

- Distances -> guide tree -> profile merges.
- Greedy; early errors persist; refinement and consistency reduce them.

