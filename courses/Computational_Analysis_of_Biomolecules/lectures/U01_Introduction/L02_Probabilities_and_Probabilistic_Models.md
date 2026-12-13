# Lecture 2 — Probabilities and Probabilistic Models

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 1:** Introduction
**Syllabus Topic:** Probabilities and probabilistic models
**Primary Learning Outcome:** LO1 — Use probability, likelihood and Bayes' theorem to build and compare simple probabilistic models of sequences.
**Textbook:** Durbin et al. (1998) §1.2–1.3, §11.1–11.3
**Notebook / Practical:** U01_C2_Probabilistic_Models · S02 GenBank formats

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: A sequence as the outcome of a random process
================================================================================
Topic: The i.i.d. residue model

  P(x | M) = q_x1 * q_x2 * ... * q_xn        (independent, identically distributed)

  q = residue frequencies, sum over the alphabet = 1

Speaker Bullets:
* The simplest model: each residue drawn independently from one distribution.
* It is wrong (neighbouring residues are correlated) but useful as the
  "random" model against which every alignment score is measured.
* Work in logs: products of 150 probabilities underflow.
```

```
================================================================================
SLIDE 2: Joint, conditional, independent
================================================================================
Topic: Three rules are enough for this course

  P(A, B) = P(A | B) P(B)                    product rule
  P(A)    = sum over B of P(A, B)            sum rule (marginalisation)
  independence:  P(A, B) = P(A) P(B)

