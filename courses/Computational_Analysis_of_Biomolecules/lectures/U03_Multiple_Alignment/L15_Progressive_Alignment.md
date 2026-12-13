# Lecture 15 — Progressive Alignment

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods
**Syllabus Topic:** Progressive alignment methods
**Primary Learning Outcome:** LO4 — Carry out progressive alignment and explain its weaknesses.
**Textbook:** Durbin et al. (1998) §6.4–6.5
**Notebook / Practical:** U03_C2_Progressive_Alignment · S09 Clustal/MUSCLE

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Align the closest first
================================================================================
Topic: Feng & Doolittle (1987)

  1. all pairwise alignments -> distances
  2. guide tree (UPGMA or NJ)
  3. merge sequences / groups in tree order

Speaker Bullets:
* N(N-1)/2 pairwise alignments + N-1 merges: fast.
```

```
================================================================================
SLIDE 2: Distances for the nine human globins
================================================================================
Topic: 1 - identity of NW alignments (BLOSUM62, gap -8)

  HBB-HBD 0.07   HBG1-HBE 0.20   HBB-HBG1 0.27   HBA-HBZ 0.40
  MYG-NGB 0.80 (most distant pair)

Speaker Bullets:
* UPGMA joins HBB+HBD first, then HBG1+HBE, and adds NGB last.
```

```
================================================================================
SLIDE 3: Profile-profile alignment
================================================================================
Topic: Align columns of two groups with NW

  score(column A, column B) = average s over all residue pairs across groups

Speaker Bullets:
* A gap inserted into a group is inserted in every row of the group.
* "Once a gap, always a gap": earlier gaps are never moved.
```

```
================================================================================
SLIDE 4: ClustalW refinements
================================================================================
Topic: Thompson, Higgins & Gibson (1994)

Speaker Bullets:
* NJ guide tree; sequence weights from the tree.
* Matrix chosen by divergence (BLOSUM series).
* Position-specific gap penalties: lower in hydrophilic stretches (loops),
  higher near existing gaps.
```

```
================================================================================
SLIDE 5: Beyond ClustalW
================================================================================
Speaker Bullets:
* MUSCLE: k-mer distances, progressive, then iterative refinement (re-split the tree).
* T-Coffee: consistency with a library of pairwise alignments.
* Clustal Omega: mBed guide trees, HMM-HMM alignment (HHalign); scales to 10^5 sequences.
```

```
================================================================================
SLIDE 6: Comparing the tools
================================================================================
Topic: Nine human globins, SP (BLOSUM62, gap -8)

  toy progressive 5378 | ClustalW 5117 | MUSCLE 5014 | Clustal Omega 4689

Speaker Bullets:
* The toy optimises this very SP at each merge and places gaps poorly at the
  N-terminus: a better score under a crude model, a worse alignment.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Distances -> guide tree -> profile merges.
* Greedy; early errors persist; refinement and consistency reduce them.
```

---

## Detailed Technical Notes

### 1. The algorithm
Progressive alignment reduces MSA to N–1 pairwise alignments of profiles. Its weakness is greed: once two sequences are aligned, their relative gaps are fixed. Errors made among distant sequences at the top of the tree cannot be repaired later.

### 2. Guide trees
Guide trees are built from fast distances (identity of pairwise alignments, or k-mer counts in MUSCLE and Clustal Omega). They are not phylogenies and should not be reported as such. ClustalW 2.1 and Clustal Omega produced different guide trees for the nine globins (`*.dnd` in `data/expected/`), but both group the six haemoglobins and keep neuroglobin apart.

### 3. Profile alignment
The toy aligner in algos.py scores a column pair by the average BLOSUM62 score over all cross pairs (gap vs residue –8, gap vs gap 0) and aligns columns with linear-gap NW. Real programs use profile scores with sequence weights, affine gaps and position-specific penalties.

### 4. Iterative and consistency methods
MUSCLE refines by repeatedly splitting the tree at an edge, realigning the two sub-profiles and keeping the result if the objective improves. T-Coffee builds a library of pairwise alignments and rewards an MSA column pair that many intermediate sequences support ("consistency"). Clustal Omega aligns profile HMMs of the groups with HHalign.

---

## Worked Example: a column-pair score
Group A column (L, I), group B column (V). Cross pairs: L–V 1, I–V 3. Average = **2**. Group A column (L, –) vs B column (V): L–V 1, –V –8 → average **–3.5**.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Which pair of the nine human globins does a progressive aligner merge first, and why?
**Model Answer:** HBB and HBD: smallest distance (0.07; 93 % identity).

### Question 2
**Prompt:** Explain "once a gap, always a gap".
**Model Answer:** When two groups are aligned, gaps already in a group's rows stay; the new alignment can only add gap columns to whole groups. A misplaced early gap is never corrected.

### Question 3
**Prompt:** Name two ways modern aligners counter the greediness of progressive alignment.
**Model Answer:** Iterative refinement (MUSCLE) and consistency-based scoring (T-Coffee, ProbCons); also HMM-based profile comparison (Clustal Omega).

---

## Further Reading
- Durbin et al. (1998) §6.4–6.5.
- Thompson J.D., Higgins D.G., Gibson T.J. (1994) *Nucleic Acids Res.* 22:4673–4680.
- Edgar R.C. (2004) MUSCLE. *Nucleic Acids Res.* 32:1792–1797.
- Sievers F. et al. (2011) Clustal Omega. *Mol. Syst. Biol.* 7:539.
