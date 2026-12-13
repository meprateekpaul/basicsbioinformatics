# Lecture 17 — Hidden Markov Models II: Forward, Backward and Training

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods (HMM background)
**Syllabus Topic:** Multiple alignment by profile HMM training (background)
**Primary Learning Outcome:** LO4 — Use the forward, backward and Baum–Welch algorithms.
**Textbook:** Durbin et al. (1998) §3.2–3.3
**Notebook / Practical:** U03_C3_Hidden_Markov_Models · S10 HMMER

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: Forward: sum instead of max
================================================================================
Topic: f_l(i+1) = e_l(x_{i+1}) sum_k f_k(i) a_kl;   P(x) = sum_k f_k(n)

  rolls 2, 6, 6:   f_F: 0.08333 0.014028 0.0026308
                   f_L: 0.05000 0.024583 0.011413     P(x) = 0.014044

Speaker Bullets:
* P(x) sums over all 2^n paths in O(nK^2).
* In logs, use log-sum-exp: log(e^a + e^b) = a + log(1 + e^(b-a)).
```

```
================================================================================
SLIDE 2: Backward and posterior decoding
================================================================================
Topic: b_k(i) = sum_l a_kl e_l(x_{i+1}) b_l(i+1);  P(pi_i = k | x) = f_k(i) b_k(i) / P(x)

  rolls 2, 6, 6: P(L) = 0.759, 0.817, 0.813

Speaker Bullets:
* Posterior gives a confidence per position, not just a label.
```

```
================================================================================
SLIDE 3: Viterbi vs posterior on 300 rolls
================================================================================
Topic: seed 2026

  log P(x) = -524.29     log P(x, best path) = -544.12
  per-roll agreement with truth: Viterbi 245/300, posterior 254/300

Speaker Bullets:
* The best path holds e^-19.8 of the probability: many paths matter.
* Posterior decoding maximises the expected number of correct positions.
```

```
================================================================================
SLIDE 4: Training with known paths
================================================================================
Topic: Count and normalise (ML), with pseudocounts

  a_kl = A_kl / sum_l' A_kl'      e_k(b) = E_k(b) / sum_b' E_k(b')

Speaker Bullets:
* Exactly Lecture 2's estimation, applied to transitions and emissions.
```

```
================================================================================
SLIDE 5: Baum-Welch (EM) with unknown paths
================================================================================
Topic: Expected counts from forward-backward

  A_kl = sum_x 1/P(x) sum_i f_k(i) a_kl e_l(x_{i+1}) b_l(i+1)
  E_k(b) = sum_x 1/P(x) sum_{i: x_i = b} f_k(i) b_k(i)

Speaker Bullets:
* Iterate: E-step (expected counts), M-step (normalise). Likelihood never decreases.
* Converges to a local optimum; start matters.
```

```
================================================================================
SLIDE 6: Baum-Welch on the casino
================================================================================
Topic: 10 x 300 rolls; start a_FL 0.2, a_LF 0.2, e_L(6) 0.25

  iteration   log-lik     a_FL    a_LF    e_L(6)
      0      -5298.49    0.211   0.187   0.331
     14      -5227.15    0.134   0.157   0.473
  truth                  0.050   0.100   0.500

Speaker Bullets:
* Emissions converge quickly; switching rates slowly - there are few switches.
* Viterbi training (count along the Viterbi path) is faster but cruder.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Forward = P(x); backward + forward = posteriors.
* Baum-Welch = EM with expected counts; local optima.
* Next: profile HMMs, where states are alignment columns.
```

---

## Detailed Technical Notes

### 1. Forward algorithm
f_k(i) = P(x₁…x_i, π_i = k). Recurrence: f_l(i+1) = e_l(x_{i+1}) Σ_k f_k(i) a_kl. Termination: P(x) = Σ_k f_k(n) (times end transitions if modelled). In log space the sum needs log-sum-exp to avoid underflow.

### 2. Backward algorithm
b_k(i) = P(x_{i+1}…x_n | π_i = k), with b_k(n) = 1 and b_k(i) = Σ_l a_kl e_l(x_{i+1}) b_l(i+1). Then P(π_i = k | x) = f_k(i) b_k(i)/P(x).

Example, rolls 2, 6, 6: b(3) = (1, 1). b_L(2) = 0.1 × 1/6 + 0.9 × 0.5 = 0.46667; f_L(2) b_L(2)/P(x) = 0.024583 × 0.46667 / 0.014044 = 0.817.

### 3. Decoding choices
Viterbi gives one consistent path; posterior decoding takes argmax_k P(π_i = k | x) at each i, which maximises the expected number of correctly labelled positions but may produce a path with zero probability. For the 300 rolls, posterior decoding is right at 254 positions against Viterbi's 245.

### 4. Training
With labelled paths, ML estimates are normalised counts. Without them, Baum–Welch alternates between computing expected counts with forward–backward and re-estimating parameters. Each iteration does not decrease log P(data). Durbin also describes Viterbi training (counts along the Viterbi path), which is faster but does not maximise the likelihood. In U03_C3, 15 iterations from a poor start raise log-likelihood from –5298.5 to –5227.2; e_L(6) reaches 0.473, while a_FL is still 0.134 (truth 0.05).

---

## Formative In-Class Checks

### Question 1
**Prompt:** Compute P(x = "66") summed over all paths for the casino HMM.
**Model Answer:** f_F(1) = 0.08333, f_L(1) = 0.25. f_F(2) = 1/6 × (0.08333 × 0.95 + 0.25 × 0.1) = 0.017361; f_L(2) = 0.5 × (0.08333 × 0.05 + 0.25 × 0.9) = 0.114583. P = **0.1319**.

### Question 2
**Prompt:** Why can posterior decoding give a path with probability zero?
**Model Answer:** It chooses each position independently; if the model forbids some transition between the chosen states, the combined path is impossible.

### Question 3
**Prompt:** Baum–Welch from two different starts gives two different likelihoods. Why, and what do you do?
**Model Answer:** EM finds local optima. Run from several starts (or add noise, as in profile HMM training) and keep the highest-likelihood model.

---

## Further Reading
- Durbin et al. (1998) §3.2–3.3, §11.6 (EM).
- Rabiner L.R. (1989) A tutorial on hidden Markov models. *Proc. IEEE* 77:257–286.
