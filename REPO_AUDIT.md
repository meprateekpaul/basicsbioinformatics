# Repository Audit — basicsbioinformatics

**Date:** 2026-12-10
**Branch audited:** `courses/cbbi-504-507` at `8bba462` (main + one local fix commit), plus the working-tree edits listed in section 7.
**Scope:** repo-wide structure and claims, syllabus fidelity of every course folder, a deep check of `Concepts_of_Bioinformatics/`, hygiene, and the separate copy in `../btech/Concepts_of_Bioinformatics`. `Basics_of_Genomics_and_Proteomics/` and `Computational_Analysis_of_Biomolecules/` were read but not edited (other work in progress there).

Scratch files, executed notebook copies and helper scripts are in `_work/audit/` (git-ignored); see section 9.

---

## 1. Summary

Commit `8bba462` replaced the cytoglobin sequence in `data/alignments/globin_family.aln` and, through `build_data.py`'s `content.strip()`, dropped the consensus line of the last alignment block. As a result, four notebooks at HEAD fail on a fresh kernel (U06_C1, U06_P solutions, U07_C1, U07_P solutions) and the U07_P student notebook fails inside its first TODO cell. After the fixes in section 7, all 59 notebooks behave as intended (48 run clean, 11 student practice notebooks stop at the first check after a TODO), including with the network blocked. The larger problems are in the data: several files are hand-built or partly synthetic while being labelled as NCBI records (`hbb_human.gb` is 626 bp but `NM_000518.5` is 628 bp; `tp53_human_mrna.fasta` and `phix174.fasta` are not the sequences their accessions name; the saved BLAST tables are not real outputs), and "626 bp" for `NM_000518.5` is repeated in about 70 places across lectures, slides, practicals and notebooks. On the repo side, the root README presents course content that is not in the official syllabus for several plan-only courses and calls CBBI-501 "100% complete & verified"; the plan-only folders were corrected, the root README needs the edits in section 8.

