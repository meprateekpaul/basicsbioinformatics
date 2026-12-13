---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 16: Hidden Markov Models I: the Viterbi Algorithm"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 16 — Hidden Markov Models I: the Viterbi Algorithm
**Unit 3: Multiple Sequence Alignment Methods (HMM background)**
Syllabus topic: Multiple alignment by profile HMM training (background)
Learning outcome: LO4 — Use hidden Markov models: Viterbi decoding.
Notes: `lectures/U03_Multiple_Alignment/L16_Hidden_Markov_Models_Viterbi.md`

---

## 1. Hidden states

```text
Topic: We see the rolls, not the die

  states  F (fair), L (loaded)       a_FF 0.95  a_FL 0.05  a_LL 0.90  a_LF 0.10
  emissions F: 1/6 each;  L: P(6) = 0.5, others 0.1;  start 0.5 / 0.5
```

- An HMM = a Markov chain of hidden states + an emission distribution per state.
- CpG islands (Lecture 3) are the same structure: hidden +/- , observed bases.

---

## 2. Joint probability of rolls and path

```text
Topic: P(x, pi) = a_0,pi1 * prod_i e_pi_i(x_i) a_pi_i,pi_i+1
```

- Every path pi has a probability; the decoding question is which path.
- There are 2^n paths for n rolls.

---

## 3. Viterbi recurrence

```text
Topic: v_l(i+1) = e_l(x_{i+1}) max_k v_k(i) a_kl

  keep ptr_i(l) = argmax_k; trace back from the best final state
  in logs: V_l(i+1) = log e_l(x_{i+1}) + max_k [ V_k(i) + log a_kl ]
```

- O(n K^2) for K states: linear in sequence length.
- Same DP structure as alignment: the best path through a lattice.

---

## 4. Viterbi by hand: rolls 2, 6, 6

```text
              roll 2       roll 6        roll 6
  v_F       0.08333      0.013194      0.0020891
  v_L       0.05000      0.022500      0.010125

  best path LLL, P = 0.010125
```

- v_L(2) = 0.5 x max(0.08333 x 0.05, 0.05 x 0.9) = 0.5 x 0.045 = 0.0225.

---

## 5. Check by brute force

```text
Topic: Rolls 3166626: all 128 paths enumerated

  best path LLLLLLL, P = 1.6608e-05 (same as Viterbi)
```

- Always test a DP against enumeration on tiny inputs.

---

## 6. 300 simulated rolls

```text
Topic: seed 2026; 99 rolls truly loaded

  Viterbi agrees with the true die at 245 of 300 rolls (81.7 %)
```

- Short loaded runs are missed: switching costs make Viterbi conservative.

---

## 7. Summary

- HMM: hidden chain + emissions. Viterbi: most probable path, O(nK^2), in logs.
- Next: summing over paths (forward), posteriors, training.

