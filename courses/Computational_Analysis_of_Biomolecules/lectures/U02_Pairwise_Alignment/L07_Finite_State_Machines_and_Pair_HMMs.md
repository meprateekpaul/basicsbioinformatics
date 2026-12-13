# Lecture 7 — Finite-State Machines and Pair HMMs

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Dynamic programming with more complex models
**Primary Learning Outcome:** LO2 — Explain affine-gap DP as a finite-state machine and relate its scores to a probabilistic pair HMM.
**Textbook:** Durbin et al. (1998) §2.4, §4.1–4.4
**Notebook / Practical:** U02_C3_Affine_Gaps_Gotoh (§7) · S05 Pairwise DP and EMBOSS

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Gotoh as a machine with three states
================================================================================
Topic: States M, X, Y; each transition has a score

        +--- s(xi,yj) ---+
        v                |
   ---> M <---------------+
        |  \ o        o /  ^
        |   v          v   |
        |   X  (e)    Y (e)|
        +-------------------+

Speaker Bullets:
* A path through the machine that consumes x and y is an alignment.
* The DP finds the highest-scoring path: that is all Gotoh does.
```

```
================================================================================
SLIDE 2: From scores to probabilities
================================================================================
Topic: The pair HMM (Durbin 4.1)

  M emits a pair (a,b) with p_ab
  X emits a from x with q_a; Y emits b from y with q_b
  transitions: M->X, M->Y: delta;  X->X, Y->Y: epsilon;  M->M: 1-2 delta
  (plus a small end probability tau)

Speaker Bullets:
* The machine now generates aligned pairs of sequences with probabilities.
* An alignment is a hidden state path; the sequences are observed.
```

```
================================================================================
SLIDE 3: Viterbi in the pair HMM is Gotoh
================================================================================
Topic: Log-odds against the random model gives the familiar scores

  s(a,b) = log [ p_ab / (q_a q_b) ] + log [ (1 - 2 delta - tau) / (1 - eta)^2 ]
  d      = - log [ delta (1 - epsilon - tau) / ((1 - eta)(1 - 2 delta - tau)) ]
  e      = - log [ epsilon / (1 - eta) ]

Speaker Bullets:
* Gap-open and gap-extend penalties are log probabilities of entering and
  staying in a gap state.
* So choosing gap penalties = choosing how often indels happen and how long they are.
```

```
================================================================================
SLIDE 4: What the numbers mean
================================================================================
Topic: tau = eta = 0 for simplicity

  delta = 0.05, epsilon = 0.4  ->  d = 4.91 bits, e = 1.32 bits
  delta = 0.02, epsilon = 0.5  ->  d = 6.58 bits, e = 1.00 bit

Speaker Bullets:
* Mean gap length = 1 / (1 - epsilon): 1.7 and 2 residues here.
* Rarer gaps (smaller delta) -> larger opening penalty.
```

```
================================================================================
SLIDE 5: Summing over alignments
================================================================================
Topic: The forward algorithm for pair HMMs

  P(x, y) = sum over all alignments pi of P(x, y, pi)

Speaker Bullets:
* Replace max by sum in the Gotoh recurrences: O(nm) again.
* P(x, y | related) / P(x, y | random) does not depend on one alignment:
  a better test of relatedness when the best alignment is uncertain.
```

```
================================================================================
SLIDE 6: Posterior probability of a match
================================================================================
Topic: P(xi aligned to yj | x, y)

  = f(i,j) b(i,j) / P(x, y)      (forward x backward)

Speaker Bullets:
* Tells you which columns of an alignment are reliable.
* Basis of probabilistic aligners such as ProbCons and of MSA reliability scores.
```

```
================================================================================
SLIDE 7: The Viterbi alignment can be improbable
================================================================================
Topic: Durbin 4.3

Speaker Bullets:
* For distant sequences, the single best alignment may carry a small share of
  the total probability: many slightly different alignments are almost as good.