| # | Severity | Location | Finding | Status |
|---|---|---|---|---|
| 1 | High | `Concepts_of_Bioinformatics/data/alignments/globin_family.aln`, `data/build_data.py` | Last Clustal block had no consensus line, so Biopython's Clustal parser raised `IndexError`; U06_C1, U06_P solutions, U07_C1, U07_P solutions failed, and U07_P failed inside instructor-provided code. Cause: `build_data.py` writes `content.strip()`, which removes an all-space consensus line. | Fixed |
| 2 | High | U06_P (student + solutions), `builder/unit06.py` | Check cell still asserted 150 alignment columns; the alignment is 190 columns since CYGB became the real 190-aa sequence. Text also said CYGB is 167 aa. | Fixed (190 / 190 aa) |
| 3 | High | `data/genbank/hbb_human.gb`, ~70 places in lectures, slides, practicals, notebooks, `js/*.js` | `NM_000518.5` is 628 bp at NCBI (checked 2026-12-10); the course says 626 bp throughout, and the local GenBank file is a hand-built 626-bp record (exon 3 `366..626`, polyA signal `600..605`; NCBI: `366..628`, `602..607`). Derived numbers (3' UTR 132 bp, exon 3 261 bp, EMBL `SQ` base counts) follow from 626. `V00497.1` is 626 bp, so one option is to relabel; the other is to switch everything to 628. Also inconsistent base counts: L09 gives `141 A; 173 C; 160 G; 152 T`, S04 answer key gives `141 A; 216 C; 155 G; 114 T`. | Needs decision |
| 4 | High | `data/sequences/tp53_human_mrna.fasta` | Labelled `NM_000546.6` but is 1,421 bp (NCBI: 2,512 bp) and does not match the NCBI sequence (506 mismatches over 1,416 aligned bases). `genbank/tp53_human.gb` is the real record. | Needs decision (README now says so) |
| 5 | High | `data/genomes/phix174.fasta` | Labelled `NC_001422.1` "complete genome" but holds 1,150 bp stitched from 9 pieces of the genome with 8 mismatches; NCBI genome is 5,386 bp. `phix174.gb` is the real record. | Needs decision (README now says so) |
| 6 | High | `data/genbank/hbb_human.gb`, `build_data.py` | Sickle-cell `misc_feature` was at `57..59` (the His codon); the Glu codon GAG mutated in HbS is `69..71`. | Fixed |
| 7 | Medium | U02_Q quiz (student, key), `builder/unit02.py` | q3 (`HBB OR INS AND human`) was keyed to (b) `HBB OR (INS AND human)`; NCBI and the course's own L04/S03 teach left-to-right evaluation, i.e. (a). Option (c) said the same thing as (a). | Fixed: key (a), option (c) replaced by a distractor |
| 8 | Medium | `data/expected/blast_*.tsv`, `entrez_hbb_search.json` | Saved "server outputs" are written for teaching, not real outputs. Example: HBB vs HBD is given as 95.24 % identity with 7 mismatches; the sequences differ at 10 of 147 positions (93.2 %). `entrez_hbb_search.json` gives length 626. | Needs decision (README now says so) |
| 9 | Medium | `data/alignments/globin_family.aln` | Header says `CLUSTAL O(1.2.4)` but MB, NGB and CYGB rows have no internal gaps; they are stacked, not aligned, so conservation and distance results in U06/U07 that involve them are not meaningful. Regenerate with Clustal Omega or MUSCLE. | Needs decision |
| 10 | Medium | `data/sequences/hbb_human_mrna.fasta`, `hbb_human_cds.fasta`, `hbb_human.gb`; `ins_human_mrna.fasta` | One-base differences from NCBI: HBB position 59 C (NCBI T, silent, His codon 3); INS position 414 C (NCBI A). | Open (left because answer keys quote exact counts; fix together with #3) |
| 11 | Medium | `data/README.md` | Wrong or missing provenance: HBB mRNA "626 bp" (file is 628), INS mRNA "469 bp" (465), protein called "mature" at 147 aa (147 includes Met; mature is 146), 1A3N "2.0 Å" (1.80 Å), 2HBS "fiber polymer structure" (crystal structure, 2.05 Å), phiX174 FASTA "5386 bp" (1,150); 12 files not listed; no sources. | Fixed |
| 12 | Medium | Quiz notebooks (all 11), `NOTEBOOK_GUIDE.md` §7 | Salt is the notebook ID only, so identical answers give identical hashes: in U02_Q, q1/q5/q8/q9/q10 share one hash. One correct answer reveals the others. Also answer positions are skewed: U10_Q is all (b), U07_Q 9 of 10 (b). Only U01_Q has a "compute it" question; the guide asks for 2–3 per quiz. | Needs decision |
| 13 | Medium | Root `README.md` | Status "100% COMPLETE & VERIFIED"; "Every course is organized into its own dedicated folder containing complete theory lecture notes, laboratory practical sheets, interactive Jupyter notebooks…" (true only for CBBI-501); highlights for 508, 510, 604, 611, 612, 615, 616 not from the syllabus; titles differ from official ones. | Needs root edit (section 8) |
| 14 | Medium | Plan-only folders (9) | Overviews described non-syllabus content (508: SQL/Neo4j/REST; 612: ACMG/AMP, CPIC, EHR; 604: Bayesian MCMC, BEAST, molecular clocks; 611: FBA/COBRApy; 510: reverse vaccinology). Titles added words not in the outline ("& Pharmacoinformatics" on CBBI-614 although Pharmacoinformatics is CBBI-609). CBBI-615/616 presented invented outlines without saying no syllabus exists. | Fixed |
| 15 | Medium | `Concepts_of_Bioinformatics/AUDIT_REPORT.md` | Claims "100% unconditionally certified as publication-ready" (2026-11-15); this audit found failing notebooks, a wrong quiz key and mislabelled data. | Needs decision (remove or mark superseded) |
| 16 | Medium | `builder/build_web_lectures.py`, `builder/build_web_assets.py` | Builders write outside the course folder: to `../../meprateekpaul.github.io/js/…` and to a hard-coded `basicsbioinformatics/Concepts_of_Bioinformatics/js/…`. Running them from another clone writes into other repos. | Needs decision |
| 17 | Low | Three solution notebooks (U02_P, U03_P, U08_P) | Committed stderr contained `/Users/<username>/miniconda3/...` absolute paths (username). | Fixed |
| 18 | Low | `hbb_human.gb` | LOCUS line misaligned by one column, so Biopython warned "malformed locus line" in every notebook that parses it. | Fixed |
| 19 | Low | `L30_Synteny_and_Comparative_Genomics.md` (+ `js/lectures_data.js`) | "nucleotide coordinate 70 of the HBB coding sequence": 70 is the mRNA coordinate; in the CDS it is c.20A>T. | Fixed |
| 20 | Low | Institute naming | Mixed `JSBB`, `JIBB (formerly JSBB)` and "Jacob Institute … (JSBB)". Plan-only folders now use `JIBB (formerly JSBB)`, matching CBBI-501/504/507. Root README line 18 still says "(JSBB)". | Fixed in folders; root edit in section 8 |
| 21 | Low | External links | `https://www.repeatmasker.org/cgi-bin/WEBRepeatMasker` returns 404 (site root works). NPS@ GOR4 page returned 503 at check time. | Open |
| 22 | Low | U02_C1 offline | With the network blocked, U02_C1 still passes but takes 61 s (Entrez retries before falling back). | Open |
| 23 | Low | `Basics_of_Genomics_and_Proteomics/COURSE_PLAN.md` §11 | Notebook names `U1_C1_…`, `U3_C2_…` do not follow `NOTEBOOK_GUIDE.md` (`U01_…`). Not edited (other agent's folder). | Open (for that agent) |
| 24 | Low | Committed solution outputs | Re-executed outputs of U02_P, U03_P, U06_P, U07_P solutions and U02_Q key now show Python 3.13 (my first run env) while the rest show 3.11. Cosmetic. | Open |
| 25 | Low | `Computational_Analysis_of_Biomolecules/COURSE_PLAN.md` | Relative link `SYLLABUS.md` is broken (no such file in that folder). Not edited (other agent's folder). | Open (for that agent) |

---

## 2. Notebook execution results

Method: each notebook was copied with `data/` into `_work/audit/<run>/CoB/` and executed with `nbclient` on a fresh `python3` kernel, working directory set to the notebook's folder so the `ROOT` search finds `CoB/data`. Committed notebooks were not executed in place. "Before" is HEAD `8bba462`; "After" is the working tree after the fixes in section 7, run in the `basicsbioinformatics` conda env (Python 3.11.18, Biopython 1.88). Runtimes are wall-clock with six notebooks in parallel; the first batch includes kernel and matplotlib start-up.

**Counts.** Before: 44 pass, 10 stop at the first check after a TODO as intended, 5 fail (U06_C1, U06_P solutions, U07_C1, U07_P solutions, and the U07_P student notebook, which fails inside provided code in its first TODO cell). After: 48 pass, 11 stop at the first TODO check as intended, 0 fail. All 22 solution and key notebooks pass every assert. With the network blocked (proxy to a closed port), the 7 notebooks that use Entrez or web access also pass.

Student copies: all 37 committed with outputs cleared and no execution counts; every TODO cell contains `...` stubs; no `check("qN", "<answer>")` calls with filled answers. Quiz keys: for all 11 quizzes the `KEY` dict in the student notebook equals SHA-256(`SALT` + answer)[:12] recomputed from the `answers` dict in the `_Key` notebook, and each key notebook scores 10/10. All MCQ keys were read against the questions; only U02 q3 was wrong (finding 7).

Builder consistency: regenerating all 59 notebooks with `builder/unit01–11.py` into `_work/audit/bld/` gave identical cell sources to the committed notebooks except U06_P (CYGB "167 aa" in committed vs "190 aa" in builder), now fixed. `data/build_data.py` run in `_work/audit/bd/` reproduces every file it writes byte-for-byte (after the `strip` fix).

| Notebook | Type | Before fixes (HEAD 8bba462) | After fixes | Runtime (s) | Note |
|---|---|---|---|---:|---|
| U01_C1_Sequences_as_Text | C | Pass | Pass | 26.1 |  |
| U01_P_Sequences_as_Text | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 26.0 | AssertionError: ins_len must be an integer |
| U01_Q_Bioinformatics_and_Internet | Q | Pass | Pass | 16.7 |  |
| U01_P_Sequences_as_Text_Solutions | Solutions | Pass | Pass | 26.0 |  |
| U01_Q_Bioinformatics_and_Internet_Key | Key | Pass | Pass | 16.6 |  |
| U02_C1_Entrez_Search_from_Python | C | Pass | Pass | 31.0 |  |
| U02_P_Entrez_Search | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 0.9 | AssertionError: Expected 4 items, got 0 |
| U02_Q_Information_Retrieval | Q | Pass | Pass | 0.9 |  |
| U02_P_Entrez_Search_Solutions | Solutions | Pass | Pass | 8.4 |  |
| U02_Q_Information_Retrieval_Key | Key | Pass | Pass | 0.8 |  |
| U03_C1_Inside_a_Sequence_Record | C | Pass | Pass | 7.6 |  |
| U03_P_NCBI_Data_Model | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.4 | AssertionError: Expected NM_000518.5, got Ellipsis |
| U03_Q_NCBI_Data_Model | Q | Pass | Pass | 1.2 |  |
| U03_P_NCBI_Data_Model_Solutions | Solutions | Pass | Pass | 1.4 |  |
| U03_Q_NCBI_Data_Model_Key | Key | Pass | Pass | 1.2 |  |
| U04_C1_GenBank_Flat_File | C | Pass | Pass | 1.3 |  |
| U04_C2_Formats_and_Conversion | C | Pass | Pass | 1.0 |  |
| U04_P_GenBank_and_Formats | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.1 | AssertionError: Expected 60, got Ellipsis |
| U04_Q_GenBank_Database | Q | Pass | Pass | 1.0 |  |
| U04_P_GenBank_and_Formats_Solutions | Solutions | Pass | Pass | 1.2 |  |
| U04_Q_GenBank_Database_Key | Key | Pass | Pass | 1.0 |  |
| U05_C1_Dot_Plots_and_Global_Alignment | C | Pass | Pass | 3.3 |  |
| U05_C2_Local_Alignment_and_Scoring | C | Pass | Pass | 1.0 |  |
| U05_C3_Reading_BLAST_Results | C | Pass | Pass | 1.7 |  |
| U05_P_Sequence_Alignment | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 0.8 | AssertionError: Expected -12, got Ellipsis |
| U05_Q_Sequence_Alignment | Q | Pass | Pass | 0.8 |  |
| U05_P_Sequence_Alignment_Solutions | Solutions | Pass | Pass | 2.5 |  |
| U05_Q_Sequence_Alignment_Key | Key | Pass | Pass | 1.3 |  |
| U06_C1_Multiple_Alignment_and_Conservation | C | **Error** | Pass | 2.7 | IndexError: string index out of range |
| U06_P_Multiple_Alignment | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.9 | AssertionError: Expected 7 globin sequences, got Ellipsis |
| U06_Q_Multiple_Alignment | Q | Pass | Pass | 1.4 |  |
| U06_P_Multiple_Alignment_Solutions | Solutions | **Error** | Pass | 1.6 | IndexError: string index out of range |
| U06_Q_Multiple_Alignment_Key | Key | Pass | Pass | 1.1 |  |
| U07_C1_Distances_and_Trees | C | **Error** | Pass | 1.8 | IndexError: string index out of range |
| U07_P_Phylogenetic_Trees | P | **Error** (IndexError from the provided AlignIO.read line inside the first TODO cell, same cause as U06/U07) | Stops at first check after TODO (expected) | 1.2 | AttributeError: 'ellipsis' object has no attribute 'names' |
| U07_Q_Phylogenetic_Analysis | Q | Pass | Pass | 1.2 |  |
| U07_P_Phylogenetic_Trees_Solutions | Solutions | **Error** | Pass | 1.3 | IndexError: string index out of range |
| U07_Q_Phylogenetic_Analysis_Key | Key | Pass | Pass | 4.0 |  |
| U08_C1_ORFs_GC_and_Codon_Usage | C | Pass | Pass | 2.1 |  |
| U08_P_Nucleotide_Analysis | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.4 | TypeError: '>' not supported between instances of 'ellipsis' and 'int' |
| U08_Q_Predictive_Nucleotide | Q | Pass | Pass | 1.2 |  |
| U08_P_Nucleotide_Analysis_Solutions | Solutions | Pass | Pass | 1.3 |  |
| U08_Q_Predictive_Nucleotide_Key | Key | Pass | Pass | 1.1 |  |
| U09_C1_Protein_Properties_and_Motifs | C | Pass | Pass | 1.5 |  |
| U09_C2_Secondary_Structure_Prediction_Scoring | C | Pass | Pass | 0.7 |  |
| U09_P_Protein_Prediction | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.1 | TypeError: '<' not supported between instances of 'int' and 'ellipsis' |
| U09_Q_Predictive_Protein | Q | Pass | Pass | 0.8 |  |
| U09_P_Protein_Prediction_Solutions | Solutions | Pass | Pass | 1.1 |  |
| U09_Q_Predictive_Protein_Key | Key | Pass | Pass | 0.8 |  |
| U10_C1_Reading_a_PDB_File | C | Pass | Pass | 2.0 |  |
| U10_P_PDB_Structures | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.8 | TypeError: object of type 'ellipsis' has no len() |
| U10_Q_Structure_Databases | Q | Pass | Pass | 0.7 |  |
| U10_P_PDB_Structures_Solutions | Solutions | Pass | Pass | 1.7 |  |
| U10_Q_Structure_Databases_Key | Key | Pass | Pass | 0.7 |  |
| U11_C1_Comparing_Two_Genomes | C | Pass | Pass | 1.6 |  |
| U11_P_Comparative_Genomics | P | Stops at first check after TODO (expected) | Stops at first check after TODO (expected) | 1.0 | AssertionError: Expected 5243 bp, got Ellipsis |
| U11_Q_Comparative_Genomics | Q | Pass | Pass | 1.0 |  |
| U11_P_Comparative_Genomics_Solutions | Solutions | Pass | Pass | 1.3 |  |
| U11_Q_Comparative_Genomics_Key | Key | Pass | Pass | 0.7 |  |

---

## 3. Link check results

- **Relative links in Markdown:** 166 `.md` files, 109 relative links (inline, image, reference and `<a href>`; fenced code excluded). Broken: 0. A re-run at the end of the audit (files under `_work/` excluded) found one new broken link in a folder being edited by another agent: `Computational_Analysis_of_Biomolecules/COURSE_PLAN.md` links to `SYLLABUS.md`, which does not exist in that folder (probably `../SYLLABUS.md`).
- **Portal (`Concepts_of_Bioinformatics/index.html`, `courses.html`, `js/*.js`):** 627 references checked (`rel_path`, `notebook_path`, `slides_rel_path`, and every `github.com/.../basicsbioinformatics/blob|raw/main/...` URL mapped to a local path). All resolve to existing files; the only non-resolving hits are template strings such as `${nb.colab_url}`.
- **Counts behind the claims:** 30 lecture notes, 30 slide decks with 8 `## Slide` sections each (240 slides; `lectures_data.js` `slide_count` also sums to 240), 59 notebooks (15 C, 11 P, 11 Q, 11 solutions, 11 keys), 15 practical sessions × 3 files, 25 assessment files. These match the README numbers.
- **External links:** 100 unique URLs from Markdown and the portal. 95 return 200. `https://www.repeatmasker.org/cgi-bin/WEBRepeatMasker` 404; `https://npsa-prabi.ibcp.fr/...npsa_gor4.html` 503 at check time; `https://doi.org/10.1073/pnas.89.22.10915` 403 to scripts (the DOI resolves at Crossref, so this is bot blocking); `fonts.googleapis.com` / `fonts.gstatic.com` 404 at the bare host (used as preconnect, expected).
- **Portal URLs in the root README:** `https://meprateekpaul.github.io/conceptsbio.html`, `courses.html`, `programmingcb.html`, `cheminformatics.html` all return 200.

---

## 4. Syllabus fidelity per course

Codes, semesters and credits in the root README table match `SYLLABUS.md` for all 12 rows. Each plan-only `COURSE_PLAN.md` §2 reproduces the `SYLLABUS.md` text for its code exactly (checked programmatically).

| Code | Folder | Before this audit | Now |
|---|---|---|---|
| CBBI-501 | Concepts_of_Bioinformatics | 11 units map one-to-one onto the 11 syllabus topics (GCG covered in L09); all 13 syllabus practicals are covered by S01–S13 (S14 mini-project, S15 exam added). Credits 3 (2-0-1). The CBBI-501/502 numbering conflict is stated. | No change needed |
| CBBI-504 | Basics_of_Genomics_and_Proteomics | Being rebuilt by another agent; not assessed beyond the naming note (finding 23). | — |
| CBBI-507 | Computational_Analysis_of_Biomolecules | README and plan now describe the official alignment / MSA / phylogeny / RNA syllabus (earlier MD/docking text is gone). | No change (other agent's folder) |
| CBBI-508 | Biological_Databases | Overview: SQL schemas, Neo4j, REST APIs, cloud multi-omics. None of this is in the syllabus (database types, protein databases, GenBank divisions, NCBI resources, BLAST/FASTA/Smith–Waterman). Title had "& Information Systems". | Fixed |
| CBBI-510 | Immunoinformatics | Overview: NetMHCpan, reverse vaccinology, antibody–antigen modelling; missed the immunology, HLA supertype and database units. Title had "& Vaccine Design". | Fixed |
| CBBI-602 | Molecular_Structure_Prediction | Overview matched. Title was "& 3D Visualization"; official is "Molecular structure Prediction and Visualization-I" (CBBI-605 is part II). | Title fixed |
| CBBI-604 | Phyloinformatics | Overview: RAxML/IQ-TREE, Bayesian MCMC (MrBayes, BEAST), molecular clocks, phylogenomics. Syllabus has distances, UPGMA/LS/ME/NJ, MP, ML, phyloinformatics tools, tree tests; no Bayesian or clock content. Title had "& Molecular Evolution". | Fixed |
| CBBI-611 | Metabolic_Network_Analysis | Overview: FBA, COBRApy, knock-outs, metabolic engineering. Syllabus: reconstruction, graph representation, centrality, modularity, elementary flux modes and extreme pathways; FBA is not listed. Title had "& Systems Biology". | Fixed |
| CBBI-612 | Clinical_Bioinformatics | Overview: ACMG/AMP, somatic profiling, CPIC pharmacogenomics, EHR pipelines. Syllabus: in silico gene discovery, HapMap/tag SNPs, clinical microarrays, VUS evaluation, online resources. Title had "& Precision Medicine". | Fixed |
| CBBI-614 | Computational_Drug_Designing | Overview broadly matched but omitted docking; title added "& Pharmacoinformatics" (a separate course, CBBI-609). | Fixed |
| CBBI-615 | Next_Generation_Sequencing | No syllabus text (syllabus PDF uses CBBI-615 for Mini Project). README presented an NGS pipeline outline as the course without saying so. | Fixed: overview now states no official syllabus exists and labels the outline as a proposal; title "Next Generation Sequencing" |
| CBBI-616 | Machine_Learning_in_Bioinformatics | No syllabus text. Title was "Machine Learning & Generative AI in Bioinformatics" (official: "Machine Learning Algorithms in Bioinformatics"); outline presented without caveat. | Fixed as for 615 |
| CBBI-511, CBBI-617 | — | No folder and no syllabus text; root README does not list them. | No change; consider noting them in the root README |

The CBBI-504 and CBBI-507 rows of the root README were not re-checked against the in-progress folders.

---

## 5. Hygiene

- **Tracked junk:** none. No `__pycache__`, `.pyc`, `.DS_Store`, `outputs/` or checkpoints in `git ls-files`. `Concepts_of_Bioinformatics/outputs/` and `builder/__pycache__/` exist locally and are ignored.
- **Large files:** largest tracked files are `2hbs.pdb` (872 KB), `js/lectures_data.js` (638 KB), `js/assessments_data.js` (535 KB), `4hhb.pdb` (474 KB), `js/practicals_data.js` (471 KB), `1a3n.pdb` (462 KB). Nothing needs LFS.
- **Secrets / emails:** no keys or tokens. Emails found: `student@example.edu` and `student@university.edu` (placeholders, fine) and `the repository owner's contact address` as the contact link in `courses.html` (deliberate public contact; keep or replace with a form as you prefer).
- **Absolute paths:** `/Users/<username>/miniconda3/...` in committed stderr of three solution notebooks, now removed. Remaining `/home/<username>` and `/Users/<username>` hits in `S01_Linux_Commands` are teaching examples. `build_web_*.py` contain relative sibling-repo paths (finding 16).
- **Naming vs `NOTEBOOK_GUIDE.md`:** all CBBI-501 unit folders and notebooks use `U01_`…`U11_`; solutions and keys follow `_Solutions` / `_Key`. `Basics_of_Genomics_and_Proteomics/COURSE_PLAN.md` uses `U1_…` (finding 23).
- **requirements:** every module imported by the notebooks (`Bio`, `numpy`, `pandas`, `matplotlib`, standard library) is in `requirements.txt`. No packages were missing from the conda env.

---

## 6. Divergent copy (`../btech/Concepts_of_Bioinformatics`)

The btech copy is a separate git repository (no remote; HEAD `2d4b568` "docs(audit): publish 4-agent consensus blinded verification report", the same commit message as `bc6f81a` on main here) with 15 uncommitted modified files: `COURSE_PLAN.md`, `README.md`, `builder/build_web_assets.py`, `builder/unit06.py`, `courses.html`, `data/alignments/globin_family.aln`, `data/build_data.py`, `data/sequences/globin_family_proteins.fasta`, `index.html`, `js/assessments_data.js`, `js/notebooks_data.js`, `js/practicals_data.js`, `practicals/S01_Linux_Commands/answer_key.md`, `practicals/S01_Linux_Commands/lab_sheet.md`, `practicals/S11_GOR_Secondary_Structure/answer_key.md`. These are the same 15 Concepts files changed by local commit `8bba462` here.

File-by-file comparison of the two working trees (256 files each; `.git`, `__pycache__`, `outputs/`, `.DS_Store` excluded; script `_work/audit/divergent.py`, result `_work/audit/divergent_summary.txt`):

- **Only in one side:** none.
- **Differ:** exactly the 16 files edited in this audit (section 7): `builder/unit02.py`, `builder/unit06.py`, `data/README.md`, `data/alignments/globin_family.aln`, `data/build_data.py`, `data/genbank/hbb_human.gb`, `js/lectures_data.js`, `lectures/U11_.../L30_...md`, and the eight notebooks listed in section 7.

So the btech working tree equals this repo at `8bba462`: its uncommitted edits are already committed here, and the btech copy has no changes that are missing from this repo. It does not have this audit's fixes, so it still carries the broken alignment (notebook failures) and the wrong q3 key. The btech copy was not modified. Recommendation: treat this repo as the single source and archive or delete the btech copy, or copy the section 7 files into it if it must be kept.

---

## 7. Edits made in this audit

Concepts_of_Bioinformatics:
- `data/alignments/globin_family.aln` — added the missing consensus line to the last block so Clustal parsing works.
- `data/build_data.py` — write files with `strip("\n")` instead of `strip()` (keeps all-space consensus lines); sickle `misc_feature` `57..59` → `69..71`; LOCUS line column alignment.
- `data/genbank/hbb_human.gb` — sickle `misc_feature` `57..59` → `69..71`; LOCUS line column alignment.
- `data/README.md` — corrected lengths, resolutions and descriptions; listed the 12 unlisted files; added a sources/regeneration section and notes on synthetic files.
- `builder/unit06.py`, `notebooks/U06_…/U06_P_Multiple_Alignment.ipynb`, `…/solutions/U06_P_Multiple_Alignment_Solutions.ipynb` — expected alignment length 150 → 190; CYGB "167 aa" → "190 aa" in the notebooks.
- `builder/unit02.py`, `notebooks/U02_…/U02_Q_Information_Retrieval.ipynb`, `…/solutions/U02_Q_Information_Retrieval_Key.ipynb` — q3 key (b) → (a), option (c) replaced by "HBB AND human only (INS is ignored)"; regenerated key hash; key re-executed (cell ids kept).
- `notebooks/…/solutions/U02_P_Entrez_Search_Solutions.ipynb`, `U03_P_NCBI_Data_Model_Solutions.ipynb`, `U06_P_Multiple_Alignment_Solutions.ipynb`, `U07_P_Phylogenetic_Trees_Solutions.ipynb` — re-executed so committed outputs match current data (cell ids and metadata kept).
- `notebooks/…/solutions/U08_P_Nucleotide_Analysis_Solutions.ipynb` (and the two above before re-execution) — removed the local `/Users/...` path from a warning in the output.
- `lectures/U11_Comparative_Genomics/L30_Synteny_and_Comparative_Genomics.md` and the same sentence in `js/lectures_data.js` — "coordinate 70 of the coding sequence" → "nucleotide 70 of the mRNA (c.20A>T in the coding sequence)".

Plan-only folders (README.md and COURSE_PLAN.md in each):
- `Biological_Databases`, `Clinical_Bioinformatics`, `Computational_Drug_Designing`, `Immunoinformatics`, `Metabolic_Network_Analysis`, `Phyloinformatics` — official course title; overview rewritten from the syllabus text; institute as `JIBB (formerly JSBB)`.
- `Next_Generation_Sequencing`, `Machine_Learning_in_Bioinformatics` — official title; overview states that no official syllabus exists and labels the topics as a proposal; institute naming.
- `Molecular_Structure_Prediction` — official title "Molecular Structure Prediction and Visualization-I".

---

## 8. Recommended root-level changes (not applied)

`README.md`:
1. Badge line 7: replace `Jupyter%20Notebooks-59%20Tested` with `Jupyter%20Notebooks-59` (or keep "Tested" only once the fixes above are committed).
2. Line 18: `> Jacob Institute of Biotechnology & Bioengineering (JSBB)  ` → `> Jacob Institute of Biotechnology & Bioengineering (JIBB, formerly JSBB)  `.
3. Line 28 (before the table): replace "Every course is organized into its own dedicated folder containing complete theory lecture notes, laboratory practical sheets, interactive Jupyter notebooks with automated assert checks, assessment banks, and reference datasets:" with "Every course has its own folder. Concepts of Bioinformatics (CBBI-501) is fully built; the other folders currently hold a course plan and README, and CBBI-504 and CBBI-507 are being built:".
4. CBBI-501 row, Status: `**100% COMPLETE & VERIFIED**` → `**Complete**`.
5. Highlights column:
   - CBBI-510 Immunoinformatics: "Immune system and MHC/antigen presentation, HLA supertypes, immunological databases (IMGT, IPD, SYFPEITHI, Bcipep), and peptide–MHC binding and epitope prediction."
   - CBBI-508 Biological Databases: "Types of biological databases, protein databases, GenBank divisions, NCBI resources, and similarity searching with BLAST, FASTA and Smith–Waterman."
   - CBBI-604 Phyloinformatics: "Sequence evolution and distances, distance (UPGMA, NJ, ME) and character (MP, ML) tree building, phyloinformatics tools, and tree testing (bootstrap, interior-branch test)."
   - CBBI-615 Next Generation Sequencing: "No official syllabus text; proposed outline: FASTQ QC, read alignment, variant calling, RNA-seq differential expression."
   - CBBI-616 Machine Learning Algorithms in Bioinformatics: "No official syllabus text; proposed outline: supervised/unsupervised learning, random forests, SVMs, neural networks and protein language models."
   - CBBI-611 Metabolic Network Analysis: "Metabolic network reconstruction, graph representation, centrality, modularity and decomposition, elementary flux modes and extreme pathways."
   - CBBI-612 Clinical Bioinformatics: "In silico gene discovery, HapMap and tag SNPs, clinical microarrays, evaluation of variants of unknown significance, and clinical web resources."
   - CBBI-614 Computational Drug Designing: "Drug–receptor basics and ADMET, structure- and ligand-based design, QSAR, pharmacophore modelling, and molecular docking."
6. Line 11 intro: drop "molecular dynamics, immunoinformatics, and precision genomics" claims or reword to "…planned courses in structural bioinformatics, immunoinformatics and clinical bioinformatics", since only CBBI-501 has content.
7. Pedagogical point 2: "All web service queries … have pre-saved local fallbacks in `data/expected/`" → "Notebooks that query web services fall back to files in `data/` when offline." (the fallbacks are spread over `data/`, and some saved outputs are illustrative; see finding 8).
8. Optionally add a line noting CBBI-511 (Python for Bioinformatics) and CBBI-617 (Biological Data Analysis using R) exist in the outline with no syllabus text and no folder yet.

`NOTEBOOK_GUIDE.md` §7:
9. Salt per question to stop identical answers sharing a hash: `return hashlib.sha256((SALT + qid + text).encode()).hexdigest()[:12]` with `_digest(qid, answer)`, and the same in `check()` and the key cell. This needs a matching change in `builder/common.py` and regeneration of all 22 quiz notebooks.
10. Add: "Spread correct options across (a)–(d)."

`SYLLABUS.md`: no change needed.

---

## 9. Contents of `_work/audit/` (git-ignored)

- `runnb.py` — executes every notebook under a folder with nbclient, records pass / expected stop at TODO / error and runtime.
- `linkcheck.py` — relative-link checker for all Markdown files; `md_ext.txt`, `portal_ext.txt`, `ext_all.txt`, `ext_results.txt` — external URL lists and HTTP status results.
- `genonly.py` — regenerates the 59 notebooks from `builder/` into a scratch copy; `bld/`, `bld2/` — those regenerated copies (bld2: U02 after the q3 fix).
- `bd/`, `bd.log` — `build_data.py` regeneration check.
- `run/`, `run.log`, `results.json` — HEAD run (before fixes); `run2/`, `results2.json`, `run3/`, `results3.json` — intermediate runs; `final/`, `results_final.json` — after fixes (first env); `final_conda/`, `final_conda.txt`, `results_final_conda.json` — after fixes, conda env; `off/`, `results_off.json` — network-blocked run; `rex/` — re-executed solution notebooks; executed copies are the `*.executed.ipynb` files.
- `nb_table.md` — the per-notebook table in section 2.
- `web/` — NCBI E-utilities FASTA/GenBank/JSON used for the sequence checks.
- `fix_plans.py` — the script that applied the plan-folder edits.
- `divergent.py`, `divergent_summary.txt` — comparison with the btech copy.
