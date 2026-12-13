---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 1: Similarity, Homology and Alignment"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 1 — Similarity, Homology and Alignment
**Unit 1: Introduction**
Syllabus topic: Sequence similarity, homology, and alignment
Learning outcome: LO1 — Distinguish similarity, identity and homology, and use probabilistic models of sequences.
Notes: `lectures/U01_Introduction/L01_Similarity_Homology_and_Alignment.md`

---

## 1. What this course adds to Semester II

```text
Topic: From using tools to knowing what they compute

  Semester II (Concepts of Bioinformatics)     Semester IV (this course)
  ---------------------------------------      ------------------------------
  run BLAST, read the hit list                  why E = K m n e^(-lambda S)
  fill a 5 x 6 NW matrix by hand                affine gaps, linear space, banding
  look at a Clustal alignment                   SP scores, progressive DP, profile HMMs
  draw a UPGMA tree                             NJ, parsimony, bootstrap, ML output
  (not covered)                                 RNA folding by dynamic programming
```

- Every algorithm in this course is written in Python and checked against the real tool on the same molecules.
- Core text: Durbin, Eddy, Krogh & Mitchison, Biological Sequence Analysis (1998).
- Three threads all semester: globins, cytochrome c, yeast tRNA-Phe.

---

## 2. Similarity is measured, homology is inferred

```text
Topic: Three words that are not synonyms

  identity    fraction of aligned positions with the same residue (a number)
  similarity  score under a substitution matrix (a number)
  homology    descent from a common ancestor (yes or no)

  "HBA and HBB are 43.6 % homologous"   -> wrong
  "HBA and HBB are 43.6 % identical and homologous" -> right
```

- Homology is a hypothesis about history; similarity is the evidence for it.
- Orthologues diverged by speciation, paralogues by gene duplication.
- HBA and HBB are paralogues: the alpha/beta duplication is about 450 million years old.

---

## 3. Two globin pairs, two levels of evidence

```text
Topic: An easy pair and a twilight-zone pair (EMBOSS Needle, BLOSUM62, 10/0.5)

  pair            length   identity            Needle score
  HBA vs HBB      142/147  65/149  (43.6 %)    292.5
  HBA vs LGB2     142/154  26/159  (16.4 %)     40.5
```

- Above about 30 % identity over 100+ residues, protein homology is rarely in doubt.
- Below about 20-25 % is the twilight zone: alignment alone cannot decide.
- Leghaemoglobin is a globin (we know from its 3-D structure), yet the pairwise score is weak. Units 2 and 3 show how to quantify and improve on this.

---

## 4. What an alignment claims

```text
Topic: Positional homology

  HBA  MV-LSPADKTNVKAAWGKVGAHAGEYGAEALERMF
  HBB  MVHLTPEEKSAVTALWGKV--NVDEVGGEALGRLL
  (first 35 columns of the EMBOSS Needle alignment)
```

- Each column says: these residues descend from one ancestral residue.
- A gap says: an insertion or deletion happened on one lineage.
- An alignment is therefore a hypothesis, and different scoring schemes give different hypotheses.

---

## 5. Why we need a score

```text
Topic: Choosing among an astronomical number of alignments

  number of global alignments of two sequences of length n
  ~ 2^(2n) / sqrt(pi n)      n = 100 -> about 10^59
```

- We need (1) a score for any alignment and (2) an algorithm that finds the best one without listing them all.
- The score: a log-likelihood ratio (Lecture 4). The algorithm: dynamic programming (Lecture 5).
- The rest of the course asks: is the best score meaningful (Lectures 10-11)?

---

## 6. Probabilistic models of sequences

```text
Topic: The idea that runs through Durbin's book

  model M  ->  P(sequence | M)
  compare models by  log [ P(x | M1) / P(x | M2) ]

  M1 = related (match) model     M2 = random model     -> substitution scores
  M1 = CpG island chain          M2 = background chain -> CpG detection
  M1 = profile HMM of a family   M2 = background       -> Pfam / HMMER
```

- Scores in BLAST, HMMER and Infernal are all log-odds ratios of this form.
- Lectures 2 and 3 build the probability we need.

---

## 7. The three molecular threads

```text
Topic: The same molecules from week 1 to week 15

  Globins          Durbin's six; 9 human globins; Pfam PF00042 seed (73)
  Cytochrome c     human CYCS mRNA NM_018947; 19 orthologues for trees
  tRNA-Phe (yeast) PDB 1EHZ, 76 nt; Rfam RF00005
```

- You already know HBB from Semester II; the globin thread extends it.
- Each practical uses the same accessions, so lecture numbers and lab numbers agree.

---

## 8. Summary and this week's practical

- Identity and similarity are numbers; homology is an inference.
- Alignment asserts positional homology.
- We need scores (log-odds) and algorithms (DP), then statistics.
- S01: NCBI tour + PubMed searches for the original algorithm papers; Part B: U01_C1, Python for C programmers.

