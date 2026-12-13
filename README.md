# Basics of Bioinformatics (CBBI Curricula)

[![SHUATS Inspired](https://img.shields.io/badge/Academic%20Inspiration-SHUATS%20B.Tech.%20Bioinformatics-7c3aed.svg)](https://shuats.edu.in/)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Python: 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Notebooks: 193](https://img.shields.io/badge/Jupyter%20Notebooks-193-cyan.svg)](courses/)
[![Slides: 30 Decks / 240 Slides](https://img.shields.io/badge/Interactive%20Slides-30%20Decks%20(240%20Slides)-violet.svg)](https://meprateekpaul.github.io/conceptsbio.html#lectures)

Course materials for the B.Tech. Bioinformatics CBBI courses: one folder per course, built course by course. CBBI-501, CBBI-504 and CBBI-507 are complete; the others are at the plan stage.

---

## Academic Framework & Institutional Provenance

This multi-course curriculum repository is inspired by and adapted from the official undergraduate **Bachelor of Technology (B.Tech.) in Bioinformatics** degree outline of the:

> **Department of Computational Biology & Bioinformatics**  
> Jacob Institute of Biotechnology & Bioengineering (JIBB, formerly JSBB)  
> **[Sam Higginbottom University of Agriculture, Technology and Sciences (SHUATS)](https://shuats.edu.in/)**  
> *(Formerly Allahabad Agricultural Institute / SHIATS)*  
> Prayagraj (Allahabad), Uttar Pradesh, India.

Official syllabus source specifications are documented in [SYLLABUS.md](SYLLABUS.md).

---

## Getting started

```bash
conda env create -f environment.yml      # or: pip install -r requirements.txt
conda activate basicsbioinformatics
jupyter lab                              # open courses/<course>/notebooks/ or practicals/
```

Tutorials (practical sessions) are explained notebooks (`practicals/Sxx_*/Sxx_Tutorial.ipynb`, with a solutions notebook beside each). Each course folder also has an `index.html` that can be opened locally. Layout rules for notebooks are in [NOTEBOOK_GUIDE.md](NOTEBOOK_GUIDE.md); the audit of this repository is in [REPO_AUDIT.md](REPO_AUDIT.md).

---

## Curricula Directory (Folderwise Course Structure)

Every course has its own folder. CBBI-501, CBBI-504 and CBBI-507 are fully built; the other folders currently hold a course plan and README:

| Semester | Code | Folder / Course Title | Credits | Status | Highlights |
|:---:|:---:|:---|:---:|:---:|:---|
| **Sem II** | `CBBI-501` | [**Concepts_of_Bioinformatics/**](courses/Concepts_of_Bioinformatics/)<br>• [30 Theory Notes](courses/Concepts_of_Bioinformatics/lectures/)<br>• [30 Slide Decks](courses/Concepts_of_Bioinformatics/slides/)<br>• [59 Notebooks](courses/Concepts_of_Bioinformatics/notebooks/)<br>• [15 Practicals](courses/Concepts_of_Bioinformatics/practicals/)<br>• [Interactive Portal](https://meprateekpaul.github.io/conceptsbio.html) | **3 (2-0-1)** | **Complete** | **30 Lectures**, **15 Practicals**, **59 Jupyter Notebooks**, **25 Assessment Suites**, **240 Interactive In-Browser Slides & Notes**, Capstone Mini-Project, and Central *HBB* Thread. |
| **Sem III** | `CBBI-504` | [**Basics_of_Genomics_and_Proteomics/**](courses/Basics_of_Genomics_and_Proteomics/)<br>• [30 Theory Notes](courses/Basics_of_Genomics_and_Proteomics/lectures/)<br>• [30 Slide Decks](courses/Basics_of_Genomics_and_Proteomics/slides/)<br>• [15 Tutorial Notebooks](courses/Basics_of_Genomics_and_Proteomics/practicals/)<br>• [32 C/P/Q Notebooks](courses/Basics_of_Genomics_and_Proteomics/notebooks/) | **3 (2-0-1)** | **Complete** | Genome organisation, gene finding (GLIMMER, Prodigal) on lambda and *E. coli*, gene function by BLAST, domains and GO, comparative genomics (K-12 vs O157:H7), 2D-PAGE and mass-spectrometry exercises, and expression profiling with limma. Assessments, data and a local portal (`index.html`) are included. |
| **Sem IV** | `CBBI-507` | [**Computational_Analysis_of_Biomolecules/**](courses/Computational_Analysis_of_Biomolecules/)<br>• [30 Theory Notes](courses/Computational_Analysis_of_Biomolecules/lectures/)<br>• [30 Slide Decks](courses/Computational_Analysis_of_Biomolecules/slides/)<br>• [15 Tutorial Notebooks](courses/Computational_Analysis_of_Biomolecules/practicals/)<br>• [42 C/P/Q Notebooks](courses/Computational_Analysis_of_Biomolecules/notebooks/) | **4 (2-0-2)** | **Complete** | Pairwise alignment algorithms and statistics, substitution scores from data, multiple alignment, Markov chains and profile HMMs, distance and parsimony trees, bootstrap, and RNA secondary structure, implemented in Python and checked against EMBOSS, HMMER, PhyML and RNAfold. Assessments, data and a local portal are included. |
| **Sem IV** | `CBBI-510` | [**Immunoinformatics/**](courses/Immunoinformatics/) | **3 (2-0-1)** | **Planned** | Immune system and MHC/antigen presentation, HLA supertypes, immunological databases (IMGT, IPD, SYFPEITHI, Bcipep), and peptide–MHC binding and epitope prediction. |
| **Sem V** | `CBBI-508` | [**Biological_Databases/**](courses/Biological_Databases/) | **4 (2-0-2)** | **Planned** | Types of biological databases, protein databases, GenBank divisions, NCBI resources, and similarity searching with BLAST, FASTA and Smith–Waterman. |
| **Sem V** | `CBBI-602` | [**Molecular_Structure_Prediction/**](courses/Molecular_Structure_Prediction/) | **4 (2-0-2)** | **Planned** | Quantum mechanics, ab initio/DFT, empirical force fields, energy minimization, Molecular Dynamics (MD), and Monte Carlo simulations. |
| **Sem V** | `CBBI-604` | [**Phyloinformatics/**](courses/Phyloinformatics/) | **4 (2-1-1)** | **Planned** | Sequence evolution and distances, distance (UPGMA, NJ, ME) and character (MP, ML) tree building, phyloinformatics tools, and tree testing (bootstrap, interior-branch test). |
| **Sem VI** | `CBBI-615` | [**Next_Generation_Sequencing/**](courses/Next_Generation_Sequencing/) | **4 (2-0-2)** | **Planned** | No official syllabus text; proposed outline: FASTQ QC, read alignment, variant calling, RNA-seq differential expression. |
| **Sem VI** | `CBBI-616` | [**Machine_Learning_in_Bioinformatics/**](courses/Machine_Learning_in_Bioinformatics/) | **3 (3-0-0)** | **Planned** | No official syllabus text; proposed outline: supervised/unsupervised learning, random forests, SVMs, neural networks and protein language models. |
| **Sem VII** | `CBBI-611` | [**Metabolic_Network_Analysis/**](courses/Metabolic_Network_Analysis/) | **4 (2-0-2)** | **Planned** | Metabolic network reconstruction, graph representation, centrality, modularity and decomposition, elementary flux modes and extreme pathways. |
| **Sem VII** | `CBBI-612` | [**Clinical_Bioinformatics/**](courses/Clinical_Bioinformatics/) | **4 (2-0-2)** | **Planned** | In silico gene discovery, HapMap and tag SNPs, clinical microarrays, evaluation of variants of unknown significance, and clinical web resources. |
| **Sem VII** | `CBBI-614` | [**Computational_Drug_Designing/**](courses/Computational_Drug_Designing/) | **4 (2-0-2)** | **Planned** | Drug–receptor basics and ADMET, structure- and ligand-based design, QSAR, pharmacophore modelling, and molecular docking. |

CBBI-511 (Python for Bioinformatics, Sem V) and CBBI-617 (Biological Data Analysis using 'R', Sem VII) are in the B.Tech. outline but have no official syllabus text and no folder yet.

---

## Pedagogical Philosophy & Quality Standards

1. **Biological Reality Over Toy Examples:** All algorithms and code exercises run on real macromolecular targets (human $\beta$-globin *HBB*, sickle-cell variant HbS, insulin *INS*, tumor suppressor *TP53*, bacteriophage $\Phi\text{X174}$, polyomaviruses SV40/BKV).
2. **Offline First:** Notebooks that query web services (Entrez, UniProt, RCSB PDB) fall back to files in the course's `data/` folder when offline.
3. **Automated Verification:** All Jupyter notebooks adhere to [NOTEBOOK_GUIDE.md](NOTEBOOK_GUIDE.md) and feature unit self-check assertions (`assert`) with cryptographic SHA-256 quiz scoring.
4. **Interactive In-Browser Learning:** The course portal includes full presentation slide carousels (240 slides) with keyboard navigation and instant markdown study notes reader.

---

## Web Course Portals

- **Concepts of Bioinformatics (CBBI-501) Web Portal:**  
  [https://meprateekpaul.github.io/conceptsbio.html](https://meprateekpaul.github.io/conceptsbio.html)
- **Master Course Catalog:**  
  [https://meprateekpaul.github.io/courses.html](https://meprateekpaul.github.io/courses.html)
- **Programming for Computational Biology (PCB-101):**  
  [https://meprateekpaul.github.io/programmingcb.html](https://meprateekpaul.github.io/programmingcb.html)
- **Practical Cheminformatics & CADD (CHEM-501):**  
  [https://meprateekpaul.github.io/cheminformatics.html](https://meprateekpaul.github.io/cheminformatics.html)

---

## License

Distributed under the **MIT License**. Created and maintained by [Prateek Paul](https://meprateekpaul.github.io/).
