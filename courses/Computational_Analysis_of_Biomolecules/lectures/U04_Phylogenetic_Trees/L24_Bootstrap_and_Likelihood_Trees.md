# Lecture 24 — Assessing Trees: the Bootstrap, and Likelihood Trees

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 4:** Building Phylogenetic Trees
**Syllabus Topic:** Assessing the trees: the bootstrap
**Primary Learning Outcome:** LO5 — Assess trees with the bootstrap and read a PhyML tree.
**Textbook:** Durbin et al. (1998) §7.5, §8.3–8.4
**Notebook / Practical:** U04_C3_Bootstrap_and_Tree_Comparison · S12 PhyML

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: The bootstrap (Felsenstein 1985)
================================================================================
  1. sample L columns with replacement from the L-column alignment
  2. rebuild the tree with the same method
  3. repeat 100-1000 times; support of a split = % of replicates containing it

Speaker Bullets:
* Measures how stable a split is to sampling of sites.
```

```
================================================================================
SLIDE 2: NJ bootstrap of cytochrome c (100 replicates)
================================================================================
  97  ARATH + NEUCR          95  HUMAN + MACMU
  91  fungi + plants + protists (vs animals)
  67  CROAT + HUMAN + MACMU   62  other mammals
  32-37 several deep splits

Speaker Bullets:
* High support for a plant + fungus pair is still biologically wrong.
* Rattlesnake with primates: a known oddity of cytochrome c data.
```

```
================================================================================
SLIDE 3: What support does not mean
================================================================================
Speaker Bullets:
* 95 % is not P(clade is true) = 0.95.
* Bootstrap cannot detect systematic error (wrong model, alignment errors,
  compositional bias, long-branch attraction): those give high support to wrong splits.
```

```
================================================================================
SLIDE 4: Likelihood trees in brief
================================================================================
Topic: P(alignment | tree, branch lengths, model)

  substitution model: rate matrix Q (JC, LG, WAG for proteins)
  P(t) = e^(Q t);  Felsenstein's pruning sums over ancestral states per site

Speaker Bullets:
* ML chooses the tree and branch lengths that maximise the likelihood.
* PhyML: fast hill-climbing (NNI/SPR) in tree space.
```

```
================================================================================
SLIDE 5: Reading PhyML output (S12)
================================================================================
Topic: PhyML 3.3, LG, 100 bootstraps, seed 2026

  Model of amino acids substitution: LG
  Log-likelihood: -1756.737
  tree with bootstrap labels, e.g. (CYC_ARATH,CYC_NEUCR)73

Speaker Bullets:
* Compare log-likelihoods only between trees/models on the same alignment.
```

```
================================================================================
SLIDE 6: Comparing trees
================================================================================
Topic: Robinson-Foulds = splits in one tree but not the other

  NJ vs PhyML: 6     UPGMA vs PhyML: 20     (max 32 for 19 taxa)

Speaker Bullets:
* Disagreements fall on short branches with low support.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Bootstrap = resample columns; support = sampling stability.
* ML trees: explicit model; PhyML reports log-likelihood and support.
* RF distance compares topologies.
```

---

## Detailed Technical Notes

### 1. Non-parametric bootstrap
Columns are treated as independent samples from an underlying distribution of site patterns. Resampling them mimics drawing new data. Each replicate tree is compared with the original tree split by split; the fraction containing a split is its support. Felsenstein noted that bootstrap support is a conservative measure of repeatability; Hillis & Bull (1993) found that under their simulation conditions ≥ 70 % often corresponded to ≥ 95 % probability of the clade being correct — a rule of thumb, not a theorem.

### 2. Maximum likelihood
For a tree T with branch lengths and a substitution model, the likelihood of one site is a sum over all assignments of ancestral states, computed efficiently by Felsenstein's pruning algorithm (a DP from leaves to root). Site likelihoods multiply (log-likelihoods add). ML searches tree space for the highest total. The LG model (Le & Gascuel 2008) is an empirical amino-acid replacement matrix.

### 3. Our data
PhyML 3.3 on the 19-sequence alignment (LG, 100 bootstraps, `--r_seed 2026`) gave log-likelihood –1756.737. The NJ tree (Kimura distances) differs from it by RF 6. Both group *Arabidopsis* with *Neurospora*, with support 97 (NJ) and 73 (PhyML). Cytochrome c is short (about 105 residues): few informative sites, so deep relationships are uncertain and susceptible to artefacts.

---

## Worked Example: a bootstrap replicate
Alignment columns 1–5; random indices (5, 1, 1, 4, 3) give a replicate made of columns 5, 1, 1, 4, 3. Column 2 is absent, column 1 appears twice. For sequences AKVGT, AKVGS, SRIGT, SRLGT the replicate rows are TAAGV, SAAGV, TSSGI, TSSGL.

---

## Formative In-Class Checks

### Question 1
**Prompt:** A clade has 52 % bootstrap support. How do you report it?
**Model Answer:** As weakly supported (below the usual 70 % threshold); the data do not robustly resolve it.

### Question 2
**Prompt:** Why can a wrong clade receive 97 % bootstrap support?
**Model Answer:** Bootstrap measures sampling error only. If the method is biased (wrong model, compositional bias, LBA, alignment error), resampled data repeat the same bias and the wrong clade is recovered every time.

### Question 3
**Prompt:** Suppose two PhyML runs on the same alignment reported log-likelihoods –1756.7 (LG) and –1771.2 (JTT). Which model fits better?
**Model Answer:** LG: higher log-likelihood with the same number of free parameters (both fixed empirical matrices).

---

## Further Reading
- Durbin et al. (1998) §7.5, chapter 8.
- Felsenstein J. (1985) Confidence limits on phylogenies. *Evolution* 39:783–791.
- Guindon S. et al. (2010) New algorithms and methods to estimate maximum-likelihood phylogenies: PhyML 3.0. *Syst. Biol.* 59:307–321.
