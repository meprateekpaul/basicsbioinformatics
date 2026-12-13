# Lecture 19 — Gene-Finding Software II: Eukaryotes and Evaluation

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Software programs for finding genes  
**Primary Learning Outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.  
**Teaching week:** 6 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Why Eukaryotes Are Harder
================================================================================
  E. coli K-12: coding fraction 0.86, no introns
  human TP53:  coding fraction 0.06, 10 introns, intron 1 = 10.7 kb
  human genome: ~1.5 % protein-coding

Speaker Bullets:
* Genes are split, sparse and surrounded by repeats.
* Splice sites are short, degenerate signals.
```

```
================================================================================
SLIDE 2: The Parts a Model Must Recognise
================================================================================
  promoter - 5'UTR - [initial exon] - intron - [internal exon]... - [terminal exon] - 3'UTR - poly(A)
  signals: start ATG (Kozak), donor GT, acceptor AG, branch point, stop, AATAAA

Speaker Bullets:
* Exon types differ: initial (ATG to donor), internal (acceptor to donor),
  terminal (acceptor to stop), single-exon genes.
```

```
================================================================================
SLIDE 3: GENSCAN
================================================================================
* Burge and Karlin (1997): generalised hidden Markov model.
* States for exon types, introns in three phases, intergenic, UTRs, promoter.
* Predicts the most probable parse of a genomic sequence into genes.

Speaker Bullets:
* Good at exons, weaker at complete gene structures; over-predicts genes
  in large genomes.
```

```
================================================================================
SLIDE 4: AUGUSTUS and Evidence Integration
================================================================================
* AUGUSTUS (Stanke): GHMM trained per species; accepts "hints" from
  RNA-seq alignments and protein alignments.
* BRAKER: trains AUGUSTUS/GeneMark automatically with RNA-seq or proteins.
* MAKER, EVidenceModeler: combine several predictors and evidence.

Speaker Bullets:
* Today, eukaryotic annotation is evidence-led; ab-initio fills gaps.
```

```
================================================================================
SLIDE 5: Measuring Accuracy
================================================================================
  sensitivity Sn = TP / (TP + FN)    (real features found)
  specificity Sp = TP / (TP + FP)    (gene-finding usage; = PPV)
  levels: nucleotide, exon, whole gene

Speaker Bullets:
* Burset and Guigo (1996) introduced these measures for gene finders.
* Accuracy falls from nucleotide (~90 %+) to exon to complete gene level.
```

```
================================================================================
SLIDE 6: Worked Comparison: LEE Contig (U03_P1)
================================================================================
  20-kb O157:H7 contig, 18 RefSeq CDS
  GLIMMER (whole-genome model): 18 predicted, 16 TP -> Sn 0.889, Sp 0.889
  Prodigal (-p meta on contig):  22 predicted, 18 TP -> Sn 1.000, Sp 0.818

Speaker Bullets:
* The LEE island has lower GC (horizontally acquired); a model trained on
  the whole genome scores its genes lower.
```

```
================================================================================
SLIDE 7: Common Errors of Gene Finders
================================================================================
* Wrong start codon (most common in bacteria).
* Missed short genes; fused or split genes.
* False genes on the opposite strand of real genes (shadows).
* Pseudogenes predicted as genes; atypical (foreign) genes missed.

Speaker Bullets:
* Evaluation against a curated reference shows which error dominates.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Eukaryotic gene finding needs splice-site and exon-type models (GHMMs).
* Evidence from RNA-seq and proteins now leads annotation.
* Accuracy: sensitivity and specificity at nucleotide, exon and gene level.

Speaker Bullets:
* Quiz 2 (gene finding) this week; notebook U03_Q1 is a self-test.
```

---

## Detailed Comprehensive Technical Notes

### 1. The eukaryotic problem

Eukaryotic protein-coding genes are split into exons, separated by introns that can be tens of kilobases long, and they occupy a small fraction of the genome (about 1.5 % of human DNA is coding). The signals that mark exon boundaries are short: the donor site is GT plus a weak consensus (MAG|GURAGU), the acceptor site AG preceded by a polypyrimidine tract. Many sequences match these consensus patterns by chance.

### 2. Generalised hidden Markov models

GENSCAN (Burge and Karlin 1997) models a genomic sequence as produced by a series of hidden states: intergenic region, promoter, 5′ UTR, initial exon, intron (in each of three phases relative to the reading frame), internal exon, terminal exon, single-exon gene, 3′ UTR and poly(A) signal. Each state emits sequence of a certain length distribution and composition. The Viterbi algorithm finds the most probable path, which is the predicted gene structure. AUGUSTUS uses a similar model with better intron length modelling and accepts external **hints** (for example, an intron confirmed by RNA-seq split reads).

### 3. Evidence-based annotation

Pipelines such as BRAKER, MAKER and the NCBI and Ensembl pipelines align RNA-seq reads, assembled transcripts and proteins from related species to the genome and combine them with ab-initio predictions. Each final model is supported by evidence wherever possible. Annotation edit distance and BUSCO completeness are used to judge results.

### 4. Accuracy measures

Burset and Guigó (1996) defined sensitivity Sn = TP/(TP + FN) and specificity Sp = TP/(TP + FP) at the nucleotide and exon levels. Note that this "specificity" is the positive predictive value of statistics, not TN/(TN + FP). In bacteria, gene-level evaluation by matching stop codons is standard; start codons are evaluated separately.

### 5. Results from the course

| Data | Tool | Predicted | TP | Sn | Sp (PPV) |
|---|---|---|---|---|---|
| K-12 genome | GLIMMER 3.02 | 4,397 | 4,055 | 0.945 | 0.922 |
| K-12 genome | Prodigal 2.6.3 | 4,319 | 4,119 | 0.960 | 0.954 |
| LEE contig (20 kb) | GLIMMER 3.02 | 18 | 16 | 0.889 | 0.889 |
| LEE contig (20 kb) | Prodigal 2.6.3 (meta) | 22 | 18 | 1.000 | 0.818 |

---

## Worked Example: Exon-Level Evaluation

A predictor reports 5 exons for a gene with 4 real exons. Exons 1, 2 and 4 match exactly; predicted exon 3 overlaps real exon 3 but ends 12 bp early; predicted exon 5 lies in an intron.

**Step 1.** Exact exon matches (TP) = 3. Real exons not found exactly (FN) = 1. Predicted exons wrong (FP) = 2.  
**Step 2.** Exon Sn = 3/4 = 0.75; exon Sp = 3/5 = 0.60.  
**Step 3.** The whole gene is wrong at gene level, though most nucleotides are correct: nucleotide-level accuracy would be high.

---

## Formative In-Class Checks

### Question 1
List the four exon types a GHMM gene finder distinguishes.  
**Answer:** Initial, internal, terminal and single-exon (intronless) genes.

### Question 2
What is a "hint" in AUGUSTUS?  
**Answer:** External evidence, such as an RNA-seq split-read intron or a protein alignment, that raises the probability of a matching gene structure.

### Question 3
Why did GLIMMER miss two genes of the LEE contig while Prodigal found them?  
**Answer:** GLIMMER's model was trained on the whole O157:H7 genome; LEE genes are horizontally acquired with different composition and score low. Prodigal in metagenomic mode chose a model matching the contig's composition (but made more false predictions).
