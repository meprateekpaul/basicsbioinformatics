# Lecture 3 — Markov Chains and Model Comparison

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 1:** Introduction
**Syllabus Topic:** Probabilities and probabilistic models
**Primary Learning Outcome:** LO1 — Build and compare Markov-chain models of sequences.
**Textbook:** Durbin et al. (1998) §3.1
**Notebook / Practical:** U01_C3_Markov_Chains_and_CpG_Islands · S03 ORF finder

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Why CpG is rare
================================================================================
Topic: A biological signal in dinucleotide frequencies

  methylated C in CpG -> deamination -> T   (CG -> TG / CA over time)
  CpG islands: unmethylated, CG-rich stretches near many promoters

Speaker Bullets:
* In bulk human DNA, CG occurs at roughly a quarter of the frequency expected
  from C and G content.
* Islands (hundreds to a few thousand bp) keep the expected CG frequency.
* Question: can a model that looks only at the previous base find them?
```

```
================================================================================
SLIDE 2: First-order Markov chain
================================================================================
Topic: The next base depends on the current one

  P(x) = P(x1) * prod_{i>=2} a_{x(i-1) x(i)}
  a_st = P(x_i = t | x_(i-1) = s),   each row sums to 1

Speaker Bullets:
* 16 transition probabilities instead of 4 base frequencies.
* Estimated from counts c_st: a_st = c_st / sum_t' c_st' (plus pseudocounts).
* Still a probabilistic model: it gives P(x).
```

```
================================================================================
SLIDE 3: Training two chains on hg38
================================================================================
Topic: HOXA cluster, chr7:27,090,000-27,250,000 (160 kb), 36 UCSC CpG islands (31,216 bp)

  P(G | C):  inside islands (+) 0.272    outside (-) 0.079

Speaker Bullets:
* "+" chain: counts from the 36 annotated islands.
* "-" chain: counts from the rest of the region.
* All other transitions differ much less; the CG cell carries the signal.
```

```
================================================================================
SLIDE 4: The log-odds (beta) table
================================================================================
Topic: beta_st = log2 (a+_st / a-_st), bits

        A       C       G       T
  A  -0.482   0.316   0.436  -0.446
  C  -0.760   0.186   1.782  -0.644
  G  -0.625   0.570   0.157  -0.529
  T  -0.628   0.337   0.354  -0.390

Speaker Bullets:
* S(x) = sum of beta over consecutive pairs; divide by length for bits/base.
* beta_CG = 1.78 bits: one CG step is 3.4 times more likely inside an island.
```

```
================================================================================
SLIDE 5: Testing on the beta-globin locus
================================================================================
Topic: chr11:5,225,000-5,300,000 (75 kb), no annotated CpG island

  200-bp windows, step 100:  748 windows, 8 score > 0, max 0.216 bits/base
  training islands: 36 of 36 score > 0

Speaker Bullets:
* The globin locus is CpG-poor; the model agrees.
* A window score cannot say where an island begins or ends.
```

```
================================================================================
SLIDE 6: From windows to hidden states
================================================================================
Topic: Preview of Unit 3

  observed:  A C G C G T T A ...
  hidden:    - - + + + - - - ...   (island or not)

Speaker Bullets:
* Combine both chains in one model with hidden "+" and "-" states and
  switching probabilities: a hidden Markov model.
* Viterbi then labels every base; no window size to choose.
```

```
================================================================================
SLIDE 7: Markov chains and coding potential
================================================================================
Topic: Link to the ORF practical (S03)

  coding DNA has codon structure: a 5th-order (hexamer) or 3-periodic chain
  scores coding vs non-coding, as in GeneMark and Glimmer

