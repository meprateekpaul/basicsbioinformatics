# Instructor Answer Key & Evaluation Manual: Practical 06 (BLAST Alignment)

**Course Code:** CBBI-501 / CBBI-502  
**Session:** S06 (Syllabus Practical P8)  
**Curriculum Topic:** Sequence Alignment and Similarity Searching Using BLAST  

---

## 1. Expected Outputs & Reference Solutions

### Table 6.1: Tabular BLASTP Hits for Human HBB (`NP_000509.1`) vs. Human RefSeq (Completed)
*(Values verified against `../../data/expected/blast_hbb_vs_refseq.tsv`).*

| Subject Accession | Protein Name / Paralog Description | Query Cover (%) | % Identity | Positives (%) | Bit Score ($S'$) | Expect Value ($E$) |
|---|---|:---:|:---:|:---:|:---:|:---:|
| `NP_000509.1` | Hemoglobin subunit beta | 100% | 100.00% | 100.00% | `301` | `6.08e-111` |
| `NP_000510.1` | Hemoglobin subunit delta | 100% | 93.20% | 96.60% | `284` | `2.46e-104` |
| `NP_005321.1` | Hemoglobin subunit epsilon | 100% | 75.51% | 88.44% | `240` | `5.42e-87` |
| `NP_000175.1` | Hemoglobin subunit gamma-2 | 100% | 73.47% | 87.07% | `235` | `6.18e-85` |
| `NP_000550.2` | Hemoglobin subunit gamma-1 | 100% | 72.79% | 85.71% | `232` | `9.59e-84` |
| `NP_000508.1` / `NP_000549.1` | Hemoglobin subunit alpha (HBA2 / HBA1, identical proteins) | 97% | 43.45% | 60.69% | `114` | `2.37e-37` |
| `NP_005323.1` | Hemoglobin subunit zeta | 97% | 35.86% | 57.24% | `100` | `1.01e-31` |
| `NP_005322.1` | Hemoglobin subunit theta-1 | 97% | 39.31% | 60.00% | `97.1` | `2.08e-30` |
| `NP_001003938.1` | Hemoglobin subunit mu | 97% | 35.17% | 51.72% | `88.6` | `3.81e-27` |
| `NP_599030.1` | Cytoglobin | 86% | 28.79% | 53.79% | `72.8` | `1.71e-20` |
| `NP_067080.1` | Neuroglobin | 95% | 23.45% | 42.76% | `38.5` | `5.21e-08` |
| `NP_005359.1` | Myoglobin | — | — | — | — | not reported with BLOSUM62 |

*These are real BLAST+ 2.17.0 results against a local 13-protein database of human globin RefSeq proteins (see `data/README.md`); the BLOSUM62 rows are `blast_hbb_vs_refseq.tsv`, positives and query cover are in `blast_hbb_matrix_comparison.tsv`. A web search against all of RefSeq gives the same identities but much larger E-values, because E scales with database size.*

### Table 6.2: Matrix Sensitivity Comparison for Distant Paralogues (Completed)
| Target Homologue | Metric | Default (BLOSUM62) | Divergent (BLOSUM45) | Ancient (PAM250) |
|---|---|:---:|:---:|:---:|
| **Myoglobin** (`NP_005359.1`) | Bit Score ($S'$) | no hit | `45.8` | `48.5` |
| | Expect Value ($E$) | no hit | `3.33e-11` | `7.71e-13` |
| **Neuroglobin** (`NP_067080.1`) | Bit Score ($S'$) | `38.5` | `16.2` (16-residue HSP only) | `37.8` |
| | Expect Value ($E$) | `5.21e-08` | `2.1` | `1.33e-08` |

*From `data/expected/blast_hbb_matrix_comparison.tsv`. Changing the matrix does not raise every score: myoglobin is found only with BLOSUM45 or PAM250, while the neuroglobin alignment collapses to a short, non-significant HSP under BLOSUM45.*

---

## 2. Sample Alignment Wireframe (HBB vs. Myoglobin, BLOSUM45)

*Real `blastp` output (`data/expected/blastp_hbb_vs_myoglobin_blosum45.txt`); with the default BLOSUM62 matrix this pair is not reported.*

```
Query  NP_000509.1   hemoglobin subunit beta [Homo sapiens]
Length=147
>NP_005359.1 myoglobin isoform 1 [Homo sapiens]
Length=154

 Score = 45.8 bits (145),  Expect = 3e-11, Method: Compositional matrix adjust.
 Identities = 37/145 (26%), Positives = 61/145 (42%), Gaps = 2/145 (1%)

Query  4    LTPEEKSAVTALWGKVNVDEV--GGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKV  61
            L+  E   V  +WGKV  D    G E L RL+  +P T   F+ F  L + D +  +  +
Sbjct  3    LSDGEWQLVLNVWGKVEADIPGHGQEVLIRLFKGHPETLEKFDKFKHLKSEDEMKASEDL  62

Query  62   KAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGK  121
            K HG  VL A+   L    + +     L++ H  K  +  + + ++   ++ VL      
Sbjct  63   KKHGATVLTALGGILKKKGHHEAEIKPLAQSHATKHKIPVKYLEFISECIIQVLQSKHPG  122

Query  122  EFTPPVQAAYQKVVAGVANALAHKY  146
            +F    Q A  K +      +A  Y
Sbjct  123  DFGADAQGAMNKALELFRKDMASNY  147
```

---

## 3. Model Answers to Discussion Questions

### Q1. Bit Score vs. Raw Score
- **Model Answer:** A raw alignment score $S$ is simply the sum of individual match/mismatch substitution scores and gap penalties. Because different scoring matrices use completely different scales, log-odds bases, and target frequencies (e.g., half-bit units vs. third-bit units), a raw score of 120 under BLOSUM62 is mathematically incomparable to a raw score of 120 under PAM250. The **bit score** ($S' = \frac{\lambda S - \ln K}{\ln 2}$) normalizes the raw score using Karlin-Altschul parameters ($\lambda$ and $K$). Bit score represents the information content of the alignment measured in standard binary information units (bits), enabling direct, statistically sound comparisons across different scoring schemes.

### Q2. Database Size Dependence of $E$-value
- **Model Answer:** The Expect value equation is $E = m \cdot N \cdot 2^{-S'}$, where $N$ is the total number of amino acids in the database.
  - If the database size $N$ doubles, the number of random alignments expected to achieve that score doubles; therefore, the **$E$-value increases linearly by a factor of 2** (e.g., the HBB–cytoglobin hit would go from $1.7 \times 10^{-20}$ to $3.4 \times 10^{-20}$).
  - In contrast, the **bit score ($S'$) remains completely unchanged** because bit score depends solely on the sequence quality of the query-subject match, independent of the external search space size.

### Q3. The "Twilight Zone" of Sequence Identity
- **Model Answer:** Although the pairwise sequence identity with cytoglobin is only 28.8%, we are confident of true homology based on:
  1. **Statistical Significance ($E$-value):** $E = 1.7 \times 10^{-20}$ means fewer than one alignment this good is expected by chance in a search of this size. (Myoglobin, at 25.5% identity, is detected only with BLOSUM45 or PAM250, with $E = 3.3 \times 10^{-11}$ and $7.7 \times 10^{-13}$: low identity alone does not decide the question.)
  2. **High Conservative Positives:** 53.8% of aligned residues score positively in BLOSUM62, nearly twice the identity.
  3. **Preservation of Key Functional Residues:** Crucial invariant functional residues (e.g., the proximal His (F8; His92 in mature HBB numbering) and distal His (E7; His63) coordinating the heme iron, and the conserved hydrophobic core packing residues) are perfectly preserved.

### Q4. BLOSUM Matrix Numbering vs. PAM Numbering
- **Model Answer:**
  - **BLOSUM (Blocks Substitution Matrix):** The number indicates the **minimum percentage identity threshold** used to cluster sequence blocks. Higher numbers represent more closely related sequences (BLOSUM80 = 80% clustering threshold, for near relatives). Lower numbers represent more divergent sequences (BLOSUM45 clusters sequences sharing $\ge 45\%$ identity, capturing distant evolutionary divergence).
  - **PAM (Point Accepted Mutation):** The number indicates the **evolutionary distance** measured as accepted point mutations per 100 amino acids. Higher numbers represent greater evolutionary divergence (PAM250 represents sequences that have undergone 250 mutations per 100 residues, appropriate for distant homologues; PAM30 is for closely related sequences).
  - Hence, **BLOSUM45** and **PAM250** are both tuned for remote homologs, while **BLOSUM80** and **PAM30** are tuned for close relatives.

### Q5. Heuristic Seeding Trade-offs
- **Model Answer:** If the word size $W$ is reduced from $W=3$ to $W=2$, the algorithm searches for smaller 2-amino-acid seeds.
  - **Sensitivity:** Increases significantly, because more seed hits will cross threshold $T$, allowing the detection of highly divergent distant homologs that lack a 3-residue matching word.
  - **Run Time:** Increases dramatically (combinatorial explosion), because the number of matching 2-word hits in a large database increases exponentially, forcing the extension engine to evaluate thousands of false-positive random extensions. Defaulting to $W=3$ (or $W=6$ in fast mode) provides the optimal balance of high-speed search and biologically robust sensitivity.

---

## 4. Solution to Extension / Challenge Task

1. **blastn Search Result:** Querying *HBB* mRNA (`NM_000518.5`) against mammalian nucleotide databases finds beta-globin orthologues across primates, rodents, and other mammals, plus human delta-globin and gamma-globin. However, **blastn fails to detect Myoglobin or Neuroglobin entirely** ($E > 10$ or no hits returned).
2. **Scientific Explanation:**
   - At the DNA level, nucleotide sequences undergo synonymous (silent) third-base wobble substitutions that rapidly saturate over evolutionary time (>400 million years since the myoglobin/hemoglobin gene duplication).
   - The genetic code is degenerate (64 codons for 20 amino acids). Two homologous codons can encode the exact same or chemically similar amino acid while differing in two out of three base positions.
   - Consequently, nucleotide sequence identity falls to background random noise (~25%), while protein sequence conservation is maintained by negative purifying selection on structural stability and biochemical function. Hence, protein BLAST (blastp) is vastly superior for deep evolutionary searches.

---

## 5. Rubric & Marking Scheme

| Metric | Max Marks | Deduction Guidelines |
|---|:---:|---|
| **Pre-lab & Parameter Configuration** | 2.0 | Deduct 0.5 if organism restriction or refseq database was misconfigured. |
| **blastp Execution & Table 6.1** | 4.0 | Deduct 0.5 per missing or erroneous metric (score, E-value, identity). |
| **Matrix Comparison Table 6.2** | 2.0 | Deduct 0.5 if BLOSUM45 or PAM250 data is missing. |
| **Discussion Questions & Critical Viva** | 2.0 | Award 0.4 marks per question for rigorous answers (E-value math, twilight zone). |
| **Total** | **10.0** | |
