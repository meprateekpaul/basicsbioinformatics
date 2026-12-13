# Data Provenance and Descriptions

This directory holds the sequences, flat files, alignments, structures, genomes and saved tool outputs used by **Concepts of Bioinformatics (CBBI-501)**. Records were downloaded from NCBI, UniProt and RCSB, and tool outputs were produced by real runs, on **2026-12-11** (rechecked 2026-12-12). The one exception is the GOR file, which is **illustrative** (see section 6).

`build_data.py` regenerates everything except the GOR file (see "Regeneration" below). A full rerun on 2026-12-12, with `--run-psipred`, reproduced every committed file byte for byte, including the PSIPRED `.ss2` and the state string. The only differences were the `date_fetched` field of `entrez_hbb_search.json` and the job ID/date in the header line of the PSIPRED text file (rerun job 37fbaafc-f62c-11f1-ad10-00163e100466).

---

## 1. `sequences/`
| File | Source | Notes |
|---|---|---|
| `hbb_human_mrna.fasta` | NCBI `NM_000518.5`, efetch `rettype=fasta`, saved verbatim | 628 bp; 10 lines, 699 characters |
| `hbb_human_cds.fasta` | CDS feature of `NM_000518.5` (51..494) | 444 nt = 147 codons + stop |
| `hbb_human_protein.fasta` | NCBI `NP_000509.1` (= UniProt `P68871`) | 147 aa with the initiator Met; mature chain 146 aa |
| `hbs_human_protein.fasta` | **Derived**, not a database record | `NP_000509.1` with p.Glu7Val (= Glu6Val / E6V in mature numbering) |
| `ins_human_mrna.fasta` | NCBI `NM_000207.3` (verbatim) | 465 bp |
| `ins_human_protein.fasta` | NCBI `NP_000198.1` (= `P01308`) | 110 aa |
| `tp53_human_mrna.fasta` | NCBI `NM_000546.6` (verbatim) | 2,512 bp; CDS 143..1324 |
| `tp53_human_protein.fasta` | NCBI `NP_000537.3` (= `P04637`) | 393 aa |
| `globin_family_proteins.fasta` | UniProtKB P69905, P68871, P02042, P69891, P02144, Q9NPG2, Q8WWM9 | HBA1 142, HBB 147, HBD 147, HBG1 147, MB 154, NGB 151, CYGB 190 aa |
| `hbb_vertebrate_orthologues.fasta` | UniProtKB P68871, P68873, P02024, P02026, P02088, P02091, P02070, P02112, Q90486 | Sequences as in UniProt. Lengths vary: macaque P02026 is 146 aa (no Met), cattle P02070 is 145 aa, zebrafish Q90486 is 148 aa |
| `toy_sequences.fasta` | Written for teaching | Short sequences for hand-worked DP matrices |

## 2. `genbank/`
- `hbb_human.gb`: the NCBI GenBank record `NM_000518.5` exactly as served (efetch `rettype=gbwithparts`). LOCUS line `NM_000518 628 bp mRNA linear PRI 06-SEP-2026`.
  - Features: CDS 51..494; exons 1..142, 143..365 and 366..628; polyA signal (`regulatory`) 602..607; polyA_site 628. The 5′UTR is 1..50 and the 3′UTR is 495..628 (134 bp).
  - Composition: A 139, C 157, G 165, T 167; GC 51.27%.
  - **The sickle-cell codon is not annotated in this record.** An earlier hand-built file added a `misc_feature` at 69..71. It was dropped so that the file stays a true NCBI record. The notebooks locate codon 7 (`GAG`, bases 69..71; rs334 = c.20A>T = base 70) from the CDS coordinates.
  - The earlier course file was a 626 bp hand-built version. A real 626 bp beta-globin mRNA does exist: the 1977 primary record `V00497.1`.
- `ins_human.gb`: NCBI `NM_000207.3`, verbatim.
- `tp53_human.gb`: NCBI `NM_000546.6`, verbatim.

