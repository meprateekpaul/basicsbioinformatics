# Lecture 18 — Gene-Finding Software I: Prokaryotes (GLIMMER and Prodigal)

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Software programs for finding genes  
**Primary Learning Outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.  
**Teaching week:** 6 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Signals and Content
================================================================================
  signals: start codon, ribosome-binding site (Shine-Dalgarno, AGGAGG),
           stop codon, promoters and terminators
  content: codon usage, hexamer frequencies, GC3 periodicity

Speaker Bullets:
* ORF length alone ignores what coding DNA "looks like".
* Gene finders score content inside the ORF and signals at its edges.
```

```
================================================================================
SLIDE 2: Coding DNA Has Statistics
================================================================================
* Codon usage bias: E. coli uses CTG for ~50 % of leucines, CTA for ~4 %.
* Period-3 pattern: base composition differs by codon position.
* A model trained on known genes scores how "gene-like" each frame is.

Speaker Bullets:
* Highly expressed genes have the strongest bias (matched to abundant tRNAs).
```

```
================================================================================
SLIDE 3: Markov Models in Outline
================================================================================
* A k-th order Markov model gives P(next base | previous k bases).
* Train one model per codon position on coding DNA; another on non-coding.
* Score = log [ P(seq | coding) / P(seq | non-coding) ].

Speaker Bullets:
* Higher k captures more context but needs more training data.
* No mathematics required here: the idea is "compare two probabilities".
```

```
================================================================================
SLIDE 4: GLIMMER's Interpolated Markov Model (IMM / ICM)
================================================================================
* Uses long contexts (up to 8th order) where data are plentiful, short
  contexts where they are not, and blends them ("interpolates").
* GLIMMER3 uses an interpolated context model (ICM).
* Trained on the genome itself: no external training set needed.

Speaker Bullets:
* GLIMMER: Salzberg, Delcher, Kasif and White (1998); GLIMMER3: Delcher et al. (2007).
```

```
================================================================================
SLIDE 5: The GLIMMER3 Workflow (Practical S04)
================================================================================
  long-orfs -n -t 1.15 genome.fasta run.longorfs
  extract -t genome.fasta run.longorfs > run.train
  build-icm -r run.icm < run.train
  glimmer3 -o50 -g110 -t30 genome.fasta run.icm run

Speaker Bullets:
* long-orfs picks long non-overlapping ORFs as a training set.
* -o50 max overlap (bp), -g110 min gene length, -t30 score threshold.
* Output run.predict: orfID start end frame score.
```

```
================================================================================
SLIDE 6: Prodigal
================================================================================
* Hyatt et al. (2010): dynamic programming over all start/stop pairs.
* Learns RBS motif, start-codon usage and coding statistics from the genome.
* Metagenomic mode (-p meta) uses pre-trained models for short sequences.

Speaker Bullets:
* Prodigal runs inside Prokka and Bakta.
* Better start-codon calls than GLIMMER because it models the RBS.
```

```
================================================================================
SLIDE 7: Results on the Course Genomes (U03_C2)
================================================================================
  genome   tool       predicted  TP    sensitivity  PPV
  lambda   GLIMMER        64     59      0.831      0.922
  lambda   Prodigal       62     62      0.873      1.000
  K-12     GLIMMER     4,397  4,055      0.945      0.922
  K-12     Prodigal    4,319  4,119      0.960      0.954

  start agreement on K-12: GLIMMER 75.4 %, Prodigal 94.2 %

Speaker Bullets:
* Real outputs of GLIMMER 3.02 and Prodigal 2.6.3 (data/expected/).
* Lambda is too short to train on; pre-trained models help.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Gene finders combine content (codon statistics) and signals (RBS, starts).
* GLIMMER3: self-trained interpolated context models.
* Prodigal: dynamic programming with RBS and start models.
* Both exceed 0.9 sensitivity on E. coli; starts remain the hard part.

Speaker Bullets:
* Practical S04 runs both; S05 evaluates them.
```

---

## Detailed Comprehensive Technical Notes

### 1. Why statistics beat length

Coding sequence carries a period-3 signal because of the genetic code and codon usage bias. In *E. coli*, for example, leucine is encoded mostly by CTG, and the third codon position is enriched in G and C in many genes. A model that has learned these frequencies can tell a real gene from a random ORF of the same length.

### 2. Markov models

A k-th order Markov chain predicts each base from the k preceding bases. A gene finder trains three such models, one per codon position, on known coding sequence, and one on non-coding sequence. For a candidate ORF the log-likelihood ratio of coding versus non-coding is computed in each frame; the true frame scores highest. A 5th-order model (hexamer statistics, as in GeneMark) has 4⁶ = 4,096 parameters per position.

### 3. GLIMMER

GLIMMER (Gene Locator and Interpolated Markov ModelER) uses **interpolated** Markov models: for each context it uses the longest context that has enough training examples and combines estimates of different orders with weights. GLIMMER3 replaced the IMM with an **interpolated context model (ICM)** that chooses which preceding positions to condition on. Training data come from the genome itself: `long-orfs` finds long ORFs unlikely to be false (`-n` without overlaps, `-t 1.15` entropy-distance threshold), `extract` pulls their sequences, and `build-icm -r` builds a model (`-r` trains on reverse orientation too). `glimmer3` then scores all ORFs and resolves overlaps.

### 4. Prodigal

Prodigal (PROkaryotic DYnamic programming Gene-finding ALgorithm) first scans the genome for GC frame plot bias to build a preliminary training set, then learns the RBS motif and spacer, start-codon preferences and coding hexamer scores. Dynamic programming chooses the best set of non-overlapping genes. In metagenomic mode it selects among 50 pre-computed models by GC content, which is why it works on the 48-kb lambda genome and on short contigs.

### 5. Evaluating predictions

Predictions are compared with a reference annotation by the stop codon and strand (gene level), then separately by start codon. Measures: sensitivity = TP/(TP + FN), positive predictive value (often called specificity in gene-finding papers) = TP/(TP + FP). The course results are in Slide 7 and notebook U03_C2.

---

## Worked Example: Reading a GLIMMER Prediction

From `data/expected/glimmer3_ecoli_k12.predict`:

```
orf00001      343     2799  +1    11.98
orf00002     2801     3733  +2    11.20
```

**Step 1.** orf00001 is on the plus strand from 343 to 2799, frame +1, score 11.98.  
**Step 2.** RefSeq *thrA* is 337..2799: the stop matches (true positive), but GLIMMER chose a start 6 bp downstream. This is a typical start-codon disagreement.  
**Step 3.** orf00002 (2801..3733) matches *thrB* exactly. Its length is 933 bp = 311 codons including the stop, so the protein has 310 amino acids (the `qlen` of 310 in the BLAST table of U03_C3).

---

## Formative In-Class Checks

### Question 1
What does GLIMMER use as training data if no genes of the organism are known?  
**Answer:** Long non-overlapping ORFs from the genome itself, selected by `long-orfs`.

### Question 2
Why does Prodigal predict start codons more accurately than GLIMMER?  
**Answer:** It models the ribosome-binding site motif and spacing and the organism's start-codon preferences when choosing among candidate starts.

### Question 3
A tool predicts 500 genes; 450 match the 480 reference genes. Compute sensitivity and PPV.  
**Answer:** Sensitivity = 450/480 = 0.938; PPV = 450/500 = 0.900.
