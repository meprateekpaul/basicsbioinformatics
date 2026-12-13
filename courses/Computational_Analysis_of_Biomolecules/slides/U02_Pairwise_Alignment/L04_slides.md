---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 4: The Scoring Model"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 4 — The Scoring Model
**Unit 2: Pairwise Alignment**
Syllabus topic: Introduction: the scoring model
Learning outcome: LO3 — Explain substitution scores as log-odds ratios.
Notes: `lectures/U02_Pairwise_Alignment/L04_The_Scoring_Model.md`

---

## 1. Two hypotheses about an aligned pair

```text
Topic: Match model M vs random model R (ungapped)

  M:  pairs (a, b) drawn together with probability p_ab
  R:  a and b drawn independently with probabilities q_a, q_b

  P(x, y | M) = prod_i p_{xi yi}        P(x, y | R) = prod_i q_xi q_yi
```

- An alignment score should say how much better M explains the pair than R.
- This is the same log-odds idea as the CpG chains of Lecture 3.

---

## 2. The log-odds score

```text
Topic: Sum of per-column scores

  S = sum_i s(xi, yi),     s(a, b) = (1/lambda) log [ p_ab / (q_a q_b) ]
```

- A product of ratios becomes a sum of logs: additive scores make DP possible.
- lambda only sets the units (bits, half-bits, nats); it does not change which alignment is best.

---

## 3. Reading BLOSUM62

```text
Topic: Half-bit units: s = 2 log2 ratio, rounded

  s(W,W) = +11  -> 2^5.5  = 45 times more frequent than by chance
  s(L,L) = +4   -> 2^2    = 4 times
  s(I,L) = +2   -> 2 times
  s(E,V) = -2   -> half as frequent
```

- Rare residues (W, C) get large identity scores: matching them is surprising.
- Similar residues (I/L/V, D/E, K/R, F/Y) get positive off-diagonal scores.

---

## 4. Target frequencies implied by a matrix

```text
Topic: Inverting the log-odds

  p_ab = q_a q_b 2^(s_ab / 2)       (half-bit matrix)

  course background, BLOSUM62: sum p_ab = 1.052, expected identity 0.351
```

- Every matrix implies the alignments it is tuned for.
- The sum is not exactly 1 because BLOSUM62 was built with other background frequencies and rounded to integers.

---

## 5. The expected score must be negative

```text
Topic: Sum_ab q_a q_b s(a,b) < 0

  BLOSUM62 on the course background: -0.93 per pair
```

- If random pairs scored positive on average, local alignments of random sequences would grow with length and look like global alignments.
- All log-odds matrices satisfy this automatically (it is minus a relative entropy).

---

## 6. Gap penalties

```text
Topic: Scoring insertions and deletions

  linear   gamma(g) = -g d
  affine   gamma(g) = -d - (g - 1) e,     e < d
```

- One indel event of several residues is more likely than several events.
- Affine gaps (Lecture 6) need a three-state DP; linear gaps need one.
- Gap scores are log-probabilities too: the pair HMM (Lecture 7) shows how.

---

## 7. Scoring a given alignment

```text
Topic: EMBOSS Needle, HBA vs HBB, EBLOSUM62, open 10, extend 0.5, free end gaps

  sum of substitution scores + gap costs = 292.5   (recomputed in U02_C1)
```

- Charge the gap opening once per gap, the extension for each further residue.
- EMBOSS does not charge end gaps by default; Biopython does unless told.

---

## 8. Summary

- Substitution score = scaled log of observed / expected pair frequency.
- BLOSUM62 is in half-bits; target frequencies can be recovered.
- Expected score negative; gaps linear or affine.
- Next: algorithms that find the best-scoring alignment.

