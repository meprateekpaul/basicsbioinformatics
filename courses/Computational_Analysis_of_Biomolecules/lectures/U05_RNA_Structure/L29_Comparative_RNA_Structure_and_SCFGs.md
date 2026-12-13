# Lecture 29 — Comparative RNA Structure and Stochastic Context-Free Grammars

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 5:** RNA Structure Analysis
**Syllabus Topic:** Secondary structure prediction
**Primary Learning Outcome:** LO6 — Explain comparative (covariation, SCFG) evidence for RNA structure.
**Textbook:** Durbin et al. (1998) §10.3–10.5
**Notebook / Practical:** U05_C2 §6 · S13

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Evolution preserves pairs, not bases
================================================================================
Topic: Compensatory changes

  species 1:  G ... C
  species 2:  A ... U     both pair: the structure is conserved

Speaker Bullets:
* Two columns that change together are strong evidence of a base pair.
* Comparative analysis gave the rRNA and tRNA structures before crystals did.
```

```
================================================================================
SLIDE 2: Mutual information between columns
================================================================================
Topic: M_ij = sum_ab f_ij(ab) log2 [ f_ij(ab) / (f_i(a) f_j(b)) ]

  Rfam RF00005 seed (954 tRNAs), 21 consensus pairs:
  mean M of paired columns 1.24 bits (max 1.75); random column pairs 0.10 bits

Speaker Bullets:
* High M: the two columns covary. Conserved columns give M = 0 (no variation).
* 96 % of base combinations at consensus pairs are WC or GU.
```

```
================================================================================
SLIDE 3: From HMMs to grammars
================================================================================
Topic: Chomsky hierarchy

  regular grammars  = HMMs           (left-to-right, no long-range pairing)
  context-free      = SCFGs          (nested pairs: S -> a S b)
  context-sensitive = pseudoknots    (crossing pairs)

Speaker Bullets:
* An HMM cannot model pairs i..j at arbitrary distance; an SCFG can.
```

```
================================================================================
SLIDE 4: SCFG algorithms
================================================================================
  CYK (Viterbi analogue): best parse, O(L^3)
  inside / outside (forward / backward analogues): probabilities

Speaker Bullets:
* Nussinov is a CYK on a very simple grammar; Zuker is a CYK with energy-derived rules.
```

```
================================================================================
SLIDE 5: Covariance models (Infernal, Rfam)
================================================================================
Topic: Profile SCFG = the RNA analogue of a profile HMM

  cmalign of tRNA-Phe to RF00005: SS_cons gives 21 pairs, all 21 in the 1EHZ cloverleaf

Speaker Bullets:
* Pair states emit two bases with a 16-entry distribution: covariation built in.
* Rfam: >4000 families; Infernal: cmbuild, cmsearch, cmalign.
```

```
================================================================================
SLIDE 6: Consensus folding
================================================================================
Speaker Bullets:
* RNAalifold: fold an alignment, energy + covariation bonus.
* Works if the alignment is good; sequence-structure co-alignment (LocARNA) otherwise.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Covariation is the strongest evidence for RNA pairs.
* SCFGs extend HMMs to nested pairs; CMs are profile SCFGs.
* Our tRNA: crystal, Rfam CM and RNAfold MFE agree.
```

---

## Detailed Technical Notes

### 1. Covariation
In a correct alignment of homologous RNAs, positions i and j that pair change together (G–C ↔ A–U ↔ G–U). Mutual information quantifies this: for the 954-sequence Rfam RF00005 seed, the 21 columns pairs marked in SS_cons have mean MI 1.24 bits, while 200 random column pairs average 0.10 bits (computed for this lecture from `data/alignments/rf00005_trna_seed.sto`). Invariant pairs carry no MI even if they pair, so MI misses conserved helices; small samples inflate MI; phylogenetic correlation creates spurious covariation (corrected in tools such as R-scape).

### 2. SCFGs
A context-free grammar has production rules like S → aSu | gSc | aS | Sa | SS | ε. Assigning probabilities gives an SCFG; a parse tree of a sequence corresponds to a secondary structure. CYK finds the most probable parse (O(L³) time, O(L²) memory); the inside algorithm sums over parses; inside–outside estimates parameters (EM, like Baum–Welch).

### 3. Covariance models
A CM is an SCFG with a fixed architecture built from a consensus structure: MATP (pair), MATL/MATR (single), BIF (bifurcation) nodes, each with insert and delete states. Pair emission tables have 16 entries, learning which base combinations occur together. Infernal's cmalign aligned our tRNA-Phe to RF00005; its consensus structure line marks 21 pairs, identical to the crystal-derived cloverleaf.

---

## Worked Example: MI of two toy columns
Column i: G, G, A, A; column j: C, C, U, U (four sequences).
f_i(G) = f_i(A) = 0.5; f_j(C) = f_j(U) = 0.5; f_ij(GC) = f_ij(AU) = 0.5.
M_ij = 2 × 0.5 × log₂(0.5/(0.5 × 0.5)) = **1 bit**: perfect covariation of two states. If both columns were invariant (all G–C), M = 0.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why can an HMM not model RNA base pairing in general?
**Model Answer:** An HMM generates symbols left to right with finite memory; a pair between i and j at arbitrary distance requires remembering what was emitted at i, nested to any depth. Context-free grammars (S → aSb) generate such nested correlations.

### Question 2
**Prompt:** A helix is perfectly conserved across all sequences. What is its MI, and does that mean it is not paired?
**Model Answer:** MI = 0 because neither column varies. It may still be paired: covariation analysis cannot test invariant positions.

### Question 3
**Prompt:** Which SCFG algorithm corresponds to Viterbi, and which to forward?
**Model Answer:** CYK ↔ Viterbi; inside ↔ forward (outside ↔ backward).

---

## Further Reading
- Durbin et al. (1998) chapters 9–10.
- Eddy S.R., Durbin R. (1994) RNA sequence analysis using covariance models. *Nucleic Acids Res.* 22:2079–2088.
- Nawrocki E.P., Eddy S.R. (2013) Infernal 1.1. *Bioinformatics* 29:2933–2935.
- Kalvari I. et al. (2021) Rfam 14. *Nucleic Acids Res.* 49:D192–D200.
