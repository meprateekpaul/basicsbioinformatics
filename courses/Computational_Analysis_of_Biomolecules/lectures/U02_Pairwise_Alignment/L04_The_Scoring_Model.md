# Lecture 4 — The Scoring Model

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Introduction: the scoring model
**Primary Learning Outcome:** LO3 — Explain substitution scores as log-odds ratios.
**Textbook:** Durbin et al. (1998) §2.1–2.2
**Notebook / Practical:** U02_C1_Scoring_Model_and_Log_Odds · S04 UniProtKB formats

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Two hypotheses about an aligned pair
================================================================================
Topic: Match model M vs random model R (ungapped)

  M:  pairs (a, b) drawn together with probability p_ab
  R:  a and b drawn independently with probabilities q_a, q_b

  P(x, y | M) = prod_i p_{xi yi}        P(x, y | R) = prod_i q_xi q_yi

Speaker Bullets:
* An alignment score should say how much better M explains the pair than R.
* This is the same log-odds idea as the CpG chains of Lecture 3.
```

```
================================================================================
SLIDE 2: The log-odds score
================================================================================
Topic: Sum of per-column scores

  S = sum_i s(xi, yi),     s(a, b) = (1/lambda) log [ p_ab / (q_a q_b) ]

Speaker Bullets:
* A product of ratios becomes a sum of logs: additive scores make DP possible.
* lambda only sets the units (bits, half-bits, nats); it does not change which
  alignment is best.
```

```
================================================================================
SLIDE 3: Reading BLOSUM62
================================================================================
Topic: Half-bit units: s = 2 log2 ratio, rounded

  s(W,W) = +11  -> 2^5.5  = 45 times more frequent than by chance
  s(L,L) = +4   -> 2^2    = 4 times
  s(I,L) = +2   -> 2 times
  s(E,V) = -2   -> half as frequent

Speaker Bullets:
* Rare residues (W, C) get large identity scores: matching them is surprising.
* Similar residues (I/L/V, D/E, K/R, F/Y) get positive off-diagonal scores.
```

```
================================================================================
SLIDE 4: Target frequencies implied by a matrix
================================================================================
Topic: Inverting the log-odds

  p_ab = q_a q_b 2^(s_ab / 2)       (half-bit matrix)

  course background, BLOSUM62: sum p_ab = 1.052, expected identity 0.351

Speaker Bullets:
* Every matrix implies the alignments it is tuned for.
* The sum is not exactly 1 because BLOSUM62 was built with other
  background frequencies and rounded to integers.
```

```
================================================================================
SLIDE 5: The expected score must be negative
================================================================================
Topic: Sum_ab q_a q_b s(a,b) < 0

  BLOSUM62 on the course background: -0.93 per pair

Speaker Bullets:
* If random pairs scored positive on average, local alignments of random
  sequences would grow with length and look like global alignments.
* All log-odds matrices satisfy this automatically (it is minus a relative entropy).
```

```
================================================================================
SLIDE 6: Gap penalties
================================================================================
Topic: Scoring insertions and deletions

  linear   gamma(g) = -g d
  affine   gamma(g) = -d - (g - 1) e,     e < d

Speaker Bullets:
* One indel event of several residues is more likely than several events.
* Affine gaps (Lecture 6) need a three-state DP; linear gaps need one.
* Gap scores are log-probabilities too: the pair HMM (Lecture 7) shows how.
```

```
================================================================================
SLIDE 7: Scoring a given alignment
================================================================================
Topic: EMBOSS Needle, HBA vs HBB, EBLOSUM62, open 10, extend 0.5, free end gaps

  sum of substitution scores + gap costs = 292.5   (recomputed in U02_C1)

