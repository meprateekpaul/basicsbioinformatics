---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 30: Applications of Genome Analysis and Genomics; Course Wrap-up"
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
# Lecture 30 — Applications of Genome Analysis and Genomics; Course Wrap-up
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: Medicine I - Disease Genes

```text
* Mendelian disease genes: positional cloning (CFTR 1989) -> exome and
  genome sequencing in diagnosis today.
* Common disease: genome-wide association studies (GWAS).
```

**Speaker notes:**
* Clinical exome/genome sequencing diagnoses a substantial fraction of
  rare-disease patients who had no diagnosis before.

<!--
* Clinical exome/genome sequencing diagnoses a substantial fraction of
  rare-disease patients who had no diagnosis before.
-->


---

## Slide 2: Medicine II - Pharmacogenomics and Cancer

```text
* Variants in drug-metabolising genes (CYP2C19, CYP2D6, TPMT) change dose
  or drug choice.
* Tumour sequencing finds actionable mutations (EGFR, BRAF V600E).
* Expression signatures classify tumours (breast cancer subtypes).
```

**Speaker notes:**
* Links to CBBI-612 (Clinical Bioinformatics).

<!--
* Links to CBBI-612 (Clinical Bioinformatics).
-->


---

## Slide 3: Pathogen Genomics

```text
* Outbreak tracing by whole-genome SNP comparison (E. coli O157:H7,
  Salmonella, M. tuberculosis).
* Resistance gene detection from genomes.
* SARS-CoV-2 variant surveillance.
```

**Speaker notes:**
* The K-12 vs O157:H7 comparison of Lecture 23 is the same toolkit.

<!--
* The K-12 vs O157:H7 comparison of Lecture 23 is the same toolkit.
-->


---

## Slide 4: Agriculture

```text
* Marker-assisted selection and genomic selection in crops and livestock.
* Rice and wheat genomes: disease-resistance and yield genes.
* Genome editing targets chosen from genome annotation.
```

**Speaker notes:**
* Polyploid crops (wheat, 14.6 Gb) needed long-read assemblies.

<!--
* Polyploid crops (wheat, 14.6 Gb) needed long-read assemblies.
-->


---

## Slide 5: Evolution

```text
* Comparative genomics dates duplications and gene losses.
* Ancient DNA: Neanderthal genome and admixture in modern humans.
* Genome reduction in endosymbionts (Buchnera, Lecture 6).
```

**Speaker notes:**
* Unit 1's genome sizes and Unit 3's orthologs are evolutionary data.

<!--
* Unit 1's genome sizes and Unit 3's orthologs are evolutionary data.
-->


---

## Slide 6: Metagenomics

```text
* Sequence DNA from a whole community without culture.
* Gene finding with Prodigal -p meta on short contigs (as for lambda, LEE).
* Human gut microbiome, ocean surveys, soil.
```

**Speaker notes:**
* Metagenome-assembled genomes now outnumber cultured reference genomes
  for many lineages.

<!--
* Metagenome-assembled genomes now outnumber cultured reference genomes
  for many lineages.
-->


---

## Slide 7: The Course in One Pipeline

```text
  genome organisation (U1) -> sequence -> assemble -> find genes (U3) ->
  assign function (U3) -> compare (U3) -> measure proteins (U2) and
  transcripts (U4) -> biology
```

**Speaker notes:**
* Every step has a wet-lab measurement behind it and a confidence to report.

<!--
* Every step has a wet-lab measurement behind it and a confidence to report.
-->


---

## Slide 8: Where Next

```text
  CBBI-507 Computational Analysis of Biomolecules
  CBBI-508 Biological Databases
  CBBI-615 Next Generation Sequencing
  CBBI-612 Clinical Bioinformatics
```

**Speaker notes:**
* Mini-project due this week; practical exam in session 15.

<!--
* Mini-project due this week; practical exam in session 15.
-->
