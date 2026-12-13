# CBBI-507 — Four-Month Roadmap

A study guide for students: what to read, run and hand in each week. Fifteen teaching weeks, two lecture hours and one 4-hour practical block per week. Expected self-study: about 4 hours a week (reading, the practice notebook, the quiz notebook).

**Before week 1.** Install Python 3.11 with the packages in the repository's `requirements.txt` (or use Google Colab). Open `notebooks/U01_Introduction/U01_C1_Python_for_Sequence_Analysis.ipynb` and run the first three cells. If you have never written Python, read the first two sections before the first practical.

## Month 1 — Probabilistic models and pairwise alignment (weeks 1–4)

| Week | Lectures | Practical (Part A tool · Part B notebook) | Self-study | Due |
|---|---|---|---|---|
| 1 | L1 Similarity, homology, alignment · L2 Probabilities | S01 NCBI and Entrez literature · U01_C1 | Durbin ch. 1.1–1.3 | — |
| 2 | L3 Markov chains · L4 The scoring model | S02 GenBank formats · U01_C2 | Durbin 3.1, 2.1–2.2; U01_P | — |
| 3 | L5 Alignment algorithms · L6 Affine gaps | S03 ORF finder · U01_C3 | Durbin 2.3–2.4; U01_Q | — |
| 4 | L7 Pair HMMs · L8 BLAST and FASTA | S04 UniProtKB formats · U02_C1 | Durbin 2.5, 4.1–4.2 | Quiz 1 (L1–L5) |

**Checkpoint:** you can fill a Needleman–Wunsch matrix by hand, say why BLOSUM62 entries are log-odds, and compute a Bayes posterior for the casino.

## Month 2 — Statistics of scores and multiple alignment (weeks 5–8)

| Week | Lectures | Practical | Self-study | Due |
|---|---|---|---|---|
| 5 | L9 Linear space · L10 Significance I | S05 Pairwise DP and EMBOSS · U02_C2, U02_C3 | Durbin 2.6; U02_P1 | — |
| 6 | L11 Significance II · L12 Deriving scores | S06 BLASTp · U02_C4 | Durbin 2.7–2.8 | Assignment 1 issued |
| 7 | L13 What an MSA means · L14 Multidimensional DP | S07 FASTA and shuffles · U02_C5 | Durbin 6.1–6.4; U02_P2 | Quiz 2 (hand DP) |
| 8 | L15 Progressive alignment · L16 HMMs I | S08 Deriving scores · U02_C6 | Durbin 6.4, 3.2; U02_Q1, U02_Q2 | Mid-semester test (L1–L12) |

**Checkpoint:** you can solve for λ for a simple scoring system, turn a raw score into a bit score and an E-value, and explain why a progressive aligner can lock in an early mistake.

## Month 3 — HMMs, profile HMMs and trees (weeks 9–12)

| Week | Lectures | Practical | Self-study | Due |
|---|---|---|---|---|
| 9 | L17 HMMs II · L18 Profile HMMs | S09 Clustal / MUSCLE · U03_C1, U03_C2 | Durbin 3.2–3.3, 5.1–5.4 | Assignment 1 due |
| 10 | L19 MSA by profile HMM training · L20 Tree of life | S10 HMMER · U03_C3, U03_C4 | Durbin 5.5–5.7, 6.5, 7.1–7.2; U03_P | — |
| 11 | L21 Distances, UPGMA · L22 Neighbour joining | S11 Distance trees · U04_C1 | Durbin 7.3, 8.1; U03_Q | Quiz 3 (Unit 3); mini-project issued |
| 12 | L23 Parsimony · L24 Bootstrap, likelihood | S12 PhyML · U04_C2, U04_C3 | Durbin 7.4, 7.5, 8.3–8.4; U04_P | — |

**Checkpoint:** you can run Viterbi and forward by hand for two or three symbols, do one neighbour-joining step, and count Fitch changes on a small tree.

## Month 4 — RNA structure and synthesis (weeks 13–15)

| Week | Lectures | Practical | Self-study | Due |
|---|---|---|---|---|
| 13 | L25 Simultaneous alignment and phylogeny · L26 RNA structure, Nussinov | S13 RNA secondary structure · U05_C1 | Durbin 8.5, 10.1–10.2; U04_Q | — |
| 14 | L27 Energy minimisation · L28 Partition function | S14 Mini-project session | Durbin 10.2–10.3; U05_C2; U05_P | Quiz 4 (Unit 4) |
| 15 | L29 Comparative structure, SCFGs · L30 Synthesis | S15 Practical exam and viva | Durbin 10.3–10.5; U05_Q; revise the cheat sheets | Mini-project due |

**Checkpoint:** you can fill a Nussinov matrix, add up the stacking and loop energies of a hairpin, and read an RNAfold output line by line.

## Time budget per week

| Activity | Hours |
|---|---|
| Lectures | 2 |
| Practical block (Part A tool, Part B notebook) | 4 |
| Reading (Durbin sections listed) | 1.5 |
| Practice notebook | 1.5 |
| Quiz notebook, revision | 1 |
| **Total** | **10** |

## Exam preparation

- The four cheat sheets in `references/cheatsheets/` hold every recurrence you are expected to write from memory.
- Each unit's question bank in `assessments/question_bank/` has numerical items with worked answers; redo them without looking.
- Practise one hand calculation per unit: a Gotoh cell, a λ for a toy matrix, an SP column score, a Viterbi step, an NJ Q-value, a Fitch count, a Nussinov cell.
