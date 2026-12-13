---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture 18: Profile HMMs"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section { font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }
  h1, h2 { color: #1d4ed8; }
  pre { font-size: 15px; }
  footer, header { font-size: 11px; color: #64748b; }
---

<!-- _class: lead -->
# Lecture 18 — Profile HMMs
**Unit 3: Multiple Sequence Alignment Methods**
Syllabus topic: Multiple alignment by profile HMM training
Learning outcome: LO4 — Use profile HMMs to align and search sequences.
Notes: `lectures/U03_Multiple_Alignment/L18_Profile_HMMs.md`

---

## 1. From PSSM to profile HMM

```text
Topic: Position-specific scores

  ungapped PSSM: score(x) = sum_i log ( e_i(x_i) / q_x_i )
```

- A family has conserved and variable positions; one substitution matrix treats all positions alike.
- Add insert and delete states to allow gaps at specific positions.

---

## 2. The architecture

```text
Topic: Begin -> (M_k, I_k, D_k) for k = 1..L -> End

   D1 -> D2 -> D3
   |  \  |  \  |
   M1 -> M2 -> M3
   I0   I1   I2   I3   (self-loops)
```

- M_k emits with column-specific e_Mk(a); I_k emits at background; D_k is silent.
- Transitions are position-specific: gaps are cheap where the family has gaps.

---

## 3. Scoring a sequence

```text
Topic: Viterbi or forward against the model, log-odds vs background
```

- Viterbi: best alignment of the sequence to the model (eq. 5.8, three DP matrices).
- Forward: sum over all alignments; HMMER3 reports forward scores in bits.

---

## 4. Globin model from the Pfam seed (U03_C4)

```text
Topic: 73 sequences x 141 columns -> 118 match states (< 50 % gaps), Laplace pseudocounts

  Viterbi bits: HBA 95.8  HBB 99.2  LGB2 30.6  GLB1 23.7  MYG 20.4  GLB5 4.8
  controls (8 non-globins): -49.9 to -127.2
```

- Every globin above 0, every control below.

---

## 5. HMMER 3.4 on the same seed

```text
Topic: hmmbuild (117 match states) + hmmsearch

  HBA 115.6 bits E 5.7e-37 | HBB 115.3 | LGB2 87.3 E 3.4e-28
  MYG 80.5 | GLB1 78.5 | GLB5 77.6 E 3.3e-25
  course library (90 seqs): 82 hits = all 82 globins, 0 controls
```

- Weighting, Dirichlet-mixture priors and local alignment make HMMER far more sensitive for distant globins than our simple model.
- LGB2: pairwise E(1) 0.032 -> profile E 3e-28.

---

## 6. Pseudocounts and priors

- Laplace (+1) is simple but crude; Dirichlet mixtures encode residue classes (hydrophobic, small, charged) learned from many alignments.
- Sequence weights stop large subfamilies dominating the counts.

---

## 7. Summary

- Profile HMM = position-specific scores + position-specific gaps.
- Build by counting; score by Viterbi/forward; E-values from fitted distributions.
- Pfam = a library of profile HMMs; HMMER = the search engine.

