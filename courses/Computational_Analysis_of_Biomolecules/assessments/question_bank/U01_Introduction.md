# Question Bank — Unit 1: Introduction (L1–L3)

Each question is tagged with its learning outcome (LO) and lecture. Numerical answers were computed with `builder/algos.py` or by the arithmetic shown. Answers follow each section.

## Section A — Multiple-choice (15)

1. [LO1, L1] "HBA and HBB are 43.6 % identical." Which word describes the number? (a) homology (b) identity (c) orthology (d) similarity score
2. [LO1, L1] Human HBA and HBB arose by gene duplication. They are (a) orthologues (b) xenologues (c) paralogues (d) analogues
3. [LO1, L1] The twilight zone of protein alignment is roughly (a) 20–35 % identity (b) 50–70 % (c) 70–90 % (d) above 90 %
4. [LO1, L1] An alignment column with two residues asserts that they (a) have the same chemistry (b) descend from one ancestral residue (c) are both conserved (d) are in the same secondary structure
5. [LO1, L2] Under the i.i.d. model, P(x) for x = ACG is (a) q_A + q_C + q_G (b) q_A q_C q_G (c) a_AC a_CG (d) 1/64 always
6. [LO1, L2] Bayes' theorem gives (a) P(M | D) from P(D | M) and P(M) (b) P(D | M) from P(M) (c) the ML estimate (d) the expected score
7. [LO1, L2] Casino prior P(loaded) = 0.01, loaded P(6) = 0.5. After "666", P(loaded) is (a) 0.0294 (b) 0.0833 (c) 0.9983 (d) 0.2143
8. [LO1, L2] HBA (142 residues) has one Cys. Its ML probability is (a) 0.0070 (b) 0.0123 (c) 0.0500 (d) 0
9. [LO1, L2] With Laplace pseudocounts (α = 1, 20 amino acids), the estimate for Cys in HBA is (a) 0.0070 (b) 0.0062 (c) 0.0123 (d) 0.0141
10. [LO1, L2] Pseudocounts are the posterior mean under a (a) Gaussian prior (b) Dirichlet prior (c) Poisson model (d) Gumbel distribution
11. [LO1, L3] A first-order Markov chain over DNA has how many transition probabilities? (a) 16 (b) 4 (c) 64 (d) 12
12. [LO1, L3] In the course's CpG model, P(G | C) inside islands is (a) 0.079 (b) 0.347 (c) 0.395 (d) 0.272
13. [LO1, L3] β_CG = log₂(0.272/0.079) ≈ (a) 0.57 (b) 1.78 (c) 3.44 (d) –1.78
14. [LO1, L3] CpG is rare in bulk human DNA because (a) methylated C deaminates to T (b) G is rare (c) CG is a stop codon (d) polymerase avoids it
15. [LO1, L3] A sliding-window CpG score cannot give island boundaries; the model that can is (a) a zero-order model (b) a substitution matrix (c) a hidden Markov model (d) UPGMA

**Answers:** 1 b · 2 c · 3 a · 4 b · 5 b · 6 a · 7 d · 8 a · 9 c · 10 b · 11 a · 12 d · 13 b · 14 a · 15 c

## Section B — Short answer (6)

1. [LO1, L1] Explain why "70 % homologous" is incorrect and rewrite it.
   *Answer:* Homology is common ancestry (yes/no). Write "homologous and 70 % identical".
2. [LO1, L2] Compute P(loaded | 66) with prior 0.01.
   *Answer:* 0.01 × 0.25 / (0.01 × 0.25 + 0.99/36) = 0.0025/0.0300 = **0.0833**.
3. [LO1, L2] Give the likelihood ratio and posterior odds for ten sixes (prior odds 1:99).
   *Answer:* LR = 3¹⁰ = 59 049; posterior odds = 59 049/99 = 596.5; P = 0.9983.
4. [LO1, L2] A 50-residue peptide lacks Trp. Give the ML and Laplace estimates of q_W and one consequence of the ML value.
   *Answer:* 0 and 1/70 = 0.0143; with 0 any sequence containing W gets probability 0.
5. [LO1, L3] Score CGCG with β_CG = 1.782, β_GC = 0.570. Give bits per transition.
   *Answer:* 1.782 + 0.570 + 1.782 = 4.134 bits; 1.378 bits per transition.
6. [LO1, L3] Why was the "–" chain trained on the non-island part of the HOXA region rather than on random sequence?
   *Answer:* The null must represent real background DNA with its genuine dinucleotide biases (CpG depletion), not uniform random sequence; otherwise the score would detect "being human DNA" rather than "being an island".

## Section C — Long answer (2)

1. [LO1, L2] *Bayesian casino.* (a) Derive Bayes' theorem from the product rule. (b) For rolls "6 6 1 6 6" compute P(loaded) with prior 0.01 (loaded: P(6) = 0.5, others 0.1). (c) Explain how the prior acts like a database-size correction in sequence searching.
   *Answer:* (b) P(D | fair) = (1/6)⁵ = 1.286 × 10⁻⁴; P(D | loaded) = 0.5⁴ × 0.1 = 6.25 × 10⁻³; LR = 48.6; posterior odds = 48.6/99 = 0.491; P = **0.329**. (c) With N candidates and few true homologues, the prior odds of any one being related are ~1/N; a score must overcome log N bits — as E = mn2^{–S'} does.
2. [LO1, L3] *CpG Markov chains.* Describe how to train the + and – chains, build the β table, score windows, and choose a threshold. Report the numbers obtained on HOXA/HBB (36/36 islands positive; 748 HBB windows, 8 positive, max 0.216 bits/base) and explain why an HMM improves on window scanning.
   *Answer:* Count dinucleotides inside annotated islands (+) and outside (–) with pseudocounts, normalise rows, β = log₂ ratio, sum β over transitions / length; threshold 0 for equal priors; HMM adds hidden island/non-island states with switching probabilities, labelling each base (Viterbi/posterior) without a window.
