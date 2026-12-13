# CBBI-507: Computational Analysis of Biomolecules — Syllabus

**Programme:** B.Tech. Bioinformatics, Semester IV (outline w.e.f. July 2017)
**Credits:** 4 — L-T-P 2-0-2 in the B.Tech. outline; the syllabus PDF prints credit hours 4(2-0-4)
**Academic inspiration:** Department of Computational Biology & Bioinformatics, JIBB (formerly JSBB), [SHUATS](https://shuats.edu.in/), Prayagraj

The two sections below marked *official* reproduce the university text as printed (spelling and punctuation kept). Everything after them is added by this course folder.

---

## Theory (official)

- **Introduction:** Sequence similarity, homology, and alignment, Probabilities and probabilistic models
- **Pairwise alignment:** Introduction: The scoring model, Alignment algorithms, Dynamic programming with more complex models, Heuristic alignment algorithms, Linear space alignments, Significance of scores, Deriving score parameters from alignment data
- **Multiple sequence alignment methods:** What a multiple alignment means,Scoring a multiple alignment, Multidimensional dynamic programming, Progressive alignment methods, Multiple alignment by profile HMM training
- **Building Phylogenetic trees:** The tree of life, Background on trees, Making a tree from pairwise distances, Parsimony, Assessing the trees: the bootstrap, Simultaneous alignment and phylogeny
- **RNA structure analysis:** secondary structure prediction

## Practicals (official)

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

## Learning outcomes (added by this course)

By the end of the course a student can:

| LO | Outcome |
|---|---|
| LO1 | Distinguish similarity, identity and homology, and use probability, likelihood, Bayes' theorem and Markov chains to build and compare simple probabilistic models of sequences. |
| LO2 | Write the recurrences for global, local, overlap and affine-gap pairwise alignment, fill the matrices by hand for short sequences, implement them, and explain banded, linear-space and seed-and-extend (BLAST, FASTA) speed-ups and what each gives up. |
| LO3 | Explain substitution scores as log-odds ratios, derive a substitution matrix from aligned data, and judge the significance of an alignment score with Karlin–Altschul statistics (λ, K, bit score, E-value) and with shuffled-sequence distributions. |
| LO4 | Score a multiple alignment (sum-of-pairs, entropy), explain why exact multidimensional DP does not scale, carry out progressive alignment, and use hidden Markov models (Viterbi, forward, backward, posterior decoding, Baum–Welch) and profile HMMs to align and search sequences. |
| LO5 | Build phylogenetic trees from distances (UPGMA, neighbour joining) and from characters (Fitch and Sankoff parsimony), assess them with the bootstrap, and read a maximum-likelihood tree produced by PhyML. |
| LO6 | Predict RNA secondary structure with the Nussinov algorithm and with a nearest-neighbour energy model, compare predictions with a reference structure (sensitivity, PPV), and explain comparative (covariation, SCFG) evidence. |
| LO7 | Retrieve sequences and literature from NCBI, Entrez and UniProtKB, and run BLAST, FASTA/SSEARCH, EMBOSS, Clustal Omega/MUSCLE/ClustalW, HMMER, PhyML and RNAfold with stated versions and parameters, relating every number in their output to the algorithm behind it. |

## Mapping of syllabus topics to lectures

| Syllabus topic | Lectures |
|---|---|
| Sequence similarity, homology, and alignment | L1 |
| Probabilities and probabilistic models | L2, L3 |
| The scoring model | L4 |
| Alignment algorithms | L5 |
| Dynamic programming with more complex models | L6, L7 |
| Heuristic alignment algorithms | L8 |
| Linear space alignments | L9 |
| Significance of scores | L10, L11 |
| Deriving score parameters from alignment data | L12 |
| What a multiple alignment means; scoring a multiple alignment | L13 |
| Multidimensional dynamic programming | L14 |
| Progressive alignment methods | L15 |
| Multiple alignment by profile HMM training | L16–L19 (HMM background in L16–L17) |
| The tree of life; background on trees | L20 |
| Making a tree from pairwise distances | L21, L22 |
| Parsimony | L23 |
| Assessing the trees: the bootstrap | L24 |
| Simultaneous alignment and phylogeny | L25 |
| RNA secondary structure prediction | L26–L29 (L30 synthesis) |

## Mapping of syllabus practicals to sessions

| Syllabus practical | Session | Tool used in 2026 |
|---|---|---|
| 1, 2 NCBI site; Entrez literature | S01 | NCBI website, PubMed, E-utilities |
| 3 GenBank formats | S02 | NCBI Nucleotide (NM_018947) |
| 8 ORF finder | S03 | NCBI ORFfinder; EMBOSS getorf |
| 4 UniProtKB formats | S04 | UniProtKB (P69905) |
| 5 BLASTp | S06 | NCBI BLASTp against Swiss-Prot |
| 6 FASTA program | S07 | FASTA/SSEARCH at EMBL-EBI; FASTA36 locally |
| 7 ClustalW2 | S09 | Clustal Omega and MUSCLE (EBI); ClustalW 2.1 once |
| 9 PhyML server | S12 | PhyML 3.3 (ATGC server or local) |
| 10 GeneBee server | S13 | ViennaRNA RNAfold WebServer (GeneBee no longer runs) |

Sessions S05, S08, S10 and S11 are algorithm practicals added by this course (see [COURSE_PLAN.md](COURSE_PLAN.md) §5).