Speaker Bullets:
* ORFfinder only looks for start and stop codons.
* Gene finders add a Markov-chain log-odds score for "looks like coding".
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Markov chain: P(next | current), trained by counting.
* Two chains -> a beta table -> log-odds score in bits.
* CpG islands: beta_CG = 1.78 bits; all 36 training islands score positive.
* Hidden states (Unit 3) solve the segmentation problem.
```

---

## Detailed Technical Notes

### 1. Markov chains

A first-order Markov chain over the alphabet {A, C, G, T} is defined by transition probabilities a_st = P(x_i = t | x_{i−1} = s) and a start distribution. Then

$$P(x) = P(x_1)\prod_{i=2}^{n} a_{x_{i-1}x_i}.$$

Higher-order chains condition on more previous bases (order k uses 4^k contexts). Durbin §3.1 adds begin and end states so that length is modelled too; for scoring fixed sequences we can ignore them.

**Estimation.** Count each dinucleotide c_st in the training sequences; a_st = c_st/Σ_t' c_st'. With pseudocounts, add 1 to each count. Note that this counts transitions within each training sequence, not across the boundary between two islands.

### 2. The CpG model on hg38

Training data (UCSC, hg38, fetched December 2026; `data/genomic/`):
- HOXA cluster, chr7:27,090,000–27,250,000 (160 kb), with the 36 CpG islands of the `cpgIslandExt` track (31,216 bp in total);
- "+" chain from island sequence, "−" chain from the rest.

Transition tables (rows: previous base; columns: next base), as printed by U01_C3:

| + | A | C | G | T |
|---|---|---|---|---|
| A | 0.231 | 0.222 | 0.395 | 0.152 |
| C | 0.173 | 0.350 | 0.272 | 0.204 |
| G | 0.169 | 0.352 | 0.347 | 0.133 |
| T | 0.116 | 0.307 | 0.338 | 0.239 |

| − | A | C | G | T |
|---|---|---|---|---|
| A | 0.322 | 0.178 | 0.292 | 0.207 |
| C | 0.294 | 0.308 | 0.079 | 0.319 |
| G | 0.260 | 0.237 | 0.311 | 0.192 |
| T | 0.179 | 0.243 | 0.265 | 0.313 |

The C→G transition is 0.272 inside islands and 0.079 outside. Durbin's book table (from 48 islands of an older assembly) shows the same pattern (0.274 vs 0.078).

### 3. Log-odds scores

For a sequence x,

$$S(x) = \log_2\frac{P(x \mid +)}{P(x \mid -)} = \sum_{i=2}^{n} \beta_{x_{i-1}x_i}, \qquad \beta_{st} = \log_2\frac{a^+_{st}}{a^-_{st}}.$$

Dividing by the number of transitions gives bits per base, so sequences of different length can be compared. In the notebook all 36 training islands score above zero. On the beta-globin locus (chr11:5,225,000–5,300,000, no annotated island), 200-bp windows stepped by 100 bp give 748 windows, 8 positive, maximum 0.216 bits/base.

### 4. Model comparison in general

The CpG test is an instance of the general recipe: two generative models, a log-likelihood ratio, a threshold. A threshold of 0 bits corresponds to equal prior probability of the two models; a prior favouring "not island" shifts it upward (Lecture 2). The same recipe gives substitution matrices (L4), BLAST bit scores (L10) and HMMER bit scores (L18).

### 5. Limitation: where are the boundaries?

A window scan needs a window length. Too short and the score is noisy; too long and small islands are diluted. Neither gives boundaries. The hidden Markov model (L16) has an island state and a non-island state with transition probabilities between them; the Viterbi path labels each base, and posterior decoding gives a probability per base.

---

## Worked Example: scoring a short sequence

Score x = CGCG with the β table.
1. Transitions: C→G, G→C, C→G.
2. S = β_CG + β_GC + β_CG = 1.782 + 0.570 + 1.782 = **4.134 bits**.
3. Per transition: 4.134/3 = **1.378 bits**, far above every window of the globin locus (max 0.216).

Score x = CAGT: β_CA + β_AG + β_GT = –0.760 + 0.436 – 0.529 = **–0.853 bits** (–0.284 per transition): background-like.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why does a first-order chain detect CpG islands but a zero-order (composition) model would detect them less well?

**Model Answer:** Islands are rich in C and G, which a composition model sees, but the defining feature is the CG dinucleotide, depleted outside islands by methyl-C deamination. Only a model that conditions on the previous base (P(G | C)) captures that: β_CG = 1.78 bits is the largest entry.

### Question 2
**Prompt:** Using the β table, which contributes more evidence for "island": one CG step or three GG steps?

**Model Answer:** One CG = 1.782 bits; three GG = 3 × 0.157 = 0.471 bits. One CG step carries almost four times as much evidence.

### Question 3
**Prompt:** Give one reason the window scan reports 8 positive windows in a region with no annotated island.

**Model Answer:** Short windows (200 bp) by chance contain a few CG steps; the scores are small (max 0.216 bits/base) and isolated. The `cpgIslandExt` track also requires minimum length, GC content and CpG observed/expected ratios, which these windows do not meet.

---

## Further Reading
- Durbin et al. (1998) §3.1.
- Gardiner-Garden M., Frommer M. (1987) CpG islands in vertebrate genomes. *J. Mol. Biol.* 196:261–282.
- UCSC Genome Browser, CpG Islands track description.
