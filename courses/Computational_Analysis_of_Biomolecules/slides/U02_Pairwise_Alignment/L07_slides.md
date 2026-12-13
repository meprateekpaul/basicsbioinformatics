---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 7: Finite-State Machines and Pair HMMs"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 7 — Finite-State Machines and Pair HMMs
**Unit 2: Pairwise Alignment**
Syllabus topic: Dynamic programming with more complex models
Learning outcome: LO2 — Explain affine-gap DP as a finite-state machine and relate its scores to a probabilistic pair HMM.
Notes: `lectures/U02_Pairwise_Alignment/L07_Finite_State_Machines_and_Pair_HMMs.md`

---

## 1. Gotoh as a machine with three states

```text
Topic: States M, X, Y; each transition has a score

        +--- s(xi,yj) ---+
        v                |
   ---> M <---------------+
        |  \ o        o /  ^
        |   v          v   |
        |   X  (e)    Y (e)|
        +-------------------+
```

- A path through the machine that consumes x and y is an alignment.
- The DP finds the highest-scoring path: that is all Gotoh does.

---

## 2. From scores to probabilities

```text
Topic: The pair HMM (Durbin 4.1)

  M emits a pair (a,b) with p_ab
  X emits a from x with q_a; Y emits b from y with q_b
  transitions: M->X, M->Y: delta;  X->X, Y->Y: epsilon;  M->M: 1-2 delta
  (plus a small end probability tau)
```

- The machine now generates aligned pairs of sequences with probabilities.
- An alignment is a hidden state path; the sequences are observed.

---

## 3. Viterbi in the pair HMM is Gotoh

```text
Topic: Log-odds against the random model gives the familiar scores

  s(a,b) = log [ p_ab / (q_a q_b) ] + log [ (1 - 2 delta - tau) / (1 - eta)^2 ]
  d      = - log [ delta (1 - epsilon - tau) / ((1 - eta)(1 - 2 delta - tau)) ]
  e      = - log [ epsilon / (1 - eta) ]
```

- Gap-open and gap-extend penalties are log probabilities of entering and staying in a gap state.
- So choosing gap penalties = choosing how often indels happen and how long they are.

---

## 4. What the numbers mean

```text
Topic: tau = eta = 0 for simplicity

  delta = 0.05, epsilon = 0.4  ->  d = 4.91 bits, e = 1.32 bits
  delta = 0.02, epsilon = 0.5  ->  d = 6.58 bits, e = 1.00 bit
```

- Mean gap length = 1 / (1 - epsilon): 1.7 and 2 residues here.
- Rarer gaps (smaller delta) -> larger opening penalty.

---

## 5. Summing over alignments

```text
Topic: The forward algorithm for pair HMMs

  P(x, y) = sum over all alignments pi of P(x, y, pi)
```

- Replace max by sum in the Gotoh recurrences: O(nm) again.
- P(x, y | related) / P(x, y | random) does not depend on one alignment: a better test of relatedness when the best alignment is uncertain.

---

## 6. Posterior probability of a match

```text
Topic: P(xi aligned to yj | x, y)

  = f(i,j) b(i,j) / P(x, y)      (forward x backward)
```

- Tells you which columns of an alignment are reliable.
- Basis of probabilistic aligners such as ProbCons and of MSA reliability scores.

---

## 7. The Viterbi alignment can be improbable

```text
Topic: Durbin 4.3
```

- For distant sequences, the single best alignment may carry a small share of the total probability: many slightly different alignments are almost as good.
- Same lesson returns for HMMs (Lecture 17) and RNA (Lecture 28).

---

## 8. Summary

- Gotoh = highest-scoring path through a 3-state machine.
- Pair HMM gives the machine probabilities; scores are log-odds.
- Forward sums over alignments; posteriors rate individual columns.