## 3. `structures/`
RCSB PDB entries downloaded from `https://files.rcsb.org/download/<ID>.pdb`:
- `1a3n.pdb`: human deoxyhemoglobin, 1.80 Å.
- `4hhb.pdb`: human deoxyhemoglobin, 1.74 Å.
- `2hbs.pdb`: deoxy sickle-cell hemoglobin (HbS), 2.05 Å.

## 4. `alignments/`
Both alignments were produced by **Clustal Omega 1.2.4** with:

`clustalo -i <in.fa> -o <out.aln> --outfmt=clustal --output-order=input-order --seqtype=Protein --force`

- `globin_family.aln`: aligns `sequences/globin_family_proteins.fasta`; with gaps removed, each row equals the FASTA sequence exactly.
  - 191 columns; 9 fully conserved (`*`), 22 strongly similar (`:`), 7 weakly similar (`.`).
  - Distal His E7 (HBB His64 with Met; His63 mature) is column 82 (1-based). Proximal His F8 (HBB His93; His92 mature) is column 114.
- `insulin_family.aln`: aligns UniProtKB P01308 (human), P30410 (chimpanzee), P01317 (cattle), P01315 (pig), P01325 (mouse Ins1) and P01322 (rat Ins1). 110 columns.

## 5. `genomes/`
- `phix174.fasta`, `phix174.gb`: NCBI `NC_001422.1` (phiX174, 5,386 bp, circular ssDNA), both verbatim.
- `g4_phage.fasta`, `g4_phage.gb`: NCBI `NC_001420.2` (G4, 5,577 bp), both verbatim. The FASTA is NCBI's 70-column layout; only the line wrapping changed from the earlier course file.
- `sv40.gb`: NCBI `NC_001669.1` (SV40, 5,243 bp), verbatim.
- `bkv.gb`: NCBI `NC_001538.1` (BK polyomavirus, 5,153 bp), verbatim.

## 6. `expected/` (saved outputs for offline use)
| File | How it was made |
|---|---|
| `blast_hbb_vs_refseq.tsv` | BLAST+ **2.17.0** `blastp` of `NP_000509.1` against a local database of 13 human globin RefSeq proteins (listed below), `-evalue 10 -seg no`, best HSP per subject. 12 hits; myoglobin is not reported with the default BLOSUM62. |
| `blast_hbb_matrix_comparison.tsv` | Same query and database, `-matrix BLOSUM62 / BLOSUM45 / PAM250 -evalue 10 -max_hsps 1`, with positives and query cover added. Under BLOSUM45 and PAM250 myoglobin is found (E = 3.33e-11 and 7.71e-13). |
| `blastp_hbb_vs_myoglobin_blosum45.txt` | The pairwise (`-outfmt 0`) HBB–myoglobin alignment from the BLOSUM45 run |
| `blast_phix174_vs_g4.tsv` | `blastp` of the 11 phiX174 proteins against the G4 proteome, `-evalue 1e-5 -seg no`, best hit per query |
| `blast_sv40_vs_bkv.tsv` | Same for the 6 SV40 proteins against BKV. The top identity is VP1, 81.99% |
| `entrez_hbb_search.json` | NCBI esearch + esummary for `HBB[GENE] AND Homo sapiens[ORGN] AND biomol_mrna[PROP] AND RefSeq[FILT]`. Count 1, UID 1401724401 = `NM_000518.5`, 628 bp |
| `dssp_hbb_1a3n.txt` | **DSSP 4.6.1** (`mkdssp --mmcif-dictionary mmcif_pdbx_v50.dic --output-format dssp 1A3N.cif`), chain B, mapped onto the 147-residue precursor. Residues 1–2 (Met and mature Val1) have no coordinates and are written `-`. |
| `psipred_hbb_secondary_structure.txt` | **PSIPRED 4.0** on the UCL PSIPRED Workbench REST API. Job 746294fa-f51f-11f1-ad54-00163e100466 (submission 7463467a-f51f-11f1-ad54-00163e100466), run 2026-12-11. The profile came from the server's HHblits/legacy PSI-BLAST step. The state string is column 3 of the `.ss2` file. |
| `gor4_hbb_secondary_structure.txt` | **ILLUSTRATIVE: not tool output.** The GOR IV server (NPS@, npsa-prabi.ibcp.fr) was in maintenance (HTTP 503) on 2026-12-11, so this hand-written GOR-style string was kept and labelled as such in the file and in the notebooks. Its Q3 against DSSP is 66.67%, close to GOR IV's published average of about 64%. To replace it, run GOR IV on NPS@ and paste the state string as the last line. |

