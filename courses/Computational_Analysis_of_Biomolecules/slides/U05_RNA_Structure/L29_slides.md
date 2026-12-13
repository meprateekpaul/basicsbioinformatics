---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 29: Comparative RNA Structure and Stochastic Context-Free Grammars"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 29 — Comparative RNA Structure and Stochastic Context-Free Grammars
**Unit 5: RNA Structure Analysis**
Syllabus topic: Secondary structure prediction
Learning outcome: LO6 — Explain comparative (covariation, SCFG) evidence for RNA structure.
Notes: `lectures/U05_RNA_Structure/L29_Comparative_RNA_Structure_and_SCFGs.md`

---

## 1. Evolution preserves pairs, not bases

```text
Topic: Compensatory changes

  species 1:  G ... C
  species 2:  A ... U     both pair: the structure is conserved
```

- Two columns that change together are strong evidence of a base pair.
- Comparative analysis gave the rRNA and tRNA structures before crystals did.

---

## 2. Mutual information between columns

```text
Topic: M_ij = sum_ab f_ij(ab) log2 [ f_ij(ab) / (f_i(a) f_j(b)) ]

  Rfam RF00005 seed (954 tRNAs), 21 consensus pairs:
  mean M of paired columns 1.24 bits (max 1.75); random column pairs 0.10 bits
```

- High M: the two columns covary. Conserved columns give M = 0 (no variation).
- 96 % of base combinations at consensus pairs are WC or GU.

---

## 3. From HMMs to grammars

```text
Topic: Chomsky hierarchy

  regular grammars  = HMMs           (left-to-right, no long-range pairing)
  context-free      = SCFGs          (nested pairs: S -> a S b)
  context-sensitive = pseudoknots    (crossing pairs)
```

- An HMM cannot model pairs i..j at arbitrary distance; an SCFG can.

---

## 4. SCFG algorithms

```text
  CYK (Viterbi analogue): best parse, O(L^3)
  inside / outside (forward / backward analogues): probabilities
```

- Nussinov is a CYK on a very simple grammar; Zuker is a CYK with energy-derived rules.

---

## 5. Covariance models (Infernal, Rfam)

```text
Topic: Profile SCFG = the RNA analogue of a profile HMM

  cmalign of tRNA-Phe to RF00005: SS_cons gives 21 pairs, all 21 in the 1EHZ cloverleaf
```

- Pair states emit two bases with a 16-entry distribution: covariation built in.
- Rfam: >4000 families; Infernal: cmbuild, cmsearch, cmalign.

---

## 6. Consensus folding

- RNAalifold: fold an alignment, energy + covariation bonus.
- Works if the alignment is good; sequence-structure co-alignment (LocARNA) otherwise.

---

## 7. Summary

- Covariation is the strongest evidence for RNA pairs.
- SCFGs extend HMMs to nested pairs; CMs are profile SCFGs.
- Our tRNA: crystal, Rfam CM and RNAfold MFE agree.

