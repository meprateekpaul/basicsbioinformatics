# Lecture 18 — Profile HMMs

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods
**Syllabus Topic:** Multiple alignment by profile HMM training
**Primary Learning Outcome:** LO4 — Use profile HMMs to align and search sequences.
**Textbook:** Durbin et al. (1998) §5.1–5.4
**Notebook / Practical:** U03_C4_Profile_HMMs · S10 Profile HMMs with HMMER

---

## Slide Deck Outline (7 Slides)

```
================================================================================
SLIDE 1: From PSSM to profile HMM
================================================================================
Topic: Position-specific scores

  ungapped PSSM: score(x) = sum_i log ( e_i(x_i) / q_x_i )

Speaker Bullets:
* A family has conserved and variable positions; one substitution matrix
  treats all positions alike.
* Add insert and delete states to allow gaps at specific positions.
```

```
================================================================================
SLIDE 2: The architecture
================================================================================
Topic: Begin -> (M_k, I_k, D_k) for k = 1..L -> End

   D1 -> D2 -> D3
   |  \  |  \  |
   M1 -> M2 -> M3
   I0   I1   I2   I3   (self-loops)

Speaker Bullets:
* M_k emits with column-specific e_Mk(a); I_k emits at background; D_k is silent.
* Transitions are position-specific: gaps are cheap where the family has gaps.
```

```
================================================================================
SLIDE 3: Scoring a sequence
================================================================================
Topic: Viterbi or forward against the model, log-odds vs background

Speaker Bullets:
* Viterbi: best alignment of the sequence to the model (eq. 5.8, three DP matrices).
* Forward: sum over all alignments; HMMER3 reports forward scores in bits.
```

```
================================================================================
SLIDE 4: Globin model from the Pfam seed (U03_C4)
================================================================================
Topic: 73 sequences x 141 columns -> 118 match states (< 50 % gaps), Laplace pseudocounts

  Viterbi bits: HBA 95.8  HBB 99.2  LGB2 30.6  GLB1 23.7  MYG 20.4  GLB5 4.8
  controls (8 non-globins): -49.9 to -127.2

Speaker Bullets:
* Every globin above 0, every control below.
```

```
================================================================================
SLIDE 5: HMMER 3.4 on the same seed
================================================================================
Topic: hmmbuild (117 match states) + hmmsearch

  HBA 115.6 bits E 5.7e-37 | HBB 115.3 | LGB2 87.3 E 3.4e-28
  MYG 80.5 | GLB1 78.5 | GLB5 77.6 E 3.3e-25
  course library (90 seqs): 82 hits = all 82 globins, 0 controls

Speaker Bullets:
* Weighting, Dirichlet-mixture priors and local alignment make HMMER far
  more sensitive for distant globins than our simple model.
* LGB2: pairwise E(1) 0.032 -> profile E 3e-28.
```

```
================================================================================
SLIDE 6: Pseudocounts and priors
================================================================================
Speaker Bullets:
* Laplace (+1) is simple but crude; Dirichlet mixtures encode residue classes
  (hydrophobic, small, charged) learned from many alignments.
* Sequence weights stop large subfamilies dominating the counts.
```

```
================================================================================
SLIDE 7: Summary
================================================================================
Speaker Bullets:
* Profile HMM = position-specific scores + position-specific gaps.
* Build by counting; score by Viterbi/forward; E-values from fitted distributions.
* Pfam = a library of profile HMMs; HMMER = the search engine.
```

---

## Detailed Technical Notes

### 1. Architecture
For a model of length L there are match states M₁…M_L, insert states I₀…I_L and delete states D₁…D_L, plus Begin and End. Allowed transitions: M_k → M_{k+1}, I_k, D_{k+1}; I_k → I_k, M_{k+1}, D_{k+1}; D_k → D_{k+1}, M_{k+1}, I_k. The model is a left-to-right HMM; aligning a sequence to it is a DP over (state index, sequence position).

### 2. Viterbi equations (log-odds)
$$V^M_j(i) = \log\frac{e_{M_j}(x_i)}{q_{x_i}} + \max\{V^M_{j-1}(i-1) + \log a_{M_{j-1}M_j},\ V^I_{j-1}(i-1) + \log a_{I_{j-1}M_j},\ V^D_{j-1}(i-1) + \log a_{D_{j-1}M_j}\}$$
and analogous equations for I (emission score 0 when insert emissions equal background) and D (no emission, same i). This is Gotoh's algorithm with position-specific scores.

### 3. HMMER and Pfam
HMMER3 uses a local "Plan7" architecture, an entropy-weighted model construction, Dirichlet-mixture priors, the forward algorithm with accelerated filters (MSV, Viterbi), and E-values from fitted Gumbel/exponential tails. `hmmbuild` on the Pfam PF00042 seed gave a model of 117 match states (`LENG 117`); ours has 118 because we use a plain 50 % gap rule.

### 4. Why profiles beat pairwise search
A profile weights each position by its conservation in many sequences. Variable positions contribute little noise; conserved positions contribute large scores; gaps are cheap where the family already has indels. That is how leghaemoglobin goes from a borderline pairwise hit to E ≈ 3 × 10⁻²⁸.

---

## Worked Example: one match-state emission score
A seed column contains V five times, F once, I once (7 sequences). With Laplace pseudocounts: e(V) = (5 + 1)/(7 + 20) = 0.222. If the background q_V = 0.07, the match score is log₂(0.222/0.07) = **1.67 bits**; for an unseen residue such as W (q_W ≈ 0.013): e(W) = 1/27 = 0.037, score log₂(0.037/0.013) = 1.51 bits — a reminder that Laplace pseudocounts are too generous to rare residues in small alignments.

---

## Formative In-Class Checks

### Question 1
**Prompt:** Which states of a profile HMM emit residues, and which do not?
**Model Answer:** Match and insert states emit; delete states (and Begin/End) are silent.

### Question 2
**Prompt:** Why can a profile HMM charge different gap penalties at different positions?
**Model Answer:** Each position has its own transition probabilities (M→D, M→I, I→I…) estimated from where gaps occur in the training alignment.

### Question 3
**Prompt:** Our model scores GLB5 at 4.8 bits, HMMER at 77.6 bits. Give two reasons.
**Model Answer:** HMMER weights sequences and uses Dirichlet-mixture priors (better emission estimates for divergent members), and it scores local alignments with the forward algorithm (summing over alignments) rather than one global Viterbi path; it also calibrates scores differently.

---

## Further Reading
- Durbin et al. (1998) chapter 5.
- Krogh A. et al. (1994) Hidden Markov models in computational biology. *J. Mol. Biol.* 235:1501–1531.
- Eddy S.R. (2011) Accelerated profile HMM searches. *PLoS Comput. Biol.* 7:e1002195.
