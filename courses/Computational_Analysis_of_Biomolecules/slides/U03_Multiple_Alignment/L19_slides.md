---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 19: Multiple Alignment by Profile HMM Training"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 19 — Multiple Alignment by Profile HMM Training
**Unit 3: Multiple Sequence Alignment Methods**
Syllabus topic: Multiple alignment by profile HMM training
Learning outcome: LO4 — Build a profile HMM from an MSA and train one from unaligned sequences.
Notes: `lectures/U03_Multiple_Alignment/L19_Multiple_Alignment_by_Profile_HMM_Training.md`

---

## 1. Model from an alignment

```text
Topic: a toy alignment (7 sequences x 10 columns)

  columns with < 50 % gaps -> match states: columns 0 1 2 5 6 7 8 9 (8 states)
  columns 3, 4 -> insert state
```

- Count emissions in match columns, transitions between states, add pseudocounts.
- Optimal (MAP) match assignment by DP is possible (Durbin 5.7).

---

## 2. Model from unaligned sequences

```text
Topic: Baum-Welch on a profile HMM

  1. choose length L (e.g. average sequence length)
  2. initialise emissions/transitions (from a guess or a small MSA)
  3. EM: forward-backward expected counts -> re-estimate
  4. align all sequences to the model (Viterbi) -> MSA
```

- Local optima are a serious problem: noise injection, simulated annealing.

---

## 3. Model surgery

- If a match state is mostly skipped (D used), delete it.
- If an insert state is used by many sequences, add match states there.
- Re-train after surgery.

---

## 4. Aligning to the model gives an MSA

```text
Topic: hmmalign
```

- Each sequence's Viterbi path assigns residues to match columns.
- Insert residues are left unaligned (lower case, '.' in Stockholm format).
- Pfam full alignments are made this way from seed models.

---

## 5. The S10 result

```text
Topic: hmmbuild on PF00042 seed -> hmmsearch on the 90-sequence course library

  82 hits = the 73 seed globins + 9 human globins; 0 of 8 control proteins
```

- Building from a curated seed is the usual route; training from scratch is the textbook route and is rarely needed now.

---

## 6. Summary

- MSA -> model by counting; sequences -> model by Baum-Welch + surgery.
- Model -> MSA by aligning every sequence (hmmalign).