Speaker Bullets:
* Every algorithm in Durbin's book applies these rules in a clever order.
* The forward algorithm (Lecture 17) is the sum rule over hidden paths.
```

```
================================================================================
SLIDE 3: Bayes' theorem
================================================================================
Topic: From P(data | model) to P(model | data)

                 P(D | M) P(M)
  P(M | D) = ---------------------
              sum_M' P(D | M') P(M')

Speaker Bullets:
* The likelihood P(D | M) is what a model gives directly.
* The posterior P(M | D) is what we want: how plausible is the model now?
* The prior P(M) matters, especially when data are few.
```

```
================================================================================
SLIDE 4: The occasionally dishonest casino
================================================================================
Topic: Fair die (1/6 each) vs loaded die (6 with P = 0.5, others 0.1); prior P(loaded) = 0.01

  rolls          P(loaded | rolls)
  6              0.0294
  66             0.0833
  666            0.2143
  6666666666     0.9983
  1234561234     0.0003

Speaker Bullets:
* Three sixes are 27 times more likely under the loaded die, but the 1 % prior
  keeps the posterior at 0.21.
* Ten sixes overwhelm the prior.
* Same calculation as "is this region a CpG island?" or "is this a globin?"
```

```
================================================================================
SLIDE 5: Maximum likelihood estimates
================================================================================
Topic: Estimating q from counts

  q_a(ML) = n_a / N

  HBA_HUMAN, 142 residues: Cys appears once -> q_C = 1/142 = 0.0070
                          Ile never appears -> q_I = 0 / 142 = 0

Speaker Bullets:
* ML maximises P(data | q). With little data it overfits.
* A probability of zero is a claim of impossibility: any sequence with Ile
  would get probability 0 under the HBA model.
```

```
================================================================================
SLIDE 6: Pseudocounts and Dirichlet priors
================================================================================
Topic: Adding prior belief to counts

  q_a = (n_a + alpha_a) / (N + sum alpha)

  HBA, alpha = 1 for all 20:  q_C = (1+1)/(142+20) = 0.0123
                              q_I = (0+1)/(142+20) = 0.0062

Speaker Bullets:
* Equivalent to the posterior mean under a Dirichlet prior (Durbin 11.2).
* Pseudocounts return in profile HMMs (Lecture 18), where many columns have
  only a few observed residues.
```

```
================================================================================
SLIDE 7: Comparing two models with log-odds
================================================================================
Topic: The score that runs through the course

  S(x) = log2 [ P(x | M1) / P(x | M2) ] = sum_i log2 (p_xi / q_xi)

  globin composition model vs course background, bits per residue:
  LGB2 +0.017;  cytochrome c -0.080;  lysozyme -0.113

Speaker Bullets:
* Positive: M1 explains x better; negative: M2 does.
* Composition alone separates globins from non-globins only weakly;
  order (Lecture 3) and alignment (Unit 2) add much more.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Product, sum and Bayes' rules; likelihood vs posterior.
* ML estimates from counts; pseudocounts avoid zeros.
* Log-odds compares models; sums replace products.
* Notebook U01_C2 reproduces every number on these slides.
```

---

## Detailed Technical Notes

### 1. Probability distributions over residues

A probability distribution over an alphabet (20 amino acids, 4 bases) assigns q_a ≥ 0 to each letter with Σ q_a = 1. The **i.i.d. model** generates a sequence x = x₁…x_n by drawing each residue independently from q:

$$P(x \mid q) = \prod_{i=1}^{n} q_{x_i}, \qquad \log P(x \mid q) = \sum_{i=1}^{n} \log q_{x_i}.$$

Durbin calls this the **random model R**. It ignores order, which is exactly what we want from a null model: a sequence that scores well only because of its composition should not look significant.

### 2. Rules of probability

- Product rule: P(A, B) = P(A | B) P(B).
- Sum rule: P(A) = Σ_B P(A, B).
- Independence: P(A, B) = P(A) P(B), equivalently P(A | B) = P(A).
- Bayes' theorem follows from writing the product rule both ways:

$$P(M \mid D) = \frac{P(D \mid M)\,P(M)}{P(D)}, \qquad P(D) = \sum_{M'} P(D \mid M')\,P(M').$$

**Likelihood** P(D | M) is a function of the model for fixed data. It is not a probability distribution over models; the posterior is.

### 3. The occasionally dishonest casino (Durbin §1.3)

A casino uses a fair die most of the time and a loaded die (P(6) = 0.5, P(other) = 0.1 each) occasionally. With prior P(loaded) = 0.01 and three sixes:

- P(666 | fair) = (1/6)³ = 1/216 = 0.00463
- P(666 | loaded) = 0.5³ = 0.125
- P(loaded | 666) = 0.01 × 0.125 / (0.01 × 0.125 + 0.99 × 0.00463) = 0.00125 / 0.005833 = **0.2143**

With ten sixes, P(loaded | data) = **0.9983**. In odds form: posterior odds = prior odds × likelihood ratio. Three sixes give a likelihood ratio of 0.125 / 0.00463 = 27; prior odds 1:99; posterior odds 27:99 = 0.273, so P = 0.273/1.273 = 0.214.

### 4. Estimation from counts

**Maximum likelihood.** For counts n_a with total N, the q that maximises Π q_a^{n_a} is q_a = n_a/N (proof by Lagrange multipliers, Durbin §11.3). For HBA_HUMAN (142 residues) Cys and Trp each occur once, so q_C = q_W = 0.0070; Ile does not occur, so q_I = 0.

**Pseudocounts.** Adding α_a to each count gives q_a = (n_a + α_a)/(N + A), A = Σ α_a. With α = 1 (Laplace's rule), q_C = 2/162 = 0.0123 and q_I = 1/162 = 0.0062. This is the posterior mean of q under a Dirichlet(α) prior. Larger α pulls estimates toward the prior; as N grows the data dominate.

**MAP vs posterior mean.** The maximum a posteriori estimate under a Dirichlet prior is (n_a + α_a – 1)/(N + A – 20); with α = 1 it equals the ML estimate. That is why pseudocount methods usually use the posterior mean.

### 5. Log-odds comparison of models

Given two models M₁ (say, a globin composition) and M₂ (background), the log-odds score of x is

$$S(x) = \log_2 \frac{P(x \mid M_1)}{P(x \mid M_2)} = \sum_i \log_2 \frac{p_{x_i}}{q_{x_i}}.$$

Each residue contributes its own log ratio, so a table of 20 numbers scores any sequence. In U01_C2 the globin composition model (from the six Durbin globins with pseudocounts) scores LGB2 at +0.017 bits per residue and eight non-globins between –0.044 and –0.119. Composition alone is weak evidence; neighbouring residues (Markov chains) and alignment add far more.

---

## Worked Example: Bayes in odds form

A test region gives 10 sixes in 10 rolls.
1. Likelihood ratio: (0.5/(1/6))¹⁰ = 3¹⁰ = 59 049.
2. Prior odds: 0.01/0.99 = 0.0101.
3. Posterior odds: 59 049 × 0.0101 = 596.5.
4. Posterior probability: 596.5/597.5 = **0.9983**, as in the notebook.

---

## Formative In-Class Checks

### Question 1
**Prompt:** With the same casino prior, compute P(loaded | 66).

**Model Answer:** P(66 | fair) = 1/36 = 0.02778; P(66 | loaded) = 0.25. Posterior = 0.01 × 0.25 / (0.01 × 0.25 + 0.99 × 0.02778) = 0.0025/0.03 = **0.0833**.

### Question 2
**Prompt:** A 50-residue peptide has no Trp. Give the ML estimate of q_W and the Laplace (α = 1) estimate. Why does the difference matter for scoring?

**Model Answer:** ML: 0/50 = 0. Laplace: 1/70 = 0.0143. With q_W = 0, any sequence containing Trp has probability 0 and log-probability –∞ under the model, so one residue would veto every match. Pseudocounts keep unseen residues possible.

### Question 3
**Prompt:** Why is the posterior P(loaded | 666) only 0.21 although 666 is 27 times more likely under the loaded die?

**Model Answer:** The prior odds are 1:99 against the loaded die. Posterior odds = 27 × (1/99) = 0.27, i.e. P = 0.21. Strong evidence can still leave a hypothesis unlikely if it was very unlikely to begin with — the reason database searches need strict E-value thresholds.

---

## Further Reading
- Durbin et al. (1998) §1.2–1.3 and chapter 11.
- Eddy S.R. (2004) What is Bayesian statistics? *Nat. Biotechnol.* 22:1177–1178.
