---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 3: Markov Chains and Model Comparison"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 3 — Markov Chains and Model Comparison
**Unit 1: Introduction**
Syllabus topic: Probabilities and probabilistic models
Learning outcome: LO1 — Build and compare Markov-chain models of sequences.
Notes: `lectures/U01_Introduction/L03_Markov_Chains_and_Model_Comparison.md`

---

## 1. Why CpG is rare

```text
Topic: A biological signal in dinucleotide frequencies

  methylated C in CpG -> deamination -> T   (CG -> TG / CA over time)
  CpG islands: unmethylated, CG-rich stretches near many promoters
```

- In bulk human DNA, CG occurs at roughly a quarter of the frequency expected from C and G content.
- Islands (hundreds to a few thousand bp) keep the expected CG frequency.
- Question: can a model that looks only at the previous base find them?

---

## 2. First-order Markov chain

```text
Topic: The next base depends on the current one

  P(x) = P(x1) * prod_{i>=2} a_{x(i-1) x(i)}
  a_st = P(x_i = t | x_(i-1) = s),   each row sums to 1
```

- 16 transition probabilities instead of 4 base frequencies.
- Estimated from counts c_st: a_st = c_st / sum_t' c_st' (plus pseudocounts).
- Still a probabilistic model: it gives P(x).

---

## 3. Training two chains on hg38

```text
Topic: HOXA cluster, chr7:27,090,000-27,250,000 (160 kb), 36 UCSC CpG islands (31,216 bp)

  P(G | C):  inside islands (+) 0.272    outside (-) 0.079
```

- "+" chain: counts from the 36 annotated islands.
- "-" chain: counts from the rest of the region.
- All other transitions differ much less; the CG cell carries the signal.

---

## 4. The log-odds (beta) table

```text
Topic: beta_st = log2 (a+_st / a-_st), bits

        A       C       G       T
  A  -0.482   0.316   0.436  -0.446
  C  -0.760   0.186   1.782  -0.644
  G  -0.625   0.570   0.157  -0.529
  T  -0.628   0.337   0.354  -0.390
```

- S(x) = sum of beta over consecutive pairs; divide by length for bits/base.
- beta_CG = 1.78 bits: one CG step is 3.4 times more likely inside an island.

---

## 5. Testing on the beta-globin locus

```text
Topic: chr11:5,225,000-5,300,000 (75 kb), no annotated CpG island

  200-bp windows, step 100:  748 windows, 8 score > 0, max 0.216 bits/base
  training islands: 36 of 36 score > 0
```

- The globin locus is CpG-poor; the model agrees.
- A window score cannot say where an island begins or ends.

---

## 6. From windows to hidden states

```text
Topic: Preview of Unit 3

  observed:  A C G C G T T A ...
  hidden:    - - + + + - - - ...   (island or not)
```

- Combine both chains in one model with hidden "+" and "-" states and switching probabilities: a hidden Markov model.
- Viterbi then labels every base; no window size to choose.

---

## 7. Markov chains and coding potential

```text
Topic: Link to the ORF practical (S03)

  coding DNA has codon structure: a 5th-order (hexamer) or 3-periodic chain
  scores coding vs non-coding, as in GeneMark and Glimmer
```

- ORFfinder only looks for start and stop codons.
- Gene finders add a Markov-chain log-odds score for "looks like coding".

---

## 8. Summary

- Markov chain: P(next | current), trained by counting.
- Two chains -> a beta table -> log-odds score in bits.
- CpG islands: beta_CG = 1.78 bits; all 36 training islands score positive.
- Hidden states (Unit 3) solve the segmentation problem.

