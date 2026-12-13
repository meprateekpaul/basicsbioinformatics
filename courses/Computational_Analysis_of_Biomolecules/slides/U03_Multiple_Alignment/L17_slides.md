---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 17: Hidden Markov Models II: Forward, Backward and Training"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 17 — Hidden Markov Models II: Forward, Backward and Training
**Unit 3: Multiple Sequence Alignment Methods (HMM background)**
Syllabus topic: Multiple alignment by profile HMM training (background)
Learning outcome: LO4 — Use the forward, backward and Baum–Welch algorithms.
Notes: `lectures/U03_Multiple_Alignment/L17_Forward_Backward_and_Training.md`

---

## 1. Forward: sum instead of max

```text
Topic: f_l(i+1) = e_l(x_{i+1}) sum_k f_k(i) a_kl;   P(x) = sum_k f_k(n)

  rolls 2, 6, 6:   f_F: 0.08333 0.014028 0.0026308
                   f_L: 0.05000 0.024583 0.011413     P(x) = 0.014044
```

- P(x) sums over all 2^n paths in O(nK^2).
- In logs, use log-sum-exp: log(e^a + e^b) = a + log(1 + e^(b-a)).

---

## 2. Backward and posterior decoding

```text
Topic: b_k(i) = sum_l a_kl e_l(x_{i+1}) b_l(i+1);  P(pi_i = k | x) = f_k(i) b_k(i) / P(x)

  rolls 2, 6, 6: P(L) = 0.759, 0.817, 0.813
```

- Posterior gives a confidence per position, not just a label.

---

## 3. Viterbi vs posterior on 300 rolls

```text
Topic: seed 2026

  log P(x) = -524.29     log P(x, best path) = -544.12
  per-roll agreement with truth: Viterbi 245/300, posterior 254/300
```

- The best path holds e^-19.8 of the probability: many paths matter.
- Posterior decoding maximises the expected number of correct positions.

---

## 4. Training with known paths

```text
Topic: Count and normalise (ML), with pseudocounts

  a_kl = A_kl / sum_l' A_kl'      e_k(b) = E_k(b) / sum_b' E_k(b')
```

- Exactly Lecture 2's estimation, applied to transitions and emissions.

---

## 5. Baum-Welch (EM) with unknown paths

```text
Topic: Expected counts from forward-backward

  A_kl = sum_x 1/P(x) sum_i f_k(i) a_kl e_l(x_{i+1}) b_l(i+1)
  E_k(b) = sum_x 1/P(x) sum_{i: x_i = b} f_k(i) b_k(i)
```

- Iterate: E-step (expected counts), M-step (normalise). Likelihood never decreases.
- Converges to a local optimum; start matters.

---

## 6. Baum-Welch on the casino

```text
Topic: 10 x 300 rolls; start a_FL 0.2, a_LF 0.2, e_L(6) 0.25

  iteration   log-lik     a_FL    a_LF    e_L(6)
      0      -5298.49    0.211   0.187   0.331
     14      -5227.15    0.134   0.157   0.473
  truth                  0.050   0.100   0.500
```

- Emissions converge quickly; switching rates slowly - there are few switches.
- Viterbi training (count along the Viterbi path) is faster but cruder.

---

## 7. Summary

- Forward = P(x); backward + forward = posteriors.
- Baum-Welch = EM with expected counts; local optima.
- Next: profile HMMs, where states are alignment columns.

