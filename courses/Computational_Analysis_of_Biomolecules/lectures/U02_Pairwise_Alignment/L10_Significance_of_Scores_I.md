# Lecture 10 — Significance of Scores I: Karlin–Altschul Statistics

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Significance of scores
**Primary Learning Outcome:** LO3 — Judge the significance of an alignment score with λ, K, bit scores and E-values.
**Textbook:** Durbin et al. (1998) §2.7
**Notebook / Practical:** U02_C5_Significance_of_Scores · S06 BLASTp

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: How high is high?
================================================================================
Topic: The best local score of two random sequences is not zero

Speaker Bullets:
* Smith-Waterman returns a maximum over ~mn starting points.
* Maxima of many random variables follow an extreme-value distribution,
  not a normal distribution.
```

```
================================================================================
SLIDE 2: The Karlin-Altschul result (ungapped)
================================================================================
Topic: Expected number of HSPs with score >= S

  E = K m n e^(-lambda S)
  P(at least one) = 1 - e^(-E)

Speaker Bullets:
* m, n: sequence (or query and database) lengths.
* lambda: scale of the scoring system; K: a correction for correlated starts.
* Proven for ungapped alignment (Karlin & Altschul 1990).
```

```
================================================================================
SLIDE 3: Finding lambda
================================================================================
Topic: The unique positive root of

  sum_ab q_a q_b e^(lambda s_ab) = 1

  BLOSUM62, course background: lambda = 0.3102 nats (0.448 bits) per score unit
  toy DNA, +1/-1, uniform q:   lambda = ln 3 = 1.0986

Speaker Bullets:
* Needs a negative expected score and at least one positive score.
* Then q_a q_b e^(lambda s_ab) are the target frequencies the matrix is tuned for.
```

```
================================================================================
SLIDE 4: Bit scores
================================================================================
Topic: Normalise away lambda and K

  S' = (lambda S - ln K) / ln 2          E = m n 2^(-S')

  BLAST HBA self-hit: S = 733, lambda 0.267, K 0.041 -> S' = 287.0 bits

Speaker Bullets:
* Bit scores are comparable across scoring systems; raw scores are not.
* Each extra bit halves E.
```

```
================================================================================
SLIDE 5: Relative entropy
================================================================================
Topic: Information per aligned pair

  H = sum_ab p_ab lambda s_ab   (bits)

  BLOSUM62 (course background): 0.547 bits per pair
  DNA +1/-1: 0.79 bits;  DNA +1/-3: 1.89 bits

Speaker Bullets:
* Minimum length of a detectable alignment ~ (log2 mn) / H.
* High-H matrices suit close relatives; low-H matrices (BLOSUM45) distant ones.
```

```
================================================================================
SLIDE 6: Gapped alignments
================================================================================
Topic: No closed-form theory

Speaker Bullets:
* lambda and K are estimated by simulation for each matrix + gap pair.
* BLAST tabulates them (BLOSUM62 with 11/1: lambda 0.267, K 0.041).
* Edge effects: effective lengths m' and n' replace m and n.
```

```
================================================================================
SLIDE 7: Reading a BLAST report
================================================================================
Topic: blastp HBA_HUMAN vs swissprot (BLASTP 2.18.0+, Dec 2026)

  P69905  S 733  287.0 bits  E 2e-100
  P01923  S 721  282.3 bits  E 1.1e-98

Speaker Bullets:
* Recompute bits from S with lambda and K: matches to one decimal.
* E also depends on database size: it grows as the database grows.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
Speaker Bullets:
* E = K m n e^(-lambda S); P = 1 - e^(-E).
* lambda from the scoring system; bit score S' = (lambda S - ln K)/ln 2.
* Next lecture: empirical significance by shuffling.
```

---

## Detailed Technical Notes

### 1. Extreme-value distribution
For two random sequences, the maximal ungapped local score S_max has, asymptotically,

$$P(S_{max} \ge x) \approx 1 - \exp(-K m n e^{-\lambda x}),$$

a Gumbel (type I extreme value) distribution with location ln(Kmn)/λ and scale 1/λ. Its right tail decays like e^{–λx}, much more slowly than a normal tail, which is why Z-scores over-state significance.

### 2. λ
λ is the unique positive solution of Σ q_a q_b e^{λ s_ab} = 1. The function on the left equals 1 at λ = 0, has negative slope there (the expected score is negative) and grows to infinity (some score is positive), so exactly one positive root exists. The course code finds it by bisection: 0.3102 nats per BLOSUM62 unit on the course-library background. Half-bit scaling would give ln 2/2 = 0.347; the difference reflects the different background and integer rounding.

For DNA with match +1, mismatch –1 and uniform bases: ¼e^λ + ¾e^{–λ} = 1. Put u = e^λ: u² – 4u + 3 = 0, so u = 3, **λ = ln 3**.

### 3. Bit scores and E-values
The bit score S' = (λS – ln K)/ln 2 gives E = mn·2^{–S'}. For the BLAST HBA self-hit (raw 733, λ = 0.267, K = 0.041): S' = (195.71 + 3.194)/0.6931 = 287.0, as reported. The E-values printed by blastp, however, cannot be recovered from the bit scores with mn·2^{–S'} for this report: they are smaller by about 20 orders of magnitude. For weak hits the formula does work: in the LGB2 report (bit scores 30–37) mn·2^{–S'} is within a factor of 3–10 of the printed E, the gap being BLAST's shorter effective lengths. NCBI's blastp uses effective lengths and, by default, composition-based statistics that rescale the scoring system for each database sequence; treat the textbook formula as the model and the printed E-value as the program's own estimate.

### 4. Relative entropy
H = Σ p_ab λ s_ab (with p_ab the target frequencies) measures the average information per aligned position. An alignment must be about log₂(mn)/H positions long before its score rises above the noise. For a 150-residue query against 1.9 × 10⁸ residues, log₂(mn) ≈ 34.7 bits; at H = 0.55 bits this is about 63 aligned positions.

### 5. Gapped alignments
With gaps no exact theory exists, but simulations show scores still follow a Gumbel distribution. BLAST and SSEARCH use λ and K fitted for each matrix and gap combination; FASTA estimates them from the search itself.

---

## Worked Example: E-value by hand
A 142-residue query, database 1.86 × 10⁸ residues, hit with 40 bits:
E = 142 × 1.86 × 10⁸ × 2⁻⁴⁰ = 2.64 × 10¹⁰ / 1.10 × 10¹² = **0.024**. P = 1 – e^{–0.024} = 0.024. Doubling the database doubles E to 0.048.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Show that λ = ln 3 solves the equation for the +1/–1 DNA scoring system.
**Model Answer:** ¼·3 + ¾·⅓ = 0.75 + 0.25 = 1. ✔

### Question 2
**Prompt:** BLAST reports raw score 100 with λ = 0.267, K = 0.041. Compute the bit score.
**Model Answer:** (26.7 + 3.194)/0.6931 = **43.1 bits**.

### Question 3
**Prompt:** Why can raw scores from BLOSUM62 and BLOSUM50 searches not be compared directly, while bit scores can?
**Model Answer:** The matrices use different units (half-bits vs third-bits) and have different λ and K. Bit scores rescale by λ and K, so equal bit scores mean equal E-values for the same search space.

---

## Further Reading
- Durbin et al. (1998) §2.7.
- Karlin S., Altschul S.F. (1990) *PNAS* 87:2264–2268.
- NCBI: "The Statistics of Sequence Similarity Scores" (BLAST tutorial).
