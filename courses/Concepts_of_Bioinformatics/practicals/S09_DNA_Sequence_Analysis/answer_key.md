# Instructor Answer Key & Evaluation Manual: Practical 09 (DNA Sequence Analysis)

**Course Code:** CBBI-501 / CBBI-502  
**Session:** S09 (Syllabus Practical P7)  
**Curriculum Topic:** Analyzing DNA Sequences: ORFfinder, EMBOSS, and RepeatMasker  

---

## 1. Expected Outputs & Reference Solutions

### Table 9.1: ORFfinder Prediction Summary for Human *HBB* mRNA (`NM_000518.5`) (Completed)
*(Tested with ATG start codon only, standard genetic code, minimal length 75 nt).*

| ORF Rank | Reading Frame ($+1$ to $-3$) | Start Coordinate | Stop Coordinate | Length (nt) | Length (aa) | Matches Curated Protein? (Yes/No) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **ORF 1 (Primary)** | `+3` (or `+1` relative to start) | 51 | 494 | 444 | 147 | Yes (`NP_000509.1`, 100% identity) |
| **ORF 2** | `+1` | 115 | 234 | 120 | 39 | No (out-of-frame ORF overlapping the CDS) |
| **ORF 3** | `+1` | 241 | 318 | 78 | 25 | No (out-of-frame ORF overlapping the CDS) |
| **ORF 4** | — | — | — | — | — | None: no further ORF of 75 nt or more on either strand |

*Computed for NM_000518.5 (628 bp) by a six-frame scan using the first ATG after each stop codon; lengths in nt include the stop codon. No ORF of 75 nt or more lies on the minus strand.*

### Table 9.2: EMBOSS `geecee` and `cusp` Codon Usage Profile for *HBB* CDS (Completed)
*(Calculated from `hbb_human_cds.fasta`, 444 nt, 147 codons).*

| Amino Acid | Codon | Total Count in HBB | Frequency per 1000 | Fraction (Relative Synonymous Usage) |
|---|:---:|:---:|:---:|:---:|
| **Valine (Val)** | `GTG` | 13 | 87.8 | 0.722 (72.2% of Val codons) |
| (Total Val = 18) | `GTC` | 2 | 13.5 | 0.111 |
| | `GTT` | 3 | 20.3 | 0.167 |
| | `GTA` | 0 | 0.0 | 0.000 |
| **Glutamic Acid (Glu)** | `GAG` | 6 | 40.5 | 0.750 (75.0% of Glu codons) |
| (Total Glu = 8) | `GAA` | 2 | 13.5 | 0.250 |
| **Leucine (Leu)** | `CTG` | 15 | 101.4 | 0.833 (83.3% of Leu codons) |
| (Total Leu = 18) | `CTC` | 3 | 20.3 | 0.167 |
| Overall % GC (mRNA) | — | — | — | **51.27%** (322 GC / 628 nt; `geecee` prints 0.51) |
| Overall % GC (CDS) | — | — | — | **56.08%** (249 GC / 444 nt; `geecee` prints 0.56) |

*Frequencies are per 1000 codons over 148 codons (147 + stop), as `cusp` reports them. Values are real EMBOSS 6.6.0 output for `data/sequences/hbb_human_cds.fasta` (NM_000518.5:51-494).*

---

## 2. Sample EMBOSS `cusp` Output Fragment

```
#CdsCount: 1

#Coding GC 56.08%
#1st letter GC 66.22%
#2nd letter GC 36.49%
#3rd letter GC 65.54%

#Codon AA Fraction Frequency Number
...
GAA    E     0.250    13.514      2
GAG    E     0.750    40.541      6
...
CTA    L     0.000     0.000      0
CTC    L     0.167    20.270      3
CTG    L     0.833   101.351     15
CTT    L     0.000     0.000      0
...
TTA    L     0.000     0.000      0
TTG    L     0.000     0.000      0
...
GTA    V     0.000     0.000      0
GTC    V     0.111    13.514      2
GTG    V     0.722    87.838     13
GTT    V     0.167    20.270      3
```
*(Excerpt of `cusp -sequence hbb_human_cds.fasta` output, EMBOSS 6.6.0; `...` marks omitted rows; `cusp` lists codons grouped by amino acid.)*

---

## 3. Model Answers to Discussion Questions

### Q1. Biological Significance of 5' and 3' UTRs
- **Model Answer:** Although the untranslated regions do not encode amino acid residues, they are vital regulatory elements for eukaryotic gene expression:
  - **5' UTR (bases 1–50):** Contains the $m^7G$ cap-binding recognition region, mediates 40S ribosomal subunit recruitment, and harbors the Kozak translation initiation consensus sequence. It also shields the mRNA from 5' exonucleolytic degradation.
  - **3' UTR (bases 495–628, 134 bp):** Contains the polyadenylation recognition hexanucleotide motif (`AATAAA`, bases 602–607), governs mRNA cytoplasmic half-life and stability, regulates nucleocytoplasmic transport, and serves as binding targets for regulatory microRNAs (miRNAs) and RNA-binding proteins that modulate translation efficiency.