* Same lesson returns for HMMs (Lecture 17) and RNA (Lecture 28).
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Gotoh = highest-scoring path through a 3-state machine.
* Pair HMM gives the machine probabilities; scores are log-odds.
* Forward sums over alignments; posteriors rate individual columns.
```

---

## Detailed Technical Notes

### 1. Finite-state machines

Any DP alignment algorithm with a fixed number of "situations" (in a pair, in a gap in x, in a gap in y) can be drawn as a finite-state machine (FSM). Each state consumes symbols from x, y or both, each transition carries a score, and an alignment is a path from start to end that consumes both sequences. The DP table has one layer per state; the recurrence for a state takes the best predecessor over incoming transitions. Gotoh's algorithm is the FSM with states M, X, Y.

### 2. The pair HMM (Durbin §4.1)

Turn scores into probabilities:
- M emits an aligned pair (a, b) with probability p_ab;
- X emits a residue a of x (against a gap) with q_a; Y emits b of y with q_b;
- from M: to X or Y with δ each, to End with τ, otherwise stay in M (1 – 2δ – τ);
- from X: stay with ε, return to M with 1 – ε – τ (similarly Y).

The probability of sequences x, y with alignment π is the product of transition and emission probabilities along π. The most probable alignment (Viterbi path) maximises this product.

### 3. Equivalence with log-odds scores

Divide by the probability of the random model R (which emits x and y independently, each residue with q, with a geometric length distribution parameter η) and take logs. Durbin §4.2 shows the Viterbi recursion becomes exactly the Gotoh recursion with

$$s(a,b) = \log\frac{p_{ab}}{q_a q_b} + \log\frac{1-2\delta-\tau}{(1-\eta)^2},\quad d = -\log\frac{\delta(1-\varepsilon-\tau)}{(1-\eta)(1-2\delta-\tau)},\quad e = -\log\frac{\varepsilon}{1-\eta}.$$

So gap penalties are not arbitrary: they encode how often a gap opens (δ) and how long it lasts (expected length 1/(1–ε)).

### 4. Forward and posterior probabilities

Replacing max with sum gives the forward algorithm, which computes P(x, y) summed over all alignments. The ratio P(x, y | pair HMM)/P(x, y | R) measures relatedness without committing to one alignment. With a backward pass, the posterior P(x_i ◇ y_j | x, y) that x_i is aligned to y_j can be computed for every cell. Durbin shows for a distant globin pair that the probability of the single best alignment is tiny, while posterior probabilities of individual columns can still be high in conserved regions.

### 5. Where this goes next

- Profile HMMs (Lecture 18) are FSMs with M, I, D states per alignment column.
- The forward/backward algorithms are developed in full for HMMs in Lecture 17.
- Probabilistic MSA programs (ProbCons, MAFFT's L-INS-i options, T-Coffee's consistency) use posterior match probabilities from pair HMMs.

---

## Worked Example: gap penalties from probabilities

Take τ = η = 0 and log base 2.
- δ = 0.05, ε = 0.4: d = –log₂(0.05 × 0.6 / 0.9) = –log₂(0.0333) = **4.91 bits**; e = –log₂ 0.4 = **1.32 bits**.
- δ = 0.02, ε = 0.5: d = –log₂(0.02 × 0.5 / 0.96) = **6.58 bits**; e = **1.00 bit**.

In half-bits (BLOSUM62 units) the second set is about 13 and 2 — the same order as BLAST's default gap costs for BLOSUM62.

---

## Formative In-Class Checks

### Question 1
**Prompt:** In the pair HMM, what is the expected length of a gap if ε = 0.75?

**Model Answer:** Gap length is geometric: P(length = g) = ε^{g–1}(1 – ε). Mean = 1/(1 – ε) = **4 residues**.

### Question 2
**Prompt:** What changes in the DP if you replace "max" by "sum" in the Gotoh recurrence (in probability space)?

**Model Answer:** The algorithm computes the total probability of the two sequences summed over all alignments (the forward algorithm), instead of the score of the single best alignment. Time and memory stay O(nm).

### Question 3
**Prompt:** Why might two proteins have a high P(x, y | related) yet an unreliable Viterbi alignment?

**Model Answer:** For distant sequences many alignments differ slightly (gaps shifted by a few residues) and have similar probabilities. Together they make the pair clearly related, but no single alignment dominates, so individual columns of the best alignment are uncertain.

---

## Further Reading
- Durbin et al. (1998) chapter 4.
- Do C.B. et al. (2005) ProbCons: probabilistic consistency-based multiple sequence alignment. *Genome Res.* 15:330–340.
