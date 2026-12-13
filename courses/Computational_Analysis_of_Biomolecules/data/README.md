# Data for CBBI-507 — provenance

Everything in this folder was downloaded or produced by `build_data.py` (this folder) on **10–11 December 2026** (BLAST on 11 December 2026). Total size about 1.3 MB; no file exceeds 1 MB. Every file in `expected/` is real output of the named program; nothing was typed by hand.

Rebuild:

```
python build_data.py fetch              # network: UniProt, NCBI E-utilities, InterPro, Rfam, RCSB, UCSC
python build_data.py blast              # network: NCBI BLAST URL API (Biopython qblast); skips reports already present
python build_data.py tools --bin DIR    # DIR = bin/ of an environment with the programs listed below
```

E-utilities requests use `tool=cbbi507_builder` and the e-mail in the environment variable `NCBI_EMAIL` (a placeholder, `course.builder@example.org`, otherwise).

## sequences/

| File | Content | Source |
|---|---|---|
| `globins_durbin6.fasta` | HBA_HUMAN P69905, HBB_HUMAN P68871, MYG_PHYMC P02185, GLB5_PETMA P02208, LGB2_LUPLU P02240, GLB1_GLYDI P02216 | UniProt REST `rest.uniprot.org/uniprotkb/<acc>.fasta` |
| `globins_human.fasta` | P69905, P68871, P02042, P69891, P02100, P02008, P02144, Q9NPG2, Q8WWM9 | UniProt REST |
| `nonglobin_controls.fasta` | P99999, P61626, P01308, P0DP23, P10599, P61823, P42212, P00698 | UniProt REST |
| `cytc_orthologues.fasta` | 19 cytochromes c: P99999, P00002, P00004, P62894, P00011, P00008, P62897, P67881, P68518, P00025, P84029, P00038, P00044, P00046, P00048, P00068, P29380, Q869N1, P00076 (names shortened to the UniProt entry names) | UniProt REST |
| `course_search_library.fasta` | 90 sequences: the 73 Pfam PF00042 seed domains (gaps removed, prefixed `seed|`), the 9 human globins and the 8 controls | derived |
| `P69905_hba_human.txt` | UniProtKB text entry, entry version 220 | `rest.uniprot.org/uniprotkb/P69905.txt` |
| `cycs_human_mrna.gb`, `.fasta` | RefSeq NM_018947.6, *CYCS* mRNA, 5432 bp | NCBI efetch (nuccore) |
| `trna_phe_yeast.fasta` | yeast tRNA-Phe, 76 nt | RCSB FASTA of PDB 1EHZ chain A |

## alignments/

| File | Content | Source |
|---|---|---|
| `pf00042_globin_seed.sto` | Pfam PF00042 (Globin) seed, 73 sequences × 141 columns | InterPro API `interpro/api/entry/pfam/PF00042/?annotation=alignment:seed` |
| `rf00005_trna_seed.sto` | Rfam RF00005 (tRNA) seed, 954 sequences, with SS_cons | `rfam.org/family/RF00005/alignment/stockholm` |
| `cytc_orthologues_clustalo.afa` | Clustal Omega 1.2.4 alignment of the 19 cytochromes c (116 columns) | `clustalo -i cytc_orthologues.fasta --outfmt=fa` |

## genomic/

| File | Content | Source |
|---|---|---|
| `hoxa_cluster_hg38.fasta`, `hoxa_cluster_cpg_islands_hg38.tsv` | hg38 chr7:27,090,001–27,250,000 and its 36 `cpgIslandExt` islands | UCSC REST API (`api.genome.ucsc.edu/getData/sequence`, `/getData/track`) |
| `hbb_locus_hg38.fasta`, `hbb_locus_cpg_islands_hg38.tsv` | hg38 chr11:5,225,001–5,300,000; no island annotated | UCSC REST API |

## structures/

| File | Content | How |
|---|---|---|
| `1ehz.pdb` | yeast tRNA-Phe crystal structure (1.93 Å) | `files.rcsb.org/download/1EHZ.pdb` |
| `trna_phe_1ehz_basepairs.tsv` | base pairs derived from the coordinates: Watson–Crick/G·U pairing rule plus N1/N3 distance, crossing pairs removed; columns i, j, bases, type, distance, status (secondary / tertiary; the A31–Ψ39 anticodon-stem pair, distorted in 1EHZ, is flagged and kept from the cloverleaf) | `derive_trna_pairs()` |
| `trna_phe_reference.dbn` | the 21-pair cloverleaf in dot-bracket (the tertiary pair G19–C56 is listed in the TSV only). It agrees exactly with the Rfam RF00005 covariance-model consensus (Infernal `cmalign`) and with RNAfold's MFE | derived |
| `turner2004_simplified.json` | stacking energies, hairpin/bulge/interior energies by loop length (0–30) and multiloop parameters taken from ViennaRNA 2.8.0 `rna_turner2004.par` (Turner 2004 / Mathews et al. 2004); dangles, mismatches, special hairpins and AU/GU closure terms deliberately left out | `derive_rna_params()` |

