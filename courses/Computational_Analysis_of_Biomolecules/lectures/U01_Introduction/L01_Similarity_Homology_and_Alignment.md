# Lecture 1 — Similarity, Homology and Alignment

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 1:** Introduction
**Syllabus Topic:** Sequence similarity, homology, and alignment
**Primary Learning Outcome:** LO1 — Distinguish similarity, identity and homology, and use probabilistic models of sequences.
**Textbook:** Durbin et al. (1998) §1.1
**Notebook / Practical:** U01_C1_Python_for_Sequence_Analysis · S01 NCBI and Entrez literature

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: What this course adds to Semester II
================================================================================
Topic: From using tools to knowing what they compute

  Semester II (Concepts of Bioinformatics)     Semester IV (this course)
  ---------------------------------------      ------------------------------
  run BLAST, read the hit list                  why E = K m n e^(-lambda S)
  fill a 5 x 6 NW matrix by hand                affine gaps, linear space, banding
  look at a Clustal alignment                   SP scores, progressive DP, profile HMMs
  draw a UPGMA tree                             NJ, parsimony, bootstrap, ML output
  (not covered)                                 RNA folding by dynamic programming

Speaker Bullets:
* Every algorithm in this course is written in Python and checked against the
  real tool on the same molecules.
* Core text: Durbin, Eddy, Krogh & Mitchison, Biological Sequence Analysis (1998).
* Three threads all semester: globins, cytochrome c, yeast tRNA-Phe.
```

```
================================================================================
SLIDE 2: Similarity is measured, homology is inferred
================================================================================
Topic: Three words that are not synonyms

  identity    fraction of aligned positions with the same residue (a number)
  similarity  score under a substitution matrix (a number)
  homology    descent from a common ancestor (yes or no)

  "HBA and HBB are 43.6 % homologous"   -> wrong
  "HBA and HBB are 43.6 % identical and homologous" -> right

Speaker Bullets:
* Homology is a hypothesis about history; similarity is the evidence for it.
* Orthologues diverged by speciation, paralogues by gene duplication.
* HBA and HBB are paralogues: the alpha/beta duplication is about 450 million years old.
```

```
================================================================================
SLIDE 3: Two globin pairs, two levels of evidence
================================================================================
Topic: An easy pair and a twilight-zone pair (EMBOSS Needle, BLOSUM62, 10/0.5)

  pair            length   identity            Needle score
  HBA vs HBB      142/147  65/149  (43.6 %)    292.5
  HBA vs LGB2     142/154  26/159  (16.4 %)     40.5

Speaker Bullets:
* Above about 30 % identity over 100+ residues, protein homology is rarely in doubt.
* Below about 20-25 % is the twilight zone: alignment alone cannot decide.
* Leghaemoglobin is a globin (we know from its 3-D structure), yet the
  pairwise score is weak. Units 2 and 3 show how to quantify and improve on this.
```

```
================================================================================
SLIDE 4: What an alignment claims
================================================================================
Topic: Positional homology

  HBA  MV-LSPADKTNVKAAWGKVGAHAGEYGAEALERMF
  HBB  MVHLTPEEKSAVTALWGKV--NVDEVGGEALGRLL
  (first 35 columns of the EMBOSS Needle alignment)

Speaker Bullets:
* Each column says: these residues descend from one ancestral residue.
* A gap says: an insertion or deletion happened on one lineage.
* An alignment is therefore a hypothesis, and different scoring schemes give
  different hypotheses.
```

```
================================================================================
SLIDE 5: Why we need a score
================================================================================
Topic: Choosing among an astronomical number of alignments

  number of global alignments of two sequences of length n
  ~ 2^(2n) / sqrt(pi n)      n = 100 -> about 10^59

Speaker Bullets:
* We need (1) a score for any alignment and (2) an algorithm that finds the best
  one without listing them all.
* The score: a log-likelihood ratio (Lecture 4). The algorithm: dynamic
  programming (Lecture 5).
* The rest of the course asks: is the best score meaningful (Lectures 10-11)?
```

```
================================================================================
SLIDE 6: Probabilistic models of sequences
================================================================================
Topic: The idea that runs through Durbin's book

  model M  ->  P(sequence | M)
  compare models by  log [ P(x | M1) / P(x | M2) ]

  M1 = related (match) model     M2 = random model     -> substitution scores
  M1 = CpG island chain          M2 = background chain -> CpG detection
  M1 = profile HMM of a family   M2 = background       -> Pfam / HMMER

Speaker Bullets:
* Scores in BLAST, HMMER and Infernal are all log-odds ratios of this form.
* Lectures 2 and 3 build the probability we need.
```

```
================================================================================
SLIDE 7: The three molecular threads
================================================================================
Topic: The same molecules from week 1 to week 15

  Globins          Durbin's six; 9 human globins; Pfam PF00042 seed (73)
  Cytochrome c     human CYCS mRNA NM_018947; 19 orthologues for trees
  tRNA-Phe (yeast) PDB 1EHZ, 76 nt; Rfam RF00005

Speaker Bullets:
* You already know HBB from Semester II; the globin thread extends it.
* Each practical uses the same accessions, so lecture numbers and lab numbers agree.
```

```
================================================================================
SLIDE 8: Summary and this week's practical
================================================================================
Speaker Bullets:
* Identity and similarity are numbers; homology is an inference.
* Alignment asserts positional homology.
* We need scores (log-odds) and algorithms (DP), then statistics.
* S01: NCBI tour + PubMed searches for the original algorithm papers;
  Part B: U01_C1, Python for C programmers.
