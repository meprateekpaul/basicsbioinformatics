# Lecture 19 — Multiple Alignment by Profile HMM Training

**Course:** CBBI-507: Computational Analysis of Biomolecules
**Programme:** B.Tech. Bioinformatics, Semester IV
**Unit 3:** Multiple Sequence Alignment Methods
**Syllabus Topic:** Multiple alignment by profile HMM training
**Primary Learning Outcome:** LO4 — Build a profile HMM from an MSA and train one from unaligned sequences.
**Textbook:** Durbin et al. (1998) §5.5–5.7, §6.5
**Notebook / Practical:** U03_C4_Profile_HMMs · S10 HMMER

---

## Slide Deck Outline (6 Slides)

```
================================================================================
SLIDE 1: Model from an alignment
================================================================================
Topic: a toy alignment (7 sequences x 10 columns)

  columns with < 50 % gaps -> match states: columns 0 1 2 5 6 7 8 9 (8 states)
  columns 3, 4 -> insert state

Speaker Bullets:
* Count emissions in match columns, transitions between states, add pseudocounts.
* Optimal (MAP) match assignment by DP is possible (Durbin 5.7).
```

```
================================================================================
SLIDE 2: Model from unaligned sequences
================================================================================
Topic: Baum-Welch on a profile HMM

  1. choose length L (e.g. average sequence length)
  2. initialise emissions/transitions (from a guess or a small MSA)
  3. EM: forward-backward expected counts -> re-estimate
  4. align all sequences to the model (Viterbi) -> MSA

Speaker Bullets:
* Local optima are a serious problem: noise injection, simulated annealing.
```

```
================================================================================
SLIDE 3: Model surgery
================================================================================
Speaker Bullets:
* If a match state is mostly skipped (D used), delete it.
* If an insert state is used by many sequences, add match states there.
* Re-train after surgery.
```

```
================================================================================
SLIDE 4: Aligning to the model gives an MSA
================================================================================
Topic: hmmalign

Speaker Bullets:
* Each sequence's Viterbi path assigns residues to match columns.
* Insert residues are left unaligned (lower case, '.' in Stockholm format).
* Pfam full alignments are made this way from seed models.
```

```
================================================================================
SLIDE 5: The S10 result
================================================================================
Topic: hmmbuild on PF00042 seed -> hmmsearch on the 90-sequence course library

  82 hits = the 73 seed globins + 9 human globins; 0 of 8 control proteins

Speaker Bullets:
* Building from a curated seed is the usual route; training from scratch is the
  textbook route and is rarely needed now.
```

```
================================================================================
SLIDE 6: Summary
================================================================================
Speaker Bullets:
* MSA -> model by counting; sequences -> model by Baum-Welch + surgery.
* Model -> MSA by aligning every sequence (hmmalign).
```

---

## Detailed Technical Notes

### 1. Building from an MSA
The heuristic rule assigns a column to a match state if fewer than half its entries are gaps (`match_columns` in algos.py). For each sequence, walking through the columns gives its state path, so transitions and emissions can be counted. Pseudocounts (Laplace or Dirichlet) handle unseen events. HMMER additionally applies relative sequence weights and an "effective sequence number" so that the model's information content matches a target.

### 2. Training from unaligned sequences
Baum–Welch for profile HMMs uses the forward and backward algorithms over the model's states. Practical difficulties: many local optima; the model length must be chosen; transitions into delete states can become dominant. Remedies in Durbin §6.5: initialise from a rough MSA, add noise and anneal, perform model surgery.

### 3. From model to alignment
Aligning each sequence to the model by Viterbi defines an MSA: residues emitted by M_k fall in column k. Residues emitted by insert states are not aligned to each other.

---

## Worked Example: transitions out of one match state
Toy alignment (the one in U03_P Ex 3.7, in the style of Durbin Fig. 5.3): VGA--HAGEY, V----NVDEV, VEA--DVAGH, VKG------D, VYS--TYETS, FNA--NIPKH, IAGADNGAGV. Columns 3–4 are insert columns; column 2 is match state M₃ (counting columns 0, 1, 2 as M₁, M₂, M₃) and column 5 is M₄.

Rows with a residue in column 2 (six rows) leave M₃ as follows:
- VGA--H, VEA--D, VYS--T, FNA--N: M₃ → M₄ (4 rows);
- VKG------D: column 5 is a gap, so M₃ → D₄ (1 row);
- IAGADN: residues A, D in the insert columns, so M₃ → I₃ (1 row), then I₃ → I₃ and I₃ → M₄.

Maximum likelihood: a(M₃→M₄) = 4/6 = 0.667, a(M₃→D₄) = 1/6, a(M₃→I₃) = 1/6. With one pseudocount per transition: 5/9 = 0.556, 2/9, 2/9.

## Formative In-Class Checks

### Question 1
**Prompt:** Why does a column with 6 of 7 gaps become an insert column rather than a match state?
**Model Answer:** Most sequences have no residue there; making it a match state would force most sequences through a delete state, which is penalised. Treating it as an insertion in one sequence is the better model.

### Question 2
**Prompt:** Name two problems with training a profile HMM from unaligned sequences by Baum–Welch.
**Model Answer:** Local optima and the need to choose model length (solved partly by model surgery); also slow convergence.

### Question 3
**Prompt:** How does hmmalign turn a profile HMM into an MSA?
**Model Answer:** It finds the Viterbi path of each sequence through the model and places residues emitted by match state k in column k; insert residues are left unaligned.

---

## Further Reading
- Durbin et al. (1998) §5.5–5.7, §6.5.
- HMMER User's Guide (hmmbuild, hmmalign).