### Q2. Kozak Consensus Context
- **Model Answer:** In human *HBB*, the nucleotide sequence flanking the initiation codon at base 51 is `...caccatgG...`. This matches the canonical eukaryotic **Kozak consensus sequence**:
  $$\text{(gcc)gccRccAUGG}$$
  where the most critical consensus positions are a purine ($R$, typically **A**) at position $-3$ relative to the start codon and a **G** at position $+4$ (immediately following the ATG). The scanning 40S ribosomal pre-initiation complex recognizes this optimal Kozak context to pause scanning and initiate translation at this specific AUG, avoiding initiation at downstream spurious ATG triplets.

### Q3. Translational Selection and Codon Bias
- **Model Answer:** Hemoglobin beta is expressed at astronomical levels in developing erythroblasts (accounting for $>95\%$ of all soluble cytosolic protein synthesized). To maintain high translational efficiency and avoid ribosomal stalling, natural selection favors **translationally optimal codons** that correspond to the most abundant isoacceptor tRNA species in the human cytoplasm. In humans, tRNAs recognizing `CTG` (Leu) and `GTG` (Val) have higher cellular copy numbers and faster elongation kinetics than those for `CTA` or `GTA`. The strong enrichment for GC-ending codons ($72.2\%$ `GTG`, $83.3\%$ `CTG`) is a direct hallmark of translational selection for speed, energy efficiency, and low missense error rates.

### Q4. Overlapping Reading Frames in Viruses
- **Model Answer:** Because bacteriophages are packaged into tiny rigid icosahedral protein capsids with strict physical packaging volume limits, they cannot expand their genome size. By shifting reading frames ($+1$ vs. $+2$), two completely distinct proteins (such as Gene A and Gene B in $\Phi$X174) can be encoded by the exact same stretch of DNA. However, this creates extreme **evolutionary constraint (pleiotropy)**: a single base mutation affects both reading frames simultaneously. A synonymous (silent) third-base mutation in Gene A will often cause a non-synonymous (deleterious missense) mutation in the first or second codon position of Gene B, severely restricting evolutionary sequence drift.

### Q5. RepeatMasker in NGS Pipelines
- **Model Answer:** Over 50% of the human genome consists of repetitive retrotransposons (Alu elements, LINE-1, LTRs) and simple sequence repeats. If left unmasked during *de novo* genome assembly, short NGS reads derived from thousands of distinct repeat loci across different chromosomes will collapse into massive, erroneous, high-coverage chimeric contigs. In BLAST searches, unmasked repeats cause "combinatorial search explosions," returning tens of thousands of meaningless hits to unrelated genomic loci containing the same transposon family. Masking repeats with RepeatMasker directs assemblers and search engines to focus exclusively on unique, informative sequence regions.

---

## 4. Solution to Extension / Challenge Task

### Relative Synonymous Codon Usage (RSCU) for Valine in *HBB* CDS
- Total Valine codons = $13 + 2 + 3 + 0 = 18$.
- Number of synonymous codons for Val ($n_i$) = 4.
- Expected count if all codons were used equally = $18 / 4 = 4.5$.

$$\text{RSCU} = \frac{\text{Observed Count}}{4.5}$$

1. $\text{RSCU}(\text{GTG}) = \frac{13}{4.5} \approx \mathbf{2.89}$ (Very strong positive bias / high preference)
2. $\text{RSCU}(\text{GTC}) = \frac{2}{4.5} \approx \mathbf{0.44}$ (Avoidance)
3. $\text{RSCU}(\text{GTT}) = \frac{3}{4.5} \approx \mathbf{0.67}$ (Mild avoidance)
4. $\text{RSCU}(\text{GTA}) = \frac{0}{4.5} = \mathbf{0.00}$ (Never used in HBB)

**Interpretation:** An RSCU of 2.89 indicates that `GTG` is used almost three times more frequently than expected under uniform random synonymous codon usage, proving intense translational selection.

---

## 5. Rubric & Marking Scheme

| Metric | Max Marks | Deduction Guidelines |
|---|:---:|---|
| **Pre-lab & ORF Prediction** | 2.0 | Deduct 0.5 if student fails to locate the primary 51..494 ORF in Frame +3. |
| **EMBOSS Tool Execution** | 4.0 | Deduct 1.0 if GC content calculation or cusp codon table is missing. |
| **Observation Tables & Accuracy** | 2.0 | Deduct 0.5 for missing codons or inaccurate percentage calculations. |
| **Discussion Questions & Critical Viva** | 2.0 | Award 0.4 marks per question for rigorous answers (Kozak context, codon bias). |
| **Total** | **10.0** | |