## expected/ (real tool outputs)

Programs were installed from bioconda into a scratch environment; versions:

| Program | Version | Command (run from `data/`, relative paths) | Output |
|---|---|---|---|
| EMBOSS needle / water | 6.6.0 | `needle a.fa b.fa -gapopen 10 -gapextend 0.5` (EBLOSUM62); `water` likewise | `needle_hba_{hbb,lgb2}.txt`, `water_hba_{hbb,lgb2}.txt` |
| EMBOSS getorf | 6.6.0 | `getorf sequences/cycs_human_mrna.fasta -minsize 150 -find 1` | `getorf_cycs_mrna_min150.fasta` |
| FASTA36 / SSEARCH36 | 36.3.8i | `fasta36 -q -E 10 -m 8C lgb2.fa sequences/course_search_library.fasta` (and without `-m 8C`); `ssearch36` same; `ssearch36 -q -k 1000 -d 1 hba.fa lgb2.fa` | `fasta36_lgb2_vs_course_library.{m8,txt}`, `ssearch36_lgb2_vs_course_library.m8`, `ssearch36_shuffle_hba_lgb2.txt` |
| Clustal Omega | 1.2.4 | `clustalo -i sequences/globins_human.fasta --outfmt=clu --guidetree-out ...` | `clustalo_human_globins.{aln,dnd}` |
| ClustalW | 2.1 | `clustalw2 -INFILE=... -OUTPUT=CLUSTAL -NEWTREE=... -ALIGN` | `clustalw2_human_globins.{aln,dnd}` |
| MUSCLE | 5.3 | `muscle -align sequences/globins_human.fasta -output ...` | `muscle_human_globins.afa` |
| HMMER | 3.4 (Aug 2023) | `hmmbuild --seed 42 ...hmm seed.sto`; `hmmsearch --seed 42 --tblout ... globin.hmm <fasta>` (the absolute working directory that hmmsearch writes in the table header is replaced by a placeholder) | `globin_pf00042_seed.hmm`, `hmmbuild_globin.log`, `hmmsearch_globin_vs_{course_library,durbin6}.tbl` |
| PhyML | 3.3.20260528 | `phyml -i expected/cytc_orthologues.phy -d aa -m LG -b 100 --r_seed 2026 --no_memory_check -o tlr` | `cytc_orthologues.phy`, `cytc_phyml_{tree,stats,boot_trees}.txt` |
| ViennaRNA RNAfold | 2.8.0 | `RNAfold -p --MEA --noPS -i sequences/trna_phe_yeast.fasta` | `rnafold_trna_phe.txt` |
| Infernal cmalign | 1.1.5 (Sep 2023) | `cmalign --outformat Stockholm RF00005.cm sequences/trna_phe_yeast.fasta` (CM from `rfam.org/family/RF00005/cm`) | `cmalign_trna_phe_rf00005.sto` |
| NCBI BLASTP | 2.18.0+ (NCBI server) | Biopython `NCBIWWW.qblast("blastp", "swissprot", seq, expect=10, hitlist_size=100, matrix_name="BLOSUM62", gapcosts="11 1")` | `blastp_hba_human_swissprot.{xml,tsv}`, `blastp_lgb2_luplu_swissprot.{xml,tsv}` (488,044 sequences, 186,244,593 letters) |
| NCBI E-utilities | — | esearch + esummary for 8 algorithm papers | `entrez_algorithm_papers.json` |

The LGB2_LUPLU report (`blastp_lgb2_luplu_swissprot.{xml,tsv}`, 74 hits) was obtained with the same command on 13 December 2026, after earlier requests timed out.

**Note on BLAST E-values.** The bit scores in the HBA report are reproduced exactly from λ = 0.267 and K = 0.041, but the printed E-values are many orders of magnitude smaller than m·n·2^(–bits) for these very strong hits; for the weak hits of the LGB2 report (30–37 bits) the formula is within a factor of 3–10 (effective lengths). See U02_C5 and Lecture 10.

## Numbers derived from these files
`builder/compute_numbers.py` recomputes every number quoted in lectures, keys and the question bank and writes `builder/numbers.json`.
