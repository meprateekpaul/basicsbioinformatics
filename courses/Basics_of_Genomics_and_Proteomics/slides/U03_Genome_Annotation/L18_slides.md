---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 18: Gene-Finding Software I: Prokaryotes (GLIMMER and Prodigal)"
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
# Lecture 18 — Gene-Finding Software I: Prokaryotes (GLIMMER and Prodigal)
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.


---

## Slide 1: Signals and Content

```text
  signals: start codon, ribosome-binding site (Shine-Dalgarno, AGGAGG),
           stop codon, promoters and terminators
  content: codon usage, hexamer frequencies, GC3 periodicity
```

**Speaker notes:**
* ORF length alone ignores what coding DNA "looks like".
* Gene finders score content inside the ORF and signals at its edges.

<!--
* ORF length alone ignores what coding DNA "looks like".
* Gene finders score content inside the ORF and signals at its edges.
-->


---

## Slide 2: Coding DNA Has Statistics

```text
* Codon usage bias: E. coli uses CTG for ~50 % of leucines, CTA for ~4 %.
* Period-3 pattern: base composition differs by codon position.
* A model trained on known genes scores how "gene-like" each frame is.
```

**Speaker notes:**
* Highly expressed genes have the strongest bias (matched to abundant tRNAs).

<!--
* Highly expressed genes have the strongest bias (matched to abundant tRNAs).
-->


---

## Slide 3: Markov Models in Outline

```text
* A k-th order Markov model gives P(next base | previous k bases).
* Train one model per codon position on coding DNA; another on non-coding.
* Score = log [ P(seq | coding) / P(seq | non-coding) ].
```

**Speaker notes:**
* Higher k captures more context but needs more training data.
* No mathematics required here: the idea is "compare two probabilities".

<!--
* Higher k captures more context but needs more training data.
* No mathematics required here: the idea is "compare two probabilities".
-->


---

## Slide 4: GLIMMER's Interpolated Markov Model (IMM / ICM)

```text
* Uses long contexts (up to 8th order) where data are plentiful, short
  contexts where they are not, and blends them ("interpolates").
* GLIMMER3 uses an interpolated context model (ICM).
* Trained on the genome itself: no external training set needed.
```

**Speaker notes:**
* GLIMMER: Salzberg, Delcher, Kasif and White (1998); GLIMMER3: Delcher et al. (2007).

<!--
* GLIMMER: Salzberg, Delcher, Kasif and White (1998); GLIMMER3: Delcher et al. (2007).
-->


---

## Slide 5: The GLIMMER3 Workflow (Practical S04)

```text
  long-orfs -n -t 1.15 genome.fasta run.longorfs
  extract -t genome.fasta run.longorfs > run.train
  build-icm -r run.icm < run.train
  glimmer3 -o50 -g110 -t30 genome.fasta run.icm run
```

**Speaker notes:**
* long-orfs picks long non-overlapping ORFs as a training set.
* -o50 max overlap (bp), -g110 min gene length, -t30 score threshold.
* Output run.predict: orfID start end frame score.

<!--
* long-orfs picks long non-overlapping ORFs as a training set.
* -o50 max overlap (bp), -g110 min gene length, -t30 score threshold.
* Output run.predict: orfID start end frame score.
-->


---

## Slide 6: Prodigal

```text
* Hyatt et al. (2010): dynamic programming over all start/stop pairs.
* Learns RBS motif, start-codon usage and coding statistics from the genome.
* Metagenomic mode (-p meta) uses pre-trained models for short sequences.
```

**Speaker notes:**
* Prodigal runs inside Prokka and Bakta.
* Better start-codon calls than GLIMMER because it models the RBS.

<!--
* Prodigal runs inside Prokka and Bakta.
* Better start-codon calls than GLIMMER because it models the RBS.
-->


---

## Slide 7: Results on the Course Genomes (U03_C2)

```text
  genome   tool       predicted  TP    sensitivity  PPV
  lambda   GLIMMER        64     59      0.831      0.922
  lambda   Prodigal       62     62      0.873      1.000
  K-12     GLIMMER     4,397  4,055      0.945      0.922
  K-12     Prodigal    4,319  4,119      0.960      0.954

  start agreement on K-12: GLIMMER 75.4 %, Prodigal 94.2 %
```

**Speaker notes:**
* Real outputs of GLIMMER 3.02 and Prodigal 2.6.3 (data/expected/).
* Lambda is too short to train on; pre-trained models help.

<!--
* Real outputs of GLIMMER 3.02 and Prodigal 2.6.3 (data/expected/).
* Lambda is too short to train on; pre-trained models help.
-->


---

## Slide 8: Summary

```text
* Gene finders combine content (codon statistics) and signals (RBS, starts).
* GLIMMER3: self-trained interpolated context models.
* Prodigal: dynamic programming with RBS and start models.
* Both exceed 0.9 sensitivity on E. coli; starts remain the hard part.
```

**Speaker notes:**
* Practical S04 runs both; S05 evaluates them.

<!--
* Practical S04 runs both; S05 evaluates them.
-->
