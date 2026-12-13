# Computational Analysis of Biomolecules — Course Plan

> **Programme:** B.Tech. Bioinformatics, Semester IV (outline w.e.f. July 2017)
> **Code:** CBBI-507
> **Credits:** 4 (L-T-P 2-0-2) in the B.Tech. outline; the syllabus PDF prints the same course as 4(2-0-4) hours — two lecture hours and four practical hours per week
> **Syllabus source:** [`../../SYLLABUS.md`](../../SYLLABUS.md) and this folder's [`SYLLABUS.md`](SYLLABUS.md)
> **Academic inspiration:** Department of Computational Biology & Bioinformatics, Jacob Institute of Biotechnology & Bioengineering (JIBB, formerly JSBB), [Sam Higginbottom University of Agriculture, Technology and Sciences (SHUATS)](https://shuats.edu.in/), Prayagraj, UP, India.
>
> Everything under "Official syllabus" is from the university documents. Lecture counts, the weekly schedule, the added practicals, the tool substitutions, the assessment split and the folder layout are proposals in this plan and can be changed.

---

## Contents

1. [Course at a glance](#1-course-at-a-glance)
2. [Learning outcomes](#2-learning-outcomes)
3. [Design decisions](#3-design-decisions)
4. [Theory plan, unit by unit](#4-theory-plan-unit-by-unit)
5. [Practical plan](#5-practical-plan)
6. [Week-by-week schedule](#6-week-by-week-schedule)
7. [Assessment plan](#7-assessment-plan)
8. [Folder structure](#8-folder-structure)
9. [Material to build](#9-material-to-build)
10. [References](#10-references)
11. [Python notebooks](#11-python-notebooks)

### Official syllabus

- **B.Tech. outline:** 4 credits, L-T-P 2-0-2
- **Syllabus PDF:** credit hours 4(2-0-4)

**Theory**

- **Introduction:** Sequence similarity, homology, and alignment, Probabilities and probabilistic models
- **Pairwise alignment:** Introduction: The scoring model, Alignment algorithms, Dynamic programming with more complex models, Heuristic alignment algorithms, Linear space alignments, Significance of scores, Deriving score parameters from alignment data
- **Multiple sequence alignment methods:** What a multiple alignment means,Scoring a multiple alignment, Multidimensional dynamic programming, Progressive alignment methods, Multiple alignment by profile HMM training
- **Building Phylogenetic trees:** The tree of life, Background on trees, Making a tree from pairwise distances, Parsimony, Assessing the trees: the bootstrap, Simultaneous alignment and phylogeny
- **RNA structure analysis:** secondary structure prediction

**Practicals**

1. To study about the NCBI site.
2. To search literature databases using Entrez tool.
3. To retrieve a nucleotide sequence from the GenBank database and analyze various formats of the data stored.
4. To retrieve a protein sequence from the UniProtKB database and analyze various formats of the data stored.
5. To perform database searching for a protein sequence using the BLASTp program.
6. To perform database searching for a nucleotide sequence using the FASTA program.
7. To perform multiple sequence alignment protein sequences using the ClustalW2 program.
8. To predict the open reading frames (ORFs) in a nucleotide sequence using the ORF finder.
9. To perform the phylogenetic analysis of nucleotide/protein sequences using the PhyML server.
10. To perform the RNA secondary structure prediction using the GeneBee-Molecular Biology Server.

---

## 1. Course at a glance

| Unit | Syllabus topic | Lectures | Practicals |
|---|---|---|---|
| 1 | Introduction: similarity, homology, alignment; probabilities and probabilistic models | 3 (L1–L3) | P1, P2, P3, P8 |
| 2 | Pairwise alignment | 9 (L4–L12) | P4, P5, P6 (added: A1, A2) |
| 3 | Multiple sequence alignment methods (with the HMM background they need) | 7 (L13–L19) | P7 (added: A3) |
| 4 | Building phylogenetic trees | 6 (L20–L25) | P9 (added: A4) |
| 5 | RNA structure analysis: secondary structure prediction | 5 (L26–L30) | P10 |
| | **Total** | **30** | **10 syllabus + 4 added, in 13 sessions** |

Assumes a 15-teaching-week semester: 30 lecture hours and 15 practical sessions of 4 hours (60 practical hours).

**How the practical hours are used.** The outline gives 2 practical credits; the syllabus PDF prints 4 practical hours a week. This plan takes the PDF at its word: one 4-hour laboratory block per week, split into

- **Part A (about 2 h): the tool practical** — the syllabus practical on the web server or command-line tool, recorded in the lab file as usual;
- **Part B (about 2 h): the algorithm lab** — the matching Python notebook, where students implement or complete the algorithm behind the tool on the same molecules and compare their numbers with the tool's.

If the department runs two 2-hour slots instead, Part A and Part B become the two slots of the week. If only 2 hours a week are available, keep Part A and set the course notebook as homework.

**Where the course sits.** Students arrive from Concepts of Bioinformatics (Semester II: databases, BLAST and FASTA by hand and on the web, MSA and trees at concept level, hand-filled Needleman–Wunsch/Smith–Waterman on toy sequences, UPGMA by hand), Basics of Genomics & Proteomics (Semester III), C programming, Data Structures in C and Object-Oriented Programming. They have **not** had Python (Python for Bioinformatics, CBBI-511, is Semester V). They take Statistical Methods alongside or have just finished it. This course feeds Biological Databases (CBBI-508), Pattern Analysis (CBBI-603, which returns to HMMs), Phyloinformatics (CBBI-604, which returns to likelihood trees) and Molecular Structure Prediction I/II.

**What is new compared with Semester II.** Concepts of Bioinformatics showed *what* alignment, BLAST, MSA and trees produce. This course shows *how* they are computed and *why the numbers mean what they say*: log-odds scoring, affine-gap DP, linear-space and banded DP, seed-and-extend heuristics, Karlin–Altschul statistics, deriving matrices from data, hidden Markov models and profile HMMs, sum-of-pairs and progressive alignment, neighbour joining, parsimony, the bootstrap, and RNA folding by dynamic programming. Every algorithm is written in a notebook and checked against an established tool.

---

## 2. Learning outcomes

By the end of the course a student can:

1. **LO1** — Distinguish similarity, identity and homology, and use probability, likelihood, Bayes' theorem and Markov chains to build and compare simple probabilistic models of sequences.
2. **LO2** — Write the recurrences for global, local, overlap and affine-gap pairwise alignment, fill the matrices by hand for short sequences, implement them, and explain banded, linear-space and seed-and-extend (BLAST, FASTA) speed-ups and what each gives up.
3. **LO3** — Explain substitution scores as log-odds ratios, derive a substitution matrix from aligned data, and judge the significance of an alignment score with Karlin–Altschul statistics (λ, K, bit score, E-value) and with shuffled-sequence (empirical) distributions.
4. **LO4** — Score a multiple alignment (sum-of-pairs, entropy), explain why exact multidimensional DP does not scale, carry out progressive alignment, and use hidden Markov models (Viterbi, forward, backward, posterior decoding, Baum–Welch) and profile HMMs to align and search sequences.
5. **LO5** — Build phylogenetic trees from distances (UPGMA, neighbour joining) and from characters (Fitch and Sankoff parsimony), assess them with the bootstrap, and read a maximum-likelihood tree produced by PhyML.
6. **LO6** — Predict RNA secondary structure with the Nussinov algorithm and with a nearest-neighbour energy model, compare predictions with a reference structure (sensitivity, PPV), and explain comparative (covariation, SCFG) evidence.
7. **LO7** — Retrieve sequences and literature from NCBI, Entrez and UniProtKB, and run BLAST, FASTA/SSEARCH, EMBOSS, Clustal Omega/MUSCLE/ClustalW, HMMER, PhyML and RNAfold with stated versions and parameters, relating every number in their output to the algorithm behind it.

Each lecture, practical, notebook and question is tagged with the outcome it serves.

---

## 3. Design decisions

**One protein family, one RNA, one tree-of-life protein.** Three threads run through the semester, each chosen because it has good structures, many homologues and a place in the textbook:

| Thread | Molecules (accessions) | Used for | Why |
|---|---|---|---|
| **Globins** (extends the HBB thread of Concepts of Bioinformatics) | Durbin's six globins: HBA_HUMAN P69905, HBB_HUMAN P68871, MYG_PHYMC P02185, GLB5_PETMA P02208, LGB2_LUPLU P02240, GLB1_GLYDI P02216; the human globin family (9 proteins); Pfam PF00042 seed alignment (73 sequences) | Units 1–3: scoring, DP, significance, deriving scores, MSA, profile HMMs | Students already know HBB. The textbook (Durbin et al., chapters 2, 5, 6) uses the same globins, so lecture, book and notebook numbers line up. HBA vs HBB is an easy homologous pair (43.6 % identity); HBA vs leghaemoglobin LGB2 is a twilight-zone pair (16.4 % identity) that makes significance testing necessary. |
| **Cytochrome c** | 19 mitochondrial cytochromes c from animals, fungi, plants and protists (UniProt accessions in `data/README.md`); human *CYCS* mRNA NM_018947 | Unit 1 (GenBank, ORF finder), Unit 4 (trees) | The protein Fitch & Margoliash used for the first distance tree in 1967; one copy per genome, so the gene tree should approach the species tree; short (about 105 residues), so bootstrap support is low in places, which is itself a lesson. |
| **Yeast tRNA-Phe** | PDB 1EHZ chain A (76 nt); Rfam RF00005 | Unit 5 | A crystal structure gives an independent reference: the cloverleaf pairs were taken from the 1EHZ coordinates (see `data/README.md`), and both Infernal (Rfam) and RNAfold agree with it. |

For Markov chains (Unit 1) the course uses two human genome regions from UCSC (hg38): the HOXA cluster (160 kb, 36 annotated CpG islands) for training and the beta-globin locus (75 kb, no annotated CpG island) for testing, so the CpG example also connects to the globin thread.

**Algorithms are implemented, then checked against a tool.** Every C notebook writes the algorithm in plain Python and compares the result with an established implementation on the same input: Biopython `PairwiseAligner` (NW, SW, overlap, affine — exact score agreement, including EMBOSS needle's 292.5 for HBA vs HBB), Biopython `DistanceTreeConstructor` (NJ — identical topology), brute-force enumeration (Viterbi and forward on a 7-roll casino example; Nussinov on random 12-mers), PhyML (bootstrap), HMMER (profile HMM scores) and ViennaRNA RNAfold (folding). The implementations live once in `builder/algos.py`, are tested by `builder/test_algos.py`, and are copied into notebooks by the builders, so the code students read is the tested code.

**Python for C programmers.** Students know C, data structures and OOP but no Python. U01_C1 is a one-session bridge (lists ↔ arrays, dicts ↔ hash tables, `for` over sequences, functions, NumPy arrays as 2-D tables). Later notebooks introduce each new Python feature in a short "Python note" box where it first appears. Practice notebooks ask students to complete functions from a scaffold — the recurrence line of a DP, the update of a Viterbi cell, the cost of a Sankoff node — never to design one from nothing.

**Syllabus items that have aged.** Teach the concept the syllabus names on the tool that exists today, and say so in class:

| Syllabus item | Status (checked December 2026) | What to teach |
|---|---|---|
| P1–P2 NCBI site, Entrez literature | Current; both were done in Semester II | One combined session (S01): a fast NCBI tour focused on the resources this course uses (Protein, Structure, Taxonomy, BLAST, CDD), and PubMed searches for the original algorithm papers (Needleman–Wunsch 1970, Smith–Waterman 1981, Gotoh 1982, BLAST 1990, NJ 1987, PhyML 2010, ViennaRNA 2011), run on the website and through E-utilities |
| P3 GenBank formats | Current | Human *CYCS* mRNA NM_018947: GenBank, FASTA, ASN.1, XML views; feature locations |
| P4 UniProtKB formats | Current | HBA_HUMAN P69905: text, FASTA, XML, JSON, GFF; Swiss-Prot vs TrEMBL |
| P5 BLASTp | Current (NCBI BLASTP 2.18.0+ on the server in December 2026) | HBA_HUMAN and LGB2_LUPLU against Swiss-Prot; read λ, K, bit scores and E-values against Lecture 10 |
| P6 "FASTA program" for a nucleotide sequence | FASTA36 suite current at EMBL-EBI (Job Dispatcher) | Run FASTA (and SSEARCH) at EBI; for the syllabus wording, run a nucleotide FASTA of *CYCS* mRNA against EMBL/ENA coding sequences; for the algorithm, run FASTA36/SSEARCH36 locally on the course library and use `ssearch36 -k` (the old PRSS) for shuffle-based significance |
| P7 ClustalW2 | ClustalW2 is no longer developed (last release 2.1, 2010); EBI retired its web form | Teach with Clustal Omega and MUSCLE at EBI; run ClustalW 2.1 once (local binary or EBI legacy archive) so the record matches the syllabus; compare all three by sum-of-pairs score |
| P8 ORF finder | NCBI ORFfinder current (web) | ORFfinder on NM_018947; EMBOSS `getorf` as the offline equivalent; link to the Markov-chain idea of coding potential |
| P9 PhyML server | PhyML 3.3 current; web server at ATGC Montpellier (`www.atgc-montpellier.fr/phyml/`); also NGPhylogeny.fr | Run on the ATGC server when it is up, local `phyml` otherwise; LG model, 100 bootstraps on the cytochrome c alignment |
| P10 GeneBee server | **Defunct** — the GeneBee Molecular Biology Server (Moscow State University) no longer answers | Use the ViennaRNA RNAfold WebServer (`rna.tbi.univie.ac.at`), and say in the lab sheet that this replaces GeneBee. GeneBee's method (stem enumeration with energy and a greedy assembly) is mentioned in Lecture 26 for history |
| "Simultaneous alignment and phylogeny" | Research topic | One lecture: Sankoff's tree alignment, TKF91 and statistical alignment as ideas; what BAli-Phy and PRANK do; no lab |

**HMMs placed inside Unit 3.** The syllabus names "Multiple alignment by profile HMM training" but has no separate HMM unit. Durbin's chapter 3 (Markov chains and HMMs) is therefore taught in two halves: Markov chains in Unit 1 under "probabilistic models" (L3), hidden Markov models in Unit 3 (L16–L17) immediately before profile HMMs need them. Pair HMMs (Durbin chapter 4) get one lecture (L7) as the probabilistic reading of affine-gap DP.

**Server dependence.** Every practical has a saved copy of the real tool output in `data/expected/`, produced by actually running the tool (versions and commands in `data/README.md`). Notebooks never call a server without a fallback to these files.

**Never fabricate tool output.** Anything presented as BLAST, FASTA, EMBOSS, Clustal, MUSCLE, HMMER, PhyML, Infernal or RNAfold output in this folder came from running that program. Numbers produced by the course's own implementations are labelled as such.

---

## 4. Theory plan, unit by unit

The order follows Durbin, Eddy, Krogh & Mitchison, *Biological Sequence Analysis* (1998): chapter 1 → Unit 1; chapters 2 and 4 → Unit 2; chapters 3, 5 and 6 → Unit 3; chapters 7 and 8 (in part) → Unit 4; chapter 10 → Unit 5.

### Unit 1 — Introduction (3 lectures) · LO1

*Syllabus:* Sequence similarity, homology, and alignment, Probabilities and probabilistic models.

| L | Content |
|---|---|
| 1 | Course map; the three threads. Similarity is measured, homology is inferred: identity, similarity, homology, orthology, paralogy; why "70 % homologous" is wrong. The twilight zone: HBA vs HBB (43.6 % identity) against HBA vs leghaemoglobin (16.4 %). What an alignment claims (positional homology). What Semester II showed and what this course adds. |
| 2 | Probabilities for sequences: outcomes, distributions over residues, joint and conditional probability, independence, the i.i.d. sequence model. Bayes' theorem on the occasionally dishonest casino (three sixes → P(loaded) = 0.214 with a 1 % prior; ten sixes → 0.998). Likelihood and maximum-likelihood estimates from counts; the zero-count problem (HBA has one Cys: ML 0.0070) and pseudocounts / Dirichlet priors (0.0123); posterior and MAP. |
| 3 | Model comparison by log-odds; first-order Markov chains; CpG islands as the worked example (trained on 36 islands of the HOXA cluster: P(G \| C) = 0.272 inside vs 0.079 outside, β_CG = 1.78 bits); sliding-window scores on the beta-globin locus; Markov chains for coding potential (link to the ORF practical). Why hidden states are needed (preview of Unit 3). |

*Check:* Quiz 1 includes a Bayes calculation and a Markov-chain log-odds score by hand.

### Unit 2 — Pairwise alignment (9 lectures) · LO2, LO3

*Syllabus:* The scoring model, Alignment algorithms, Dynamic programming with more complex models, Heuristic alignment algorithms, Linear space alignments, Significance of scores, Deriving score parameters from alignment data.

| L | Content |
|---|---|
| 4 | The scoring model: alignment score as a log-likelihood ratio of a match model to a random model; substitution scores s(a,b) = log(p_ab / q_a q_b); BLOSUM62 read as half-bits; why the expected score must be negative (–0.93 for BLOSUM62 on the course background); gap penalties as log-probabilities, linear vs affine. |
| 5 | Alignment algorithms: one recurrence, four boundary conditions — global (NW), local (SW), repeated matches, overlap (ends-free). Durbin's HEAGAWGHEE / PAWHEAE example with BLOSUM50, gap –8: global 1, local 28, overlap 25, repeated matches (T = 20) 9. Traceback and ties. O(nm). |
| 6 | DP with more complex models I: general gap functions (O(n³)) and affine gaps by Gotoh's three-matrix recurrence; worked example by hand; HBA vs HBB with BLOSUM62, open –11 / extend –1: global 286, local 288; reproducing EMBOSS needle's 292.5 (open 10, extend 0.5, free end gaps). |
| 7 | DP with more complex models II: alignment as a finite-state machine; the pair HMM (states M, X, Y); Viterbi in the pair HMM is Gotoh; the forward sum over all alignments and posterior match probabilities as ideas. |
| 8 | Heuristic alignment algorithms: banded DP (band width must cover the length difference); FASTA (k-tuples, diagonals, init1/initn/opt); BLAST (neighbourhood words: 21 words for PQG at T = 11, 9 at T = 13; two-hit; X-drop extension; gapped extension); what speed costs in sensitivity; spaced seeds. |
| 9 | Linear space alignments: score in two rows; Hirschberg's divide-and-conquer (forward half + reversed backward half, find the crossing column, recurse); time stays O(nm), memory O(n + m); Myers–Miller for affine gaps. |
| 10 | Significance of scores I: why maximum scores follow an extreme-value (Gumbel) distribution; Karlin–Altschul: λ solves Σ p_a p_b e^{λ s_ab} = 1 (0.310 nats for BLOSUM62 on the course background); K; E = K m n e^{–λS}; bit score S' = (λS – ln K)/ln 2; P = 1 – e^{–E}; relative entropy H (0.547 bits per pair). |
| 11 | Significance of scores II: empirical significance by shuffling (HBA vs LGB2 local score 39 against 200 shuffles: mean 29.5, SD 5.0, Z = 1.88, Gumbel P ≈ 0.049; SSEARCH36 with 1000 shuffles: E(1) = 0.032); why Z-scores mislead for local alignment; the Bayesian view (Durbin 2.7); database size and multiple testing. |
| 12 | Deriving score parameters from alignment data: counting pairs; PAM (Dayhoff): PAM1 from close pairs, PAM-n as a matrix power, identity falls to about 28 % at PAM250 in a 4-letter toy model; BLOSUM (Henikoff): blocks, clustering at 62 %, weighted pair counts, s = round(2 log₂ q/e); our globin-only "BLOSUM" from the Pfam seed correlates 0.84 with BLOSUM62; gap parameters from data. |

*Check:* Quiz 2 — fill a Gotoh matrix by hand; mid-semester test covers L1–L12.

### Unit 3 — Multiple sequence alignment methods (7 lectures) · LO4

*Syllabus:* What a multiple alignment means, Scoring a multiple alignment, Multidimensional dynamic programming, Progressive alignment methods, Multiple alignment by profile HMM training.

| L | Content |
|---|---|
| 13 | What a multiple alignment means: positional homology across many sequences; structural vs evolutionary alignment; what an MSA is used for. Scoring: sum-of-pairs (and its over-counting), weighted SP, minimum entropy, sequence weighting. Clustal Omega, ClustalW 2.1 and MUSCLE on the nine human globins score 4689, 5117 and 5014 under one SP scheme — and why a lower SP score is not necessarily a worse alignment. |
| 14 | Multidimensional DP: the 3-D cube, 7 predecessors, O(2^N L^N) time; exact 3-sequence alignment of HEAGAW / PAWHEA / HEAWGH; the Carrillo–Lipman bound and the MSA program; why nobody aligns 20 proteins exactly. |
| 15 | Progressive alignment: Feng–Doolittle ("once a gap, always a gap"), ClustalW (NJ guide tree, sequence weights, position-specific gap penalties), profile–profile alignment; iterative refinement (MUSCLE), consistency (T-Coffee), and Clustal Omega (mBed guide trees, HMM–HMM alignment with HHalign). |
| 16 | Hidden Markov models I: from Markov chains to hidden states; the occasionally dishonest casino; most probable path by Viterbi (in log space); checking Viterbi by brute force on 7 rolls; decoding 300 simulated rolls. |
| 17 | Hidden Markov models II: forward and backward algorithms; P(x); posterior decoding and why it can beat Viterbi per position; parameter estimation with known paths, Baum–Welch (EM), Viterbi training; local optima. |
| 18 | Profile HMMs: from a PSSM (ungapped profile) to match, insert and delete states; scoring a sequence against a profile (Viterbi, forward, log-odds against a null model); pseudocounts and Dirichlet mixtures in outline; HMMER and Pfam; E-values for profile scores. |
| 19 | Multiple alignment by profile HMM training: building a model from an MSA (match-column rule, MAP column assignment); training from unaligned sequences (Baum–Welch / Viterbi training, initialisation, noise injection, model surgery); aligning every sequence to the model gives an MSA (`hmmalign`). The Pfam globin model built in S10 scores every globin of the course library and no control. |

*Check:* Quiz 3 — SP score of a short MSA; one Viterbi step by hand.

### Unit 4 — Building phylogenetic trees (6 lectures) · LO5

*Syllabus:* The tree of life, Background on trees, Making a tree from pairwise distances, Parsimony, Assessing the trees: the bootstrap, Simultaneous alignment and phylogeny.

| L | Content |
|---|---|
| 20 | The tree of life: from Darwin's sketch to SSU rRNA (Woese: three domains) and the cytochrome c tree of Fitch & Margoliash (1967). Background on trees: rooted/unrooted, binary, Newick; number of unrooted trees (2n–5)!! — 15 for 5 taxa, 2 027 025 for 10, about 6.3 × 10¹⁸ for our 19 cytochromes; gene trees and species trees. |
| 21 | Making a tree from pairwise distances I: p-distance and multiple hits; Jukes–Cantor, Poisson and Kimura protein corrections (human–yeast cytochrome c: p = 0.375, Poisson 0.470, Kimura 0.516); ultrametric trees and UPGMA (recap) and when they fail; additive trees and the four-point condition. |
| 22 | Making a tree from pairwise distances II: neighbour joining step by step (Q-matrix, branch lengths, distance update); NJ recovers any additive tree; the cytochrome c NJ tree; rooting with an outgroup or midpoint. |
| 23 | Parsimony: Fitch's small-parsimony algorithm; Sankoff's weighted version; informative sites; large parsimony — exhaustive search (15 trees for 5 taxa), branch and bound, NNI/SPR; long-branch attraction. |
| 24 | Assessing the trees: the bootstrap (Felsenstein 1985) — resample columns, rebuild, count clades; what 70 % does and does not mean. Likelihood trees in brief: substitution models (JC, LG), Felsenstein's pruning idea, PhyML's search; reading PhyML output (log-likelihood –1756.74 for the cytochrome c alignment, LG). Comparing trees with the Robinson–Foulds distance (NJ vs PhyML: RF = 6). |
| 25 | Simultaneous alignment and phylogeny: why fixing the MSA first biases the tree; Sankoff's tree-alignment DP; the TKF91 insertion–deletion process and statistical alignment; practical tools (PRANK, BAli-Phy) in outline. |

*Check:* Quiz 4 — NJ on a 4-taxon matrix; Fitch length of one site.

### Unit 5 — RNA structure analysis: secondary structure prediction (5 lectures) · LO6

*Syllabus:* secondary structure prediction.

| L | Content |
|---|---|
| 26 | RNA secondary structure: base pairs (Watson–Crick and G·U), stems, hairpin, bulge, interior and multiloops, dot-bracket notation, pseudoknots; the tRNA cloverleaf (21 pairs in yeast tRNA-Phe, from 1EHZ). The Nussinov algorithm: maximise base pairs; recurrence, traceback, O(n³); "GGGAAAUCC" folds into 3 pairs. Historic servers (GeneBee) and why maximising pairs fails (tRNA: 28 pairs, only 24 % of true pairs). |
| 27 | Energy minimisation (Zuker): nearest-neighbour model — stacking energies (Turner 2004: 5'GG/3'CC = –3.3 kcal/mol), loop penalties by length; V and WM matrices; a reduced model in the notebook vs RNAfold. |
| 28 | Beyond one structure: the partition function and base-pair probabilities (McCaskill); ensemble diversity (23.4 for tRNA-Phe), MEA structures, suboptimal structures; reading RNAfold output (MFE –22.40 kcal/mol, identical to the 1EHZ cloverleaf). |
| 29 | Comparative structure prediction: compensatory changes and covariation (mutual information); consensus folding (RNAalifold); stochastic context-free grammars and covariance models (Infernal, Rfam) as the RNA analogue of profile HMMs. |
| 30 | Synthesis: how the five units fit (scoring → DP → probability → search → trees → RNA); one problem worked end to end; what Semester V–VI courses build on this. Revision. |

---

## 5. Practical plan

One 4-hour session each (Part A tool practical, Part B algorithm lab; see §1). Order follows the theory, so it differs from the syllabus numbering; the syllabus number is kept in the second column for the practical record. "A" numbers are additions proposed in this plan.

| Session | No. | Practical | Tools | Part B notebook | What the student submits | LO |
|---|---|---|---|---|---|---|
| 1 | P1 + P2 | The NCBI site and Entrez literature search | NCBI home, Protein, Structure, Taxonomy, BLAST, CDD; PubMed field tags; E-utilities (`esearch`, `esummary`) | U01_C1 Python for sequence analysis | Map of NCBI resources used in this course; PMIDs and counts for 8 algorithm papers, by web and by E-utilities | 7 |
| 2 | P3 | GenBank nucleotide record and its formats | NCBI Nucleotide NM_018947 (GenBank, FASTA, ASN.1, XML); EMBOSS `seqret` | U01_C2 Probabilistic models | Annotated flat file; CDS coordinates; the same record in four formats | 7, 1 |
| 3 | P8 | ORF prediction | NCBI ORFfinder on NM_018947; EMBOSS `getorf` | U01_C3 Markov chains and CpG islands | ORF table at two minimum lengths; which ORF is the annotated CDS and why | 7, 1 |
| 4 | P4 | UniProtKB protein record and its formats | UniProtKB P69905 (text, FASTA, XML, JSON, GFF); Swiss-Prot vs TrEMBL; ID mapping | U02_C1 Scoring model | Line-code table for the UniProt text entry; Durbin's six globins downloaded in FASTA | 7, 3 |
| 5 | A1 | Pairwise alignment by dynamic programming (supports syllabus theory "alignment algorithms", "DP with more complex models") | EMBOSS Needle and Water at EBI (or local) on HBA/HBB and HBA/LGB2 | U02_C2 Global, local, overlap; U02_C3 Gotoh | Own NW/SW/Gotoh scores equal to Biopython and to EMBOSS (292.5); effect of gap parameters | 2 |
| 6 | P5 | Protein database search with BLASTp | NCBI BLASTp, Swiss-Prot, BLOSUM62, gaps 11/1; HBA_HUMAN and LGB2_LUPLU | U02_C4 Heuristics and linear space | Hit table; λ, K, effective search space read from the report; E-value recomputed from the bit score | 2, 3, 7 |
| 7 | P6 | Database search with the FASTA program | FASTA and SSEARCH at EBI (nucleotide FASTA of NM_018947 against ENA coding sequences; protein FASTA of LGB2); local `fasta36`, `ssearch36 -k 1000` | U02_C5 Significance of scores | FASTA vs SSEARCH hit lists; shuffle statistics for HBA vs LGB2 compared with the notebook's own shuffles | 2, 3, 7 |
| 8 | A2 | Deriving substitution scores from alignments (supports "deriving score parameters") | Pfam PF00042 seed alignment (InterPro); Jalview | U02_C6 Deriving score parameters | A globin-only log-odds matrix; correlation with BLOSUM62; three pairs that differ most, explained | 3 |
| 9 | P7 | Multiple sequence alignment (ClustalW2 → Clustal Omega, MUSCLE) | Clustal Omega and MUSCLE at EBI; ClustalW 2.1 run once; Jalview | U03_C1 Scoring MSA; U03_C2 Progressive alignment | Three MSAs of the nine human globins with SP scores; guide trees compared; conserved haem-pocket columns marked | 4, 7 |
| 10 | A3 | Profile HMMs with HMMER (supports "multiple alignment by profile HMM training") | HMMER 3.4: `hmmbuild` on the Pfam seed, `hmmsearch` on the course library; HMMER web server at EBI | U03_C3 HMMs; U03_C4 Profile HMMs | HMM file; hit table with E-values; own profile-HMM scores against HMMER bit scores | 4, 7 |
| 11 | A4 | Distance trees and neighbour joining (supports "making a tree from pairwise distances") | Clustal Omega alignment of 19 cytochromes c; Bio.Phylo; iTOL for display | U04_C1 Distances and NJ | Distance matrix; own NJ tree identical to Biopython's; outgroup-rooted figure | 5 |
| 12 | P9 | Phylogenetic analysis with PhyML | PhyML 3.3 (ATGC server or local), LG model, 100 bootstraps | U04_C2 Parsimony; U04_C3 Bootstrap | ML tree with support values; NJ vs ML Robinson–Foulds distance; most parsimonious 5-taxon tree | 5, 7 |
| 13 | P10 | RNA secondary structure prediction (GeneBee → RNAfold WebServer) | ViennaRNA RNAfold WebServer (MFE, partition function, MEA); forna viewer; Rfam RF00005 | U05_C1 Nussinov; U05_C2 Energy models | MFE structure of tRNA-Phe vs the 1EHZ cloverleaf; dot plot read; Nussinov and reduced-energy predictions scored by sensitivity and PPV | 6, 7 |
| 14 | — | Mini-project work session | All of the above | — | See §7 | all |
| 15 | — | Practical examination and viva | | | | |

**Tutorial format** (every practical): one explained Jupyter notebook per session, `practicals/Sxx_<Topic>/Sxx_Tutorial.ipynb`, with a filled-in copy `Sxx_Tutorial_Solutions.ipynb` (generated by `builder/practicals.py`). Each tutorial runs: aim and biological question → background (the algorithm in one paragraph) → Part A, a numbered walkthrough of the web server or tool with exact accessions, parameters and "what you should see" notes, followed by a cell for the student's observations → Python cells that load the saved real tool output from `data/` (offline fallback) and analyse it → exercises with assert checks → interpretation questions → common mistakes → summary. The Part B course notebook of the week (table above) follows the tutorial.

**If only the ten syllabus practicals may be recorded:** run P1–P10 as sessions 1–4, 6, 7, 9, 12, 13 and use sessions 5, 8, 10, 11 as tutorials on the same notebooks. The algorithm content of A1–A4 is examined in theory anyway.

---

## 6. Week-by-week schedule

| Week | Lecture 1 | Lecture 2 | Practical (4 h) | Assessment |
|---|---|---|---|---|
| 1 | L1 Similarity, homology, alignment | L2 Probabilities and models | S1 NCBI and Entrez literature (P1+P2) | |
| 2 | L3 Markov chains | L4 The scoring model | S2 GenBank formats (P3) | |
| 3 | L5 Alignment algorithms | L6 Affine gaps (Gotoh) | S3 ORF finder (P8) | |
| 4 | L7 FSMs and pair HMMs | L8 Heuristics: BLAST, FASTA | S4 UniProtKB formats (P4) | Quiz 1 (L1–L5) |
| 5 | L9 Linear space | L10 Significance I | S5 Pairwise DP and EMBOSS (A1) | |
| 6 | L11 Significance II | L12 Deriving scores | S6 BLASTp (P5) | Assignment 1 issued |
| 7 | L13 What an MSA means; scoring | L14 Multidimensional DP | S7 FASTA and shuffles (P6) | Quiz 2 (hand DP) |
| 8 | L15 Progressive alignment | L16 HMMs I: Viterbi | S8 Deriving scores (A2) | Mid-semester test (L1–L12) |
| 9 | L17 HMMs II: forward, backward, training | L18 Profile HMMs | S9 Clustal / MUSCLE MSA (P7) | Assignment 1 due |
| 10 | L19 MSA by profile HMM training | L20 Tree of life; trees | S10 Profile HMMs with HMMER (A3) | |
| 11 | L21 Distances, UPGMA | L22 Neighbour joining | S11 Distance trees and NJ (A4) | Quiz 3 (Unit 3); mini-project issued |
| 12 | L23 Parsimony | L24 Bootstrap; likelihood trees | S12 PhyML (P9) | |
| 13 | L25 Simultaneous alignment and phylogeny | L26 RNA structure; Nussinov | S13 RNA secondary structure (P10) | |
| 14 | L27 Energy minimisation | L28 Partition function | S14 Mini-project session | Quiz 4 (Unit 4) |
| 15 | L29 Comparative RNA structure | L30 Synthesis and review | S15 Practical exam | Mini-project due |

Practicals trail the matching lecture by a week or less. The exception is S13: it runs late in the week of L26, so Part A treats RNAfold as a black box for MFE and the dot plot, Part B does Nussinov (taught in L26), and U05_C2 (energy model) is homework after L27–L28.

---

## 7. Assessment plan

The split below is a proposal; replace the weights with the department's scheme.

| Component | Weight | Notes |
|---|---|---|
| Quizzes (4, best 3 count) | 10% | 15 minutes, closed book; each has a by-hand calculation |
| Assignment 1 | 5% | "Align, score and test": each student gets a different globin pair from the Pfam seed and a gap scheme; fills a Gotoh matrix for a 6 × 5 sub-problem by hand, runs their own Gotoh and EMBOSS Needle, and tests significance by 200 shuffles. Variants and key generated by `assessments/assignment_1/make_variants.py` |
| Mid-semester test | 20% | Units 1–2 (L1–L12) |
| Practical record and continuous lab evaluation | 15% | Tutorial notebook each session (observations, exercises passing, interpretation answers); Part B notebook checks passing |
| Mini-project | 10% | Groups of 2–3: one protein family (or one RNA family) from a supplied list: retrieve → BLAST → MSA → profile HMM search → tree with bootstrap (or RNA consensus structure); 5-page report and notebook |
| Practical exam and viva | 10% | One tool task and one algorithm task drawn from `assessments/exams/practical_exam_pool.md` |
| End-semester exam | 30% | All units, weighted to Units 3–5 |

**Question bank:** per unit at least 15 MCQs, 6 short-answer and 2 long-answer questions, each tagged with its learning outcome, with numerical and hand-DP items (DP cells, Bayes posteriors, λ and E-values, SP scores, Viterbi cells, NJ Q-values, Fitch lengths, Nussinov cells, stacking energies). All numerical answers were computed with `builder/algos.py`.

---

## 8. Folder structure

```
Computational_Analysis_of_Biomolecules/
├── COURSE_PLAN.md            this file
├── README.md                 one-page overview for students
├── SYLLABUS.md               official syllabus text and learning outcomes
├── FOUR_MONTH_ROADMAP.md     15-week study guide and time budget
├── index.html, js/           course web portal (lectures, slides, notebooks, practicals, assessments)
├── lectures/
│   ├── U01_Introduction/             L01–L03 notes (slide outline + detailed notes + in-class checks)
│   ├── U02_Pairwise_Alignment/       L04–L12
│   ├── U03_Multiple_Alignment/       L13–L19
│   ├── U04_Phylogenetic_Trees/       L20–L25
│   └── U05_RNA_Structure/            L26–L30
├── slides/                   one Marp deck per lecture, same unit folders (generated from the lecture notes)
├── practicals/
│   ├── S01_NCBI_and_Entrez_Literature/      S01_Tutorial.ipynb, S01_Tutorial_Solutions.ipynb
│   ├── ...
│   └── S15_Practical_Exam_Viva/
├── notebooks/                Python notebooks: course (C), practice (P), quiz (Q) per unit — see §11
│   ├── U01_Introduction/     U01_C1_....ipynb, U01_P_....ipynb, U01_Q_....ipynb, solutions/
│   └── ...
├── builder/                  algos.py (tested implementations), test_algos.py, compute_numbers.py,
│                             common.py, unit01.py … unit05.py, practicals.py, build_all.py,
│                             build_slides.py, build_web.py
├── outputs/                  written by notebooks; git-ignored, not committed
├── data/
│   ├── README.md, build_data.py      provenance and the script that rebuilds everything below
│   ├── sequences/            globins, controls, cytochromes c, CYCS mRNA, tRNA-Phe, course search library
│   ├── alignments/           Pfam PF00042 seed, Rfam RF00005 seed, cytochrome c Clustal Omega alignment
│   ├── genomic/              HOXA cluster and beta-globin locus (hg38) with CpG-island tables
│   ├── structures/           PDB 1EHZ, derived tRNA-Phe base pairs, Turner 2004 parameters (from ViennaRNA)
│   └── expected/             real tool outputs: BLAST, FASTA36, SSEARCH36, EMBOSS, Clustal, MUSCLE, HMMER, PhyML, RNAfold, Infernal
├── assessments/
│   ├── quizzes/              Quiz 1–4 with keys
│   ├── assignment_1/         problem sheet, per-student variants, generator script, marking key
│   ├── mini_project/         brief, family list, rubric
│   ├── question_bank/        one file per unit
│   └── exams/                mid-semester, end-semester, practical exam pool
└── references/               reading list, tool links, cheat sheets
```

---

## 9. Material to build

Checklist, in the order it is needed.

- [x] `SYLLABUS.md`, `README.md`, `FOUR_MONTH_ROADMAP.md`
- [x] `data/`: sequences, alignments, genome regions, structure, Turner parameters; every tool output generated by `data/build_data.py` with versions recorded
- [x] `builder/algos.py` with tests passing against Biopython and brute force
- [x] Lecture notes and slides for Units 1–2 (L1–L12)
- [x] Practical tutorial notebooks with solutions S1–S8
- [x] Quiz 1, Quiz 2, mid-semester paper
- [x] Assignment 1 variants and marking key
- [x] Lecture notes and slides for Units 3–5 (L13–L30)
- [x] Practical tutorial notebooks with solutions S9–S15
- [x] Mini-project brief, family list, rubric
- [x] Quiz 3, Quiz 4, practical exam pool, end-semester paper
- [x] Question bank, one file per unit
- [x] Python notebooks: 18 course, 6 practice, 6 quiz, with solutions and keys (§11)
- [x] Cheat sheets: DP recurrences, HMM algorithms, tree methods, RNA folding
- [ ] Lab image check before week 1: browser access to NCBI, EBI Job Dispatcher, UniProt, ATGC PhyML, RNAfold WebServer; Jalview; local EMBOSS, FASTA36, Clustal Omega, MUSCLE, HMMER, PhyML, ViennaRNA if the lab can install them (all are on bioconda)
- [ ] Try U01_C1 with two students who have not used Python before week 1

---

## 10. References

The syllabus PDF lists no textbooks. The theory headings follow one book chapter by chapter, so it is the core text.

**Core text**
- Durbin R., Eddy S.R., Krogh A., Mitchison G. *Biological Sequence Analysis: Probabilistic Models of Proteins and Nucleic Acids.* Cambridge University Press, 1998. Chapters 1–8 and 10.

**Supporting**
- Jones N.C., Pevzner P.A. *An Introduction to Bioinformatics Algorithms.* MIT Press, 2004 (DP, Hirschberg, trees, written for programmers).
- Mount D.W. *Bioinformatics: Sequence and Genome Analysis.* 2nd ed. Cold Spring Harbor Laboratory Press, 2004.
- Felsenstein J. *Inferring Phylogenies.* Sinauer, 2004 (Units 4).
- Yang Z. *Molecular Evolution: A Statistical Approach.* Oxford University Press, 2014 (distances, likelihood).
- Pevsner J. *Bioinformatics and Functional Genomics.* 3rd ed. Wiley, 2015 (tools and databases).

**Primary papers** (PMIDs saved in `data/expected/entrez_algorithm_papers.json`): Needleman & Wunsch 1970; Smith & Waterman 1981; Gotoh 1982; Altschul et al. 1990; Karlin & Altschul 1990; Henikoff & Henikoff 1992; Saitou & Nei 1987; Fitch & Margoliash 1967; Felsenstein 1985; Nussinov & Jacobson 1980; Zuker & Stiegler 1981; McCaskill 1990; Krogh et al. 1994; Eddy 2011 (HMMER3); Guindon et al. 2010 (PhyML 3.0); Lorenz et al. 2011 (ViennaRNA 2.0).

**Online:** NCBI BLAST help and "The Statistics of Sequence Similarity Scores"; EMBL-EBI Job Dispatcher documentation; HMMER user guide; PhyML manual; ViennaRNA documentation; Rfam and Pfam help. Full list with checked links in `references/`.

---

## 11. Python notebooks

Each unit gets Jupyter notebooks of three types: **course** (`C`, teaches with worked examples), **practice** (`P`, exercises with self-checks) and **quiz** (`Q`, short self-test with a score). How to write them — templates, naming, the quiz checker, the checklist — is in [`../../NOTEBOOK_GUIDE.md`](../../NOTEBOOK_GUIDE.md). This section lists what to build for this course.

**Level.** Semester IV students know C, data structures and OOP but have not had a Python course. U01_C1 is the bridge. After it, each notebook introduces new Python in a "Python note" where it is first used. Course notebooks give the full algorithm and ask students to change inputs and predict results. Practice notebooks give a function scaffold with the loops written and ask for the one to five lines that carry the idea (a recurrence, a probability update, a cost) — the hint names the formula from the lecture.

**Running examples.** Durbin's six globins, the human globin family and the Pfam globin seed (Units 1–3); the HOXA cluster and beta-globin locus (Unit 1); 19 cytochromes c (Unit 4); yeast tRNA-Phe (Unit 5).

**How they fit the week.** The course notebook is Part B of the weekly practical (§5); the practice notebook is homework; the quiz notebook is done before the next unit starts. Quiz notebooks are for self-testing and do not replace the four graded quizzes in §7.

**Dependencies.** Only the root `requirements.txt` (Biopython, NumPy, pandas, Matplotlib, SciPy). ViennaRNA's Python module is **optional**: U05_C2 uses it if installed and otherwise reads the saved RNAfold output in `data/expected/`.

### Notebooks to build

All paths are under `notebooks/U<nn>_<Unit>/`.

| Unit | Course notebook | What the student does in it | With |
|---|---|---|---|
| 1 | `U01_C1_Python_for_Sequence_Analysis` | C → Python bridge: strings, lists, dicts, loops, functions, NumPy tables; read Durbin's globins; percent identity of a given alignment | L1, S1 |
| 1 | `U01_C2_Probabilistic_Models` | Casino Bayes posterior as rolls accumulate; ML vs pseudocount composition of HBA; log-odds of a residue model | L2, S2 |
| 1 | `U01_C3_Markov_Chains_and_CpG_Islands` | Train + and – chains on the HOXA cluster islands; β table; score windows of the beta-globin locus | L3, S3 |
| 2 | `U02_C1_Scoring_Model_and_Log_Odds` | Read BLOSUM62 as log-odds; recover target frequencies; expected score; ungapped score of HBA vs HBB | L4, S4 |
| 2 | `U02_C2_Global_Local_and_Overlap_DP` | NW, SW, overlap and repeated matches on HEAGAWGHEE/PAWHEAE and globins; traceback; check against `PairwiseAligner` | L5, S5 |
| 2 | `U02_C3_Affine_Gaps_Gotoh` | Three-matrix Gotoh; reproduce EMBOSS needle 292.5; effect of open/extend on HBA vs LGB2 | L6–L7, S5 |
| 2 | `U02_C4_Heuristics_and_Linear_Space` | k-tuple diagonals; BLAST neighbourhood words; X-drop; banded DP; Hirschberg with the same score as NW | L8–L9, S6 |
| 2 | `U02_C5_Significance_of_Scores` | Solve λ; bit scores and E-values; shuffle HBA vs LGB2; Gumbel fit; compare with SSEARCH36 and BLAST | L10–L11, S6–S7 |
| 2 | `U02_C6_Deriving_Score_Parameters` | BLOSUM procedure on the Pfam globin seed; compare with BLOSUM62; PAM as a matrix power | L12, S8 |
| 3 | `U03_C1_Scoring_MSA_and_Multidimensional_DP` | SP score and column entropy for Clustal Omega, ClustalW and MUSCLE; exact 3-sequence DP | L13–L14, S9 |
| 3 | `U03_C2_Progressive_Alignment` | Guide tree from pairwise identities; profile–profile merges; compare with Clustal Omega | L15, S9 |
| 3 | `U03_C3_Hidden_Markov_Models` | Casino: simulate, Viterbi, forward, backward, posterior; brute-force check; one Baum–Welch step | L16–L17, S10 |
| 3 | `U03_C4_Profile_HMMs` | Build a profile HMM from the Pfam seed by counting; Viterbi log-odds scores of globins vs controls; compare with HMMER | L18–L19, S10 |
| 4 | `U04_C1_Distances_and_Neighbour_Joining` | p, Poisson, Kimura distances for cytochrome c; NJ step by step; same tree as Biopython | L20–L22, S11 |
| 4 | `U04_C2_Parsimony` | Fitch and Sankoff on one site; exhaustive search over 15 five-taxon trees | L23, S12 |
| 4 | `U04_C3_Bootstrap_and_Tree_Comparison` | Bootstrap NJ; clade support; Robinson–Foulds distance to the PhyML tree; PhyML support values | L24–L25, S12 |
| 5 | `U05_C1_Nussinov_Algorithm` | Fill and trace back; tRNA-Phe vs the 1EHZ cloverleaf; sensitivity and PPV | L26, S13 |
| 5 | `U05_C2_Energy_Models_and_ViennaRNA` | Stacking and loop energies (Turner 2004); a reduced Zuker fold; energy of the reference; compare with RNAfold MFE | L27–L29, S13 |

| Unit | Practice notebook | Focus | Quiz notebook | Focus |
|---|---|---|---|---|
| 1 | `U01_P_Probability_and_Markov_Chains` | Posterior updates; pseudocounts; train a chain and score sequences | `U01_Q_Introduction` | Homology vs similarity, Bayes, likelihood, Markov chains |
| 2 | `U02_P1_Alignment_Algorithms` | Complete the NW, SW and Gotoh recurrences; banded DP; Hirschberg split point | `U02_Q1_Alignment_Algorithms` | Recurrences, boundary conditions, complexity, heuristics |
| 2 | `U02_P2_Scores_and_Significance` | λ for a toy matrix; E-values; shuffles; a BLOSUM entry by hand | `U02_Q2_Scores_and_Significance` | Log-odds, λ, bit score, E-value, BLOSUM/PAM |
| 3 | `U03_P_Multiple_Alignment_and_HMMs` | SP score; profile alignment column score; Viterbi and forward cells; profile HMM emission | `U03_Q_Multiple_Alignment_and_HMMs` | MSA scoring, progressive alignment, HMM algorithms |
| 4 | `U04_P_Phylogenetic_Trees` | Distances, one NJ iteration, Fitch, Sankoff, bootstrap support | `U04_Q_Phylogenetic_Trees` | Tree counts, NJ, parsimony, bootstrap |
| 5 | `U05_P_RNA_Secondary_Structure` | Nussinov cells; base-pair comparison; stacking energy of a helix | `U05_Q_RNA_Secondary_Structure` | Loops, Nussinov, energy model, partition function |

**Count:** 18 course, 6 practice, 6 quiz notebooks, plus 6 practice solutions and 6 quiz keys (42 files).

### Extra data these notebooks need

All in `data/` and listed with provenance in `data/README.md`: the six Durbin globins, the human globin family, controls, the Pfam PF00042 seed, the course search library, HOXA/HBB regions with CpG-island tables, 19 cytochromes c and their Clustal Omega alignment, PhyML outputs, tRNA-Phe sequence, 1EHZ coordinates, the derived cloverleaf, Turner 2004 parameters, and real outputs of EMBOSS, FASTA36, SSEARCH36, BLAST, Clustal Omega, ClustalW, MUSCLE, HMMER, Infernal and RNAfold.

### Build order

1. `builder/algos.py` and `builder/test_algos.py` first; run the tests.
2. `U01_C1`, then try it on a student who has not used Python.
3. For each unit: course notebooks → practice solution → practice student copy → quiz key → quiz student copy (`python builder/build_all.py` generates and executes all of them).
4. Units 1–2 before week 1; Units 3–5 before week 8.

### Progress tracker

| Unit | C | P | P solutions | Q | Q key |
|---|---|---|---|---|---|
| 1 | ☑ ☑ ☑ | ☑ | ☑ | ☑ | ☑ |
| 2 | ☑ ☑ ☑ ☑ ☑ ☑ | ☑ ☑ | ☑ ☑ | ☑ ☑ | ☑ ☑ |
| 3 | ☑ ☑ ☑ ☑ | ☑ | ☑ | ☑ | ☑ |
| 4 | ☑ ☑ ☑ | ☑ | ☑ | ☑ | ☑ |
| 5 | ☑ ☑ | ☑ | ☑ | ☑ | ☑ |