The `blastp` table columns are `qaccver saccver pident length mismatch gaps qstart qend sstart send evalue bitscore stitle`. They are written with the header `query_id subject_id identity aln_length mismatches gaps q_start q_end s_start s_end evalue bit_score subject_title`. E-values are much smaller than in a web search against all of RefSeq, because E scales with database size.

BLAST databases (`makeblastdb -dbtype prot -parse_seqids`):
- `human_globins`: NP_000509.1 (HBB), NP_000510.1 (HBD), NP_000550.2 (HBG1), NP_000175.1 (HBG2), NP_005321.1 (HBE1), NP_000549.1 (HBA1), NP_000508.1 (HBA2), NP_005323.1 (HBZ), NP_005322.1 (HBQ1), NP_001003938.1 (HBM), NP_005359.1 (MB), NP_067080.1 (NGB), NP_599030.1 (CYGB). These were fetched from NCBI Protein; the FASTA is saved as `tool_outputs/blastdb_human_globins.faa`.
- phiX/G4 and SV40/BKV proteomes are built from the CDS `/translation` qualifiers of the `.gb` files in `genomes/`. The deflines read `protein_id product (note) [organism]`.

### `expected/tool_outputs/` (raw tool output kept for provenance)
- `blastdb_human_globins.faa`: the 13-protein BLAST database input.
- `dssp_1a3n.dssp`: full mkdssp output for 1A3N.
- `psipred_hbb.ss2`, `psipred_hbb.horiz`: PSIPRED output files, including per-residue confidences.
- **EMBOSS 6.6.0** outputs:
  - `geecee_hbb_human_mrna.txt` (0.51), `geecee_hbb_human_cds.txt` (0.56), `geecee_ins_human_mrna.txt` (0.64).
  - `cusp_hbb_human_cds.txt`: codon usage.
  - `seqret_hbb_human.embl`: `seqret -sformat genbank -osformat embl -feature`.
  - `seqret_hbb_human.gcg`: `seqret -osformat gcg`; `Check: 9892`.

## Tool versions
- Clustal Omega 1.2.4
- BLAST+ 2.17.0
- DSSP (mkdssp) 4.6.1, with the wwPDB `mmcif_pdbx_v50.dic` dictionary
- EMBOSS 6.6.0.0
- PSIPRED 4.0 (UCL web server)
- Biopython 1.88 for parsing

The tools were installed from bioconda into a scratch prefix outside the course; nothing was installed into the course environment.

## Regeneration
From the course folder:

```bash
CBBI_ENTREZ_EMAIL=you@example.org python data/build_data.py \
    --tools-bin /path/to/env/bin --mmcif-dic mmcif_pdbx_v50.dic --work-dir /some/scratch
# add --run-psipred to resubmit PSIPRED (takes several minutes)
```

`build_data.py` needs network access (NCBI E-utilities, UniProt REST, RCSB). Each tool step is skipped, leaving the committed file in place, when its program is not found. Notes on running it:
- `makeblastdb` 2.17 exits with an error when the absolute path contains a space, although the database is written; the script checks for the index files instead.
- The EMBOSS wrapper scripts also fail on such paths, so the script calls the `_geecee`, `_cusp` and `_seqret` binaries directly.
- NCBI requests send `tool=cbbi501_build_data` and the address in `CBBI_ENTREZ_EMAIL`.
