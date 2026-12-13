# Lecture 11 — Significance of Scores II: Shuffling and Empirical Statistics

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 2:** Pairwise Alignment
**Syllabus Topic:** Significance of scores
**Primary Learning Outcome:** LO3 — Judge significance with shuffled-sequence (empirical) distributions.
**Textbook:** Durbin et al. (1998) §2.7–2.8
**Notebook / Practical:** U02_C5_Significance_of_Scores · S07 FASTA and shuffles

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: An empirical null distribution
================================================================================
Topic: Shuffle, re-align, repeat

  observed: S(x, y)
  null:     S(x, shuffle(y)) for 200-1000 shuffles

Speaker Bullets:
* A shuffle keeps composition and length, destroys order (and homology).
* Works for any scoring scheme, gapped or not.
```

```
================================================================================
SLIDE 2: HBA vs LGB2, 200 shuffles
================================================================================
Topic: Gotoh local, BLOSUM62, open -11, extend -1 (U02_C5)

  observed 39;  shuffles: mean 29.5, SD 5.03
  Z = 1.88;  12 of 200 shuffles >= 39
  Gumbel fit (moments): lambda 0.255, mu 27.28 -> P(S >= 39) = 0.049

Speaker Bullets:
* About 1 in 20 unrelated sequences of this composition scores this high.
```

```
================================================================================
SLIDE 3: Why not a Z-score?
================================================================================
Topic: Maxima have a heavy right tail

Speaker Bullets:
* A normal distribution with the same mean and SD gives P(Z >= 1.88) = 0.030,
  smaller than the Gumbel 0.049: the normal tail is too thin.
* For large scores the gap between the two grows by orders of magnitude.
```

```
================================================================================
SLIDE 4: SSEARCH36 with 1000 shuffles
================================================================================
Topic: ssearch36 -k 1000 (FASTA 36.3.8i; BLOSUM50, gaps -10/-2)

  s-w opt 56   Z-score 72.3   bits 19.4   E(1) 0.032
  MLE: lambda 0.1799, K 0.03484
  17.4 % identity in 132 aa overlap

Speaker Bullets:
* Different matrix and gaps -> different raw score, similar verdict.
* E(1) is the E-value for one comparison.
```

```
================================================================================
SLIDE 5: Single comparison vs database search
================================================================================
Topic: Multiple testing

  P = 0.05 for one pair -> in a search of 488,000 sequences,
  about 24,000 unrelated sequences would score this high

Speaker Bullets:
* E-values already include the search size; P from one pair does not.
* Use E < 0.001 for database hits you will act on.
```

```
================================================================================
SLIDE 6: The Bayesian view
================================================================================
Topic: Durbin 2.7

  P(related | S) = sigma(S' + log prior odds)

Speaker Bullets:
* A score is evidence; the prior (how many homologues expected in the database)
  decides the posterior.
* Prior log-odds for one homologue among N sequences ~ -log N: the same
  correction as the E-value.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Shuffling gives an empirical null; fit a Gumbel, not a normal.
* HBA vs LGB2 is borderline (P ~ 0.05, E(1) ~ 0.03).
* Profile methods (Unit 3) resolve such cases.
```

---

## Detailed Technical Notes

### 1. Shuffling
Shuffling y (Fisher–Yates on its residues) preserves length and composition, so composition-driven similarity is kept in the null. Local shuffles (windows of 10–20 residues, as FASTA's `-k` option does by default for some programs) also preserve local composition. Re-aligning every shuffle with the same algorithm and parameters gives a sample of null scores.

### 2. Fitting a Gumbel
By moments: for a Gumbel with scale 1/λ and location μ, the mean is μ + γ/λ (γ = 0.5772) and the variance π²/(6λ²). So λ = π/(SD·√6) and μ = mean – γ/λ. For the 200 HBA/LGB2 shuffles: SD = 5.03 → λ = 0.255; μ = 29.54 – 2.26 = 27.28. P(S ≥ 39) = 1 – exp(–e^{–0.255 × 11.72}) = 0.049. SSEARCH fits λ and K by maximum likelihood instead (MLE line of its output).

### 3. Interpreting borderline scores
A single-pair P of 0.05 is weak evidence of homology. In a database search, the same score would be expected by chance thousands of times. For leghaemoglobin, homology to the human globins is established by structure and by profile HMMs (L18: E ≈ 3 × 10⁻²⁸).

### 4. Bayesian significance (Durbin §2.7)
P(M | x, y) = σ(S + log(P(M)/P(R))) where σ is the logistic function and S the log-odds score in nats. For a search of N sequences with one true homologue expected, the prior log-odds are about –ln N, which plays the same role as the mn factor in E-values.

---

## Worked Example: Z-score vs Gumbel
Observed 39, mean 29.54, SD 5.03: Z = 1.88; normal tail 0.030. Gumbel tail 0.049. Empirical: 12/200 = 0.060. The Gumbel estimate is close to the empirical count; the normal underestimates the tail.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Why shuffle one sequence and re-align rather than shuffle the columns of the existing alignment?
**Model Answer:** The null hypothesis is "unrelated sequences of this composition". The score of an unrelated pair is the score of its *best* alignment, so each shuffled sequence must be re-aligned; shuffling columns keeps the existing pairing and measures something else.

### Question 2
**Prompt:** SSEARCH gives E(1) = 0.032 for HBA vs LGB2. What E-value would the same score have against a 90-sequence library of similar sequences?
**Model Answer:** About 90 × 0.032 ≈ 2.9: not significant.

### Question 3
**Prompt:** Fit λ by moments for a shuffle SD of 6.0.
**Model Answer:** λ = π/(6.0 × √6) = 3.1416/14.70 = **0.214**.

---

## Further Reading
- Durbin et al. (1998) §2.7–2.8.
- Pearson W.R. (1998) Empirical statistical estimates for sequence similarity searches. *J. Mol. Biol.* 276:71–84.
