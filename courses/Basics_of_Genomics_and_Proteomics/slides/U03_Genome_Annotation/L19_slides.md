---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 19: Gene-Finding Software II: Eukaryotes and Evaluation"
footer: "Basics of Genomics & Proteomics · B.Tech. Bioinformatics, Semester III"
style: |
  section {
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    padding: 30px;
    background: #0f172a;
    color: #f8fafc;
  }
  h1, h2, h3 {
    color: #38bdf8;
  }
  pre {
    background: #020617;
    color: #a5f3fc;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 12px;
    font-size: 14px;
  }
  footer, header {
    font-size: 11px;
    color: #64748b;
  }
---

<!-- _class: lead -->
# Lecture 19 — Gene-Finding Software II: Eukaryotes and Evaluation
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.


---

## Slide 1: Why Eukaryotes Are Harder

```text
  E. coli K-12: coding fraction 0.86, no introns
  human TP53:  coding fraction 0.06, 10 introns, intron 1 = 10.7 kb
  human genome: ~1.5 % protein-coding
```

**Speaker notes:**
* Genes are split, sparse and surrounded by repeats.
* Splice sites are short, degenerate signals.

<!--
* Genes are split, sparse and surrounded by repeats.
* Splice sites are short, degenerate signals.
-->


---

## Slide 2: The Parts a Model Must Recognise

```text
  promoter - 5'UTR - [initial exon] - intron - [internal exon]... - [terminal exon] - 3'UTR - poly(A)
  signals: start ATG (Kozak), donor GT, acceptor AG, branch point, stop, AATAAA
```

**Speaker notes:**
* Exon types differ: initial (ATG to donor), internal (acceptor to donor),
  terminal (acceptor to stop), single-exon genes.

<!--
* Exon types differ: initial (ATG to donor), internal (acceptor to donor),
  terminal (acceptor to stop), single-exon genes.
-->


---

## Slide 3: GENSCAN

```text
* Burge and Karlin (1997): generalised hidden Markov model.
* States for exon types, introns in three phases, intergenic, UTRs, promoter.
* Predicts the most probable parse of a genomic sequence into genes.
```

**Speaker notes:**
* Good at exons, weaker at complete gene structures; over-predicts genes
  in large genomes.

<!--
* Good at exons, weaker at complete gene structures; over-predicts genes
  in large genomes.
-->


---

## Slide 4: AUGUSTUS and Evidence Integration

```text
* AUGUSTUS (Stanke): GHMM trained per species; accepts "hints" from
  RNA-seq alignments and protein alignments.
* BRAKER: trains AUGUSTUS/GeneMark automatically with RNA-seq or proteins.
* MAKER, EVidenceModeler: combine several predictors and evidence.
```

**Speaker notes:**
* Today, eukaryotic annotation is evidence-led; ab-initio fills gaps.

<!--
* Today, eukaryotic annotation is evidence-led; ab-initio fills gaps.
-->


---

## Slide 5: Measuring Accuracy

```text
  sensitivity Sn = TP / (TP + FN)    (real features found)
  specificity Sp = TP / (TP + FP)    (gene-finding usage; = PPV)
  levels: nucleotide, exon, whole gene
```

**Speaker notes:**
* Burset and Guigo (1996) introduced these measures for gene finders.
* Accuracy falls from nucleotide (~90 %+) to exon to complete gene level.

<!--
* Burset and Guigo (1996) introduced these measures for gene finders.
* Accuracy falls from nucleotide (~90 %+) to exon to complete gene level.
-->


---

## Slide 6: Worked Comparison: LEE Contig (U03_P1)

```text
  20-kb O157:H7 contig, 18 RefSeq CDS
  GLIMMER (whole-genome model): 18 predicted, 16 TP -> Sn 0.889, Sp 0.889
  Prodigal (-p meta on contig):  22 predicted, 18 TP -> Sn 1.000, Sp 0.818
```

**Speaker notes:**
* The LEE island has lower GC (horizontally acquired); a model trained on
  the whole genome scores its genes lower.

<!--
* The LEE island has lower GC (horizontally acquired); a model trained on
  the whole genome scores its genes lower.
-->


---

## Slide 7: Common Errors of Gene Finders

```text
* Wrong start codon (most common in bacteria).
* Missed short genes; fused or split genes.
* False genes on the opposite strand of real genes (shadows).
* Pseudogenes predicted as genes; atypical (foreign) genes missed.
```

**Speaker notes:**
* Evaluation against a curated reference shows which error dominates.

<!--
* Evaluation against a curated reference shows which error dominates.
-->


---

## Slide 8: Summary

```text
* Eukaryotic gene finding needs splice-site and exon-type models (GHMMs).
* Evidence from RNA-seq and proteins now leads annotation.
* Accuracy: sensitivity and specificity at nucleotide, exon and gene level.
```

**Speaker notes:**
* Quiz 2 (gene finding) this week; notebook U03_Q1 is a self-test.

<!--
* Quiz 2 (gene finding) this week; notebook U03_Q1 is a self-test.
-->
