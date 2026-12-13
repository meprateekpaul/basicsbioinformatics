---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 2: Probabilities and Probabilistic Models"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 2 — Probabilities and Probabilistic Models
**Unit 1: Introduction**
Syllabus topic: Probabilities and probabilistic models
Learning outcome: LO1 — Use probability, likelihood and Bayes' theorem to build and compare simple probabilistic models of sequences.
Notes: `lectures/U01_Introduction/L02_Probabilities_and_Probabilistic_Models.md`

---

## 1. A sequence as the outcome of a random process

```text
Topic: The i.i.d. residue model

  P(x | M) = q_x1 * q_x2 * ... * q_xn        (independent, identically distributed)

  q = residue frequencies, sum over the alphabet = 1
```

- The simplest model: each residue drawn independently from one distribution.
- It is wrong (neighbouring residues are correlated) but useful as the "random" model against which every alignment score is measured.
- Work in logs: products of 150 probabilities underflow.

---

## 2. Joint, conditional, independent

```text
Topic: Three rules are enough for this course

  P(A, B) = P(A | B) P(B)                    product rule
  P(A)    = sum over B of P(A, B)            sum rule (marginalisation)
  independence:  P(A, B) = P(A) P(B)
```

- Every algorithm in Durbin's book applies these rules in a clever order.
- The forward algorithm (Lecture 17) is the sum rule over hidden paths.

---

## 3. Bayes' theorem

```text
Topic: From P(data | model) to P(model | data)

                 P(D | M) P(M)
  P(M | D) = ---------------------
              sum_M' P(D | M') P(M')
```

- The likelihood P(D | M) is what a model gives directly.
- The posterior P(M | D) is what we want: how plausible is the model now?
- The prior P(M) matters, especially when data are few.

---

## 4. The occasionally dishonest casino

```text
Topic: Fair die (1/6 each) vs loaded die (6 with P = 0.5, others 0.1); prior P(loaded) = 0.01

  rolls          P(loaded | rolls)
  6              0.0294
  66             0.0833
  666            0.2143
  6666666666     0.9983
  1234561234     0.0003
```

- Three sixes are 27 times more likely under the loaded die, but the 1 % prior keeps the posterior at 0.21.
- Ten sixes overwhelm the prior.
- Same calculation as "is this region a CpG island?" or "is this a globin?"

---

## 5. Maximum likelihood estimates

```text
Topic: Estimating q from counts

  q_a(ML) = n_a / N

  HBA_HUMAN, 142 residues: Cys appears once -> q_C = 1/142 = 0.0070
                          Ile never appears -> q_I = 0 / 142 = 0
```

- ML maximises P(data | q). With little data it overfits.
- A probability of zero is a claim of impossibility: any sequence with Ile would get probability 0 under the HBA model.

---

## 6. Pseudocounts and Dirichlet priors

```text
Topic: Adding prior belief to counts

  q_a = (n_a + alpha_a) / (N + sum alpha)

  HBA, alpha = 1 for all 20:  q_C = (1+1)/(142+20) = 0.0123
                              q_I = (0+1)/(142+20) = 0.0062
```

- Equivalent to the posterior mean under a Dirichlet prior (Durbin 11.2).
- Pseudocounts return in profile HMMs (Lecture 18), where many columns have only a few observed residues.

---

## 7. Comparing two models with log-odds

```text
Topic: The score that runs through the course

  S(x) = log2 [ P(x | M1) / P(x | M2) ] = sum_i log2 (p_xi / q_xi)

  globin composition model vs course background, bits per residue:
  LGB2 +0.017;  cytochrome c -0.080;  lysozyme -0.113
```

- Positive: M1 explains x better; negative: M2 does.
- Composition alone separates globins from non-globins only weakly; order (Lecture 3) and alignment (Unit 2) add much more.

---

## 8. Summary

- Product, sum and Bayes' rules; likelihood vs posterior.
- ML estimates from counts; pseudocounts avoid zeros.
- Log-odds compares models; sums replace products.
- Notebook U01_C2 reproduces every number on these slides.