```

---

## Detailed Technical Notes

### 1. Identity, similarity and homology

Two aligned sequences have an **identity** (the fraction of aligned, ungapped columns with identical residues) and a **similarity score** (the sum of substitution scores and gap penalties under a chosen scoring scheme). Both are numbers computed from an alignment, and both depend on that alignment.

**Homology** is different in kind: two sequences are homologous if they descend from a common ancestral sequence. Homology is either true or false; it has no percentage. Phrases such as "70 % homologous" confuse the evidence with the conclusion.

Homologues come in two main kinds:
- **Orthologues** diverged by speciation (human HBB and mouse HBB). Their tree follows the species tree, which is why Unit 4 uses cytochrome c, a single-copy gene in most eukaryotes.
- **Paralogues** diverged by gene duplication within a genome (human HBA and HBB; human myoglobin and the haemoglobins).

### 2. The twilight zone

Identity between unrelated proteins is not zero. Two random protein sequences, optimally aligned with gaps allowed, typically reach 15–25 % identity, because the alignment algorithm is free to choose where to put gaps. Rost (1999) showed that for alignments longer than about 100 residues, identity above about 30 % almost always reflects homology, while below about 25 % true and false pairs overlap: the "twilight zone".

The two globin pairs of this course sit on either side of the line (EMBOSS Needle 6.6.0, EBLOSUM62, gap open 10, extend 0.5; files in `data/expected/`):

| Pair | Lengths | Identity (Needle) | Needle score | Water (local) |
|---|---|---|---|---|
| HBA_HUMAN vs HBB_HUMAN | 142, 147 | 65/149 (43.6 %) | 292.5 | 293.5, 63/145 (43.4 %) |
| HBA_HUMAN vs LGB2_LUPLU | 142, 154 | 26/159 (16.4 %) | 40.5 | 48.5, 25/136 (18.4 %) |

Leghaemoglobin from lupin root nodules has the globin fold and binds haem, so it is homologous to the human globins. The sequence evidence alone is weak. Lecture 11 tests this score against shuffled sequences, and Lecture 18 shows that a profile HMM built from many globins finds LGB2 with an E-value near 10⁻²⁸.

### 3. What an alignment asserts

A pairwise alignment places residues in columns. Each column with two residues asserts that they descend from one ancestral position; each gap asserts an insertion or deletion. The best alignment under a scoring scheme is the most plausible history *under that scheme's assumptions*. When identity is high, all reasonable schemes give nearly the same alignment. In the twilight zone, different gap penalties move gaps around (U02_C3 §6 shows this for HBA vs LGB2).

Structural alignments (superposing 3-D structures) give an independent reference. Benchmarks such as BAliBASE use them to judge sequence aligners.

### 4. Why a probabilistic view

Durbin et al. build the subject on one idea: a model M assigns a probability P(x | M) to a sequence x, and two models are compared through the log-odds ratio log P(x | M₁)/P(x | M₂). This gives, in later lectures:
- substitution scores (match model vs independent residues, L4);
- CpG-island detection (two Markov chains, L3);
- the pair HMM, whose Viterbi path is the Gotoh alignment (L7);
- profile HMMs for protein families (L18);
- covariance models for RNA families (L29).

Probabilities also give the statistics: how often a score this high occurs by chance (L10–L11).

### 5. Counting alignments

The number of global alignments of two sequences of length n is

$$\binom{2n}{n} \approx \frac{2^{2n}}{\sqrt{\pi n}}$$

(Durbin §2.3, counting alignments with no gap opposite a gap). For n = 100 this is about 9 × 10⁵⁸. Dynamic programming finds the best one in about n² steps because the best alignment of two prefixes can be built from the best alignments of shorter prefixes.

---

## Worked Example: identity from an alignment

From the Needle alignment of HBA and HBB (first 35 columns, as on slide 4):

```
HBA  MV-LSPADKTNVKAAWGKVGAHAGEYGAEALERMF
HBB  MVHLTPEEKSAVTALWGKV--NVDEVGGEALGRLL
```

1. Count columns where neither row has a gap: 35 columns minus 3 gap columns = 32.
2. Count identical pairs column by column: M, V, L, P, K, V, A, W, G, K, V, E, G, E, A, L, R — 17.
3. Identity over this stretch = 17/32 = 53.1 %. Over the full alignment Needle reports 65/149 = 43.6 %, with gap columns included in the denominator (EMBOSS convention).

Percent identity therefore depends on the denominator chosen (aligned columns, shorter length, or alignment length). Always state which.

---

## Formative In-Class Checks

### Question 1
**Prompt:** A report says "mouse and human HBB are 80 % homologous". Rewrite the sentence correctly.

**Model Answer:** "Mouse and human HBB are homologous (orthologous) and about 80 % identical over their aligned length." Homology is a yes/no statement about common ancestry; the percentage belongs to identity.

### Question 2
**Prompt:** Why does HBA vs LGB2 at 16 % identity not prove the two proteins are unrelated?

**Model Answer:** Random protein pairs reach 15–25 % identity after gapped alignment, so 16 % is consistent with both a distant relationship and no relationship. The pairwise evidence is inconclusive; other evidence (3-D structure, profile methods using many family members) shows LGB2 is a globin.

### Question 3
**Prompt:** HBA and HBB are both in human. Are they orthologues or paralogues? What about human HBB and horse HBB?

**Model Answer:** HBA and HBB arose by gene duplication in an early vertebrate ancestor, so they are paralogues. Human and horse HBB diverged at the speciation of the two lineages, so they are orthologues.

---

## Further Reading
- Durbin et al. (1998) chapter 1 and §2.1.
- Rost B. (1999) Twilight zone of protein sequence alignments. *Protein Eng.* 12:85–94.
- Koonin E.V. (2005) Orthologs, paralogs, and evolutionary genomics. *Annu. Rev. Genet.* 39:309–338.
