# CBBI-504: Basics of Genomics & Proteomics

**B.Tech. Bioinformatics · Semester III · 3 credits (L-T-P 2-0-1)**  
*Department of Computational Biology & Bioinformatics, JIBB (formerly JSBB), [SHUATS](https://shuats.edu.in/)*

How genomes are organised, how genes are found and given functions, how proteins are separated and identified by mass
spectrometry, and how gene expression is measured. One thread runs through the semester: the laboratory strain
*Escherichia coli* K-12 and its pathogenic relative O157:H7 Sakai, with phage lambda for quick first runs and the human
genes *HBB* and *TP53* for exons and introns.

Course portal: open [`index.html`](index.html) in a browser.

## Teaching order
Units are numbered as in the syllabus, but taught in this order:

| Weeks | Unit | Topic |
|---|---|---|
| 1–4 | Unit 1 | Organization and structure of genomes (L01–L07) |
| 4–9 | Unit 3 | Genome annotation and gene function (L15–L24) |
| 9–12 | Unit 2 | The proteome and tools of proteomics (L08–L14) |
| 13–15 | Unit 4 | Global expression profiling (L25–L30) |

Week by week: [`FOUR_MONTH_ROADMAP.md`](FOUR_MONTH_ROADMAP.md). Official syllabus and learning outcomes: [`SYLLABUS.md`](SYLLABUS.md).
Design decisions: [`COURSE_PLAN.md`](COURSE_PLAN.md).

## What is in this folder

| Folder | Content |
|---|---|
| `lectures/U01_…`–`U04_…` | 30 lecture notes (slide outline, technical notes, worked example, in-class checks) |
| `slides/` | 30 Marp slide decks generated from the lecture outlines |
| `practicals/S01_…`–`S15_…` | one tutorial notebook per practical session (`Sxx_Tutorial.ipynb`) with a solutions copy |
| `notebooks/U01_…`–`U04_…` | 12 course (C), 5 practice (P) and 5 quiz (Q) notebooks; solutions and keys in `solutions/` |
| `data/` | genomes, feature tables, saved real tool outputs, GEO tables; provenance in `data/README.md` |
| `assessments/` | quizzes, question banks, Assignment 1 contigs, mini-project, exams |
| `references/` | reading list, tool links, five cheat sheets |
| `builder/` | scripts that generate and test the notebooks and slides |

## Running the notebooks
Use the repository conda environment (Python 3.11, Biopython, pandas, matplotlib, scipy):
```
conda activate basicsbioinformatics
jupyter lab
```
Every notebook reads saved data from `data/` and runs offline in under two minutes. Figures and tables you save go to
`outputs/` (ignored by git). On Google Colab, upload the course folder or clone the repository; the setup cell installs Biopython.

## Practical sessions
Practicals use command-line tools (EMBOSS, GLIMMER3, Prodigal, BLAST+, Clustal Omega) and web servers (NCBI, KEGG, QuickGO,
InterPro, Expasy, Mascot, GEO2R). Each tutorial notebook walks through the commands, then analyses the saved real output
in `data/expected/`, so a failed installation never blocks the session.

## Rebuilding
```
python builder/build_all.py        # generate and run all C/P/Q notebooks
python builder/practicals.py       # generate and run the 15 tutorial notebooks
python builder/build_slides.py     # Marp decks from the lecture outlines
python builder/build_web.py        # portal data in js/
python data/build_data.py          # re-download data and re-run the tools (see data/README.md)
```