Speaker Bullets:
* Charge the gap opening once per gap, the extension for each further residue.
* EMBOSS does not charge end gaps by default; Biopython does unless told.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* Substitution score = scaled log of observed / expected pair frequency.
* BLOSUM62 is in half-bits; target frequencies can be recovered.
* Expected score negative; gaps linear or affine.
* Next: algorithms that find the best-scoring alignment.
```

---

## Detailed Technical Notes

### 1. Derivation (Durbin §2.2)

For two aligned sequences x and y of length n without gaps, the match model M generates aligned pairs with probability p_ab; the random model R generates x and y independently. The odds ratio is

$$\frac{P(x,y \mid M)}{P(x,y \mid R)} = \prod_i \frac{p_{x_i y_i}}{q_{x_i} q_{y_i}},$$

and its logarithm is a sum of per-column scores s(a, b) = log(p_ab / q_a q_b). Multiplying by a constant 1/λ changes units: BLOSUM62 uses s = 2 log₂(·), "half-bits", rounded to integers; BLOSUM50 and PAM250 use third-bits.

### 2. Target frequencies

Given a matrix and background q, the implied target frequencies are p_ab = q_a q_b e^{λ s_ab}. For the right λ these sum to 1 (this is how λ is defined in Lecture 10). With λ = ln 2/2 (half-bits) and the residue frequencies of the 90-sequence course library, BLOSUM62's implied frequencies sum to 1.052 and the expected identity under the match model is 0.351 (U02_C1).

### 3. Expected score

$$E[s] = \sum_{a,b} q_a q_b\, s(a,b) = -\frac{1}{\lambda}\,D(q\otimes q \,\|\, p) \le 0.$$

The expected score is minus a relative entropy, so it is negative for any proper log-odds matrix. For BLOSUM62 on the course background it is –0.932. Local alignment (Smith–Waterman) relies on this: random sequences produce short local alignments whose score grows only like log(mn), not like the length.

### 4. Gaps

A gap of length g scores γ(g). Two common forms:
- **Linear:** γ(g) = –gd. Simple; every residue of a gap is an independent event.
- **Affine:** γ(g) = –d – (g–1)e with e < d. One opening and cheaper extensions; matches the observation that indels of several residues usually arise in one event.

Tools state affine penalties in two conventions:
- **"Open includes the first residue"** (EMBOSS, Biopython, this course): a gap of length g costs d + (g–1)e. Biopython `open_gap_score = -11, extend_gap_score = -1` scores a gap of length g as –11 – (g–1).
- **"Existence plus extension per residue"** (NCBI BLAST): cost = a + b·g. BLAST's BLOSUM62 default "existence 11, extension 1" charges 12 for a 1-residue gap; in Biopython terms that is open –12, extend –1.

Be explicit about the convention when comparing tools. EMBOSS uses positive penalties (10, 0.5) and the "open charges the first residue" convention, which equals Biopython's open –10, extend –0.5.

### 5. Recomputing EMBOSS Needle's score

U02_C1 reads the Needle alignment of HBA and HBB and sums BLOSUM62 scores plus –(10 + 0.5(g–1)) for each internal gap; end gaps are free. The total is 292.5, exactly the score Needle printed, and Biopython's `PairwiseAligner` with `end_gap_score = 0` finds the same optimum.

---

## Worked Example: an ungapped stretch and a point mutation

HBA residues 2–11 placed opposite HBB residues 3–12 (no gaps), BLOSUM62:

| HBA | V | L | S | P | A | D | K | T | N | V |
|---|---|---|---|---|---|---|---|---|---|---|
| HBB | H | L | T | P | E | E | K | S | A | V |
| s | –3 | 4 | 1 | 7 | –1 | 2 | 5 | 1 | –2 | 4 |

Sum = **18** (half-bits), i.e. the pair is 2⁹ = 512 times more likely under the match model than under the random model for this stretch.

**Sickle-cell mutation.** In the Needle alignment, HBB Glu6 (E7 counting the initiator Met) sits opposite HBA Ala. s(A,E) = –1, s(A,V) = 0, so the E6V mutation changes the HBA–HBB score by **+1**. A disease mutation can raise a similarity score: scores measure evolutionary plausibility, not function.

---

## Formative In-Class Checks

### Question 1
**Prompt:** BLOSUM62 gives s(C,C) = 9 and s(S,S) = 4. Explain the difference.

**Model Answer:** s(a,a) = 2 log₂(p_aa/q_a²). Cys is rare (small q_C), and conserved in alignments (disulphides, metal sites), so p_CC/q_C² is large: 2^{4.5} ≈ 23. Ser is common and often substituted, so the ratio is only 2² = 4.

### Question 2
**Prompt:** Convert BLOSUM62 s(F,Y) = 3 into the ratio p_FY/(q_F q_Y).

**Model Answer:** Half-bits: ratio = 2^{3/2} = 2.83. F–Y pairs are about 2.8 times more frequent in BLOSUM's alignments than expected by chance.

### Question 3
**Prompt:** Under affine gaps with Biopython open –11, extend –1, what is the score of one gap of 5 residues, and of five separate 1-residue gaps?

**Model Answer:** One gap: –11 – 4 × 1 = **–15**. Five gaps: 5 × (–11) = **–55**. Affine scoring strongly prefers one long gap to many short ones.

---

## Further Reading
- Durbin et al. (1998) §2.2.
- Altschul S.F. (1991) Amino acid substitution matrices from an information theoretic perspective. *J. Mol. Biol.* 219:555–565.
- Eddy S.R. (2004) Where did the BLOSUM62 alignment score matrix come from? *Nat. Biotechnol.* 22:1035–1036.
