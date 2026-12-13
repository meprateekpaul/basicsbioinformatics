# CBBI-507: Computational Analysis of Biomolecules

**B.Tech. Bioinformatics · Semester IV · 4 credits (L-T-P 2-0-2; the syllabus PDF prints 4(2-0-4))**
*Academic inspiration: Department of Computational Biology & Bioinformatics, JIBB (formerly JSBB), [SHUATS](https://shuats.edu.in/)*

How sequence-analysis programs compute what they print. In Semester II you used BLAST, Clustal and tree servers; here you write the algorithms behind them in Python — dynamic-programming alignment, score statistics, hidden Markov models, progressive and profile-HMM alignment, distance and parsimony trees, RNA folding — and check every number against the real tool on the same molecules.

## Units

| Unit | Topic | Lectures | Notebooks |
|---|---|---|---|
| 1 | Introduction: similarity, homology, probabilistic models, Markov chains | L1–L3 | [U01](notebooks/U01_Introduction/) |
| 2 | Pairwise alignment: scoring, DP, affine gaps, BLAST/FASTA heuristics, linear space, significance, deriving matrices | L4–L12 | [U02](notebooks/U02_Pairwise_Alignment/) |
| 3 | Multiple alignment: SP scores, multidimensional DP, progressive alignment, HMMs, profile HMMs | L13–L19 | [U03](notebooks/U03_Multiple_Alignment/) |
| 4 | Phylogenetic trees: distances, UPGMA, neighbour joining, parsimony, bootstrap, ML trees | L20–L25 | [U04](notebooks/U04_Phylogenetic_Trees/) |
| 5 | RNA secondary structure: Nussinov, energy minimisation, partition function, covariance models | L26–L30 | [U05](notebooks/U05_RNA_Structure/) |

## Three molecules, all semester

- **Globins** — Durbin's six (HBA_HUMAN, HBB_HUMAN, MYG_PHYMC, GLB5_PETMA, LGB2_LUPLU, GLB1_GLYDI), the nine human globins and the Pfam PF00042 seed: scoring, alignment, significance, MSA, profile HMMs.
- **Cytochrome c** — human *CYCS* mRNA (GenBank, ORFs) and 19 orthologues from animals to *Euglena*: trees.
- **Yeast tRNA-Phe** (PDB 1EHZ) — RNA folding, checked against the crystal structure.

## Where things are

| Folder | Contents |
|---|---|
| [SYLLABUS.md](SYLLABUS.md) | Official syllabus text, learning outcomes, topic-to-lecture map |
| [COURSE_PLAN.md](COURSE_PLAN.md) | Full plan: lectures, practicals, schedule, assessment, design decisions |
| [FOUR_MONTH_ROADMAP.md](FOUR_MONTH_ROADMAP.md) | Week-by-week study guide |
| [lectures/](lectures/) · [slides/](slides/) | 30 lecture notes; one Marp slide deck per lecture |
| [practicals/](practicals/) | S01–S15: one tutorial notebook per session (`Sxx_Tutorial.ipynb`) and its solutions copy |
| [notebooks/](notebooks/) | 18 course, 6 practice, 6 quiz notebooks; `solutions/` holds solutions and keys |
| [assessments/](assessments/) | Quizzes, question bank, assignment, mini-project, exams |
| [references/](references/) | Reading list, tool links, cheat sheets |
| [data/](data/) | Sequences, alignments, structures and saved tool outputs ([provenance](data/README.md)) |
| [builder/](builder/) | Tested algorithm implementations and the scripts that generate notebooks, slides and the portal |

## Running the notebooks

Install the repository's `requirements.txt` (Biopython, NumPy, pandas, Matplotlib, SciPy), open a notebook from inside this folder, and run all cells. Notebooks find `data/` by walking up from the working directory and write figures to `outputs/` (not committed). Nothing needs the internet: every tool output used is saved in `data/expected/`. ViennaRNA's Python module is optional (U05_C2 uses it if present).

To rebuild and re-check all notebooks and tutorials: `python builder/build_all.py` (from this folder). Slides: `python builder/build_slides.py`; portal data: `python builder/build_web.py`; open `index.html` in a browser for the portal. To re-run the algorithm tests: `python -m pytest builder/test_algos.py`.

## Core text

Durbin R., Eddy S.R., Krogh A., Mitchison G. *Biological Sequence Analysis.* Cambridge University Press, 1998. Lecture numbers follow its chapters 1–8 and 10.
