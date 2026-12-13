---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 01: What Is Genomics"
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
# Lecture 01 — What Is Genomics
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: From Genes to Genomes

```text
Topic: What changes when we study all the DNA at once

[Visual: left, one gene on a plasmid map (lacZ); right, the circular map of the
 whole E. coli K-12 chromosome, 4,641,652 bp, with 4,290 protein-coding genes]
```

**Speaker notes:**
* Genetics studies one gene at a time: mutate it, observe the phenotype.
* Genomics studies the complete DNA content of an organism, and all its genes,
  together.
* The change is one of scale and of question: not "what does this gene do?"
  but "what does this organism encode, and how is it arranged?"

<!--
* Genetics studies one gene at a time: mutate it, observe the phenotype.
* Genomics studies the complete DNA content of an organism, and all its genes,
  together.
* The change is one of scale and of question: not "what does this gene do?"
  but "what does this organism encode, and how is it arranged?"
-->


---

## Slide 2: Definitions We Will Use All Semester

```text
Topic: Genome, gene, transcriptome, proteome

* Genome: the complete set of DNA (or RNA, for some viruses) of an organism,
  including organelle and plasmid DNA.
* Gene: a DNA segment that is transcribed into a functional RNA or protein,
  with its regulatory sequences.
* Transcriptome: all RNA molecules present in a cell at a given time.
* Proteome: all proteins present in a cell, tissue or organism at a given time.
```

**Speaker notes:**
* The genome is (almost) fixed for an individual; transcriptome and proteome
  change with cell type and conditions.
* Units 1 and 3 study the genome, Unit 4 the transcriptome, Unit 2 the proteome.

<!--
* The genome is (almost) fixed for an individual; transcriptome and proteome
  change with cell type and conditions.
* Units 1 and 3 study the genome, Unit 4 the transcriptome, Unit 2 the proteome.
-->


---

## Slide 3: Milestones in Genome Sequencing

```text
Topic: Fifty years from one phage to every species

  1977  phage phiX174         5,386 nt     first DNA genome (Sanger)
  1982  phage lambda         48,502 bp
  1995  Haemophilus influenzae  1.83 Mb    first free-living cell (shotgun)
  1996  Saccharomyces cerevisiae 12 Mb     first eukaryote
  1997  E. coli K-12 MG1655   4.64 Mb
  1998  Caenorhabditis elegans  100 Mb     first animal
  2001  Human draft            ~3.1 Gb      (finished 2004; gapless T2T 2022)
```

**Speaker notes:**
* Each step needed a new method: Sanger sequencing, whole-genome shotgun
  assembly, then (after 2005) massively parallel sequencing.
* Sequencing a bacterium now costs less than a lab practical's reagents.

<!--
* Each step needed a new method: Sanger sequencing, whole-genome shotgun
  assembly, then (after 2005) massively parallel sequencing.
* Sequencing a bacterium now costs less than a lab practical's reagents.
-->


---

## Slide 4: Structural, Functional and Comparative Genomics

```text
Topic: The three questions of the field

* Structural genomics (of the genome): sequence, assemble, map genes.
* Functional genomics: what do the genes do? (expression, knockouts, proteins)
* Comparative genomics: what differs between related genomes, and why?
```

**Speaker notes:**
* "Structural genomics" is also used for determining protein structures on a
  genome scale (Lecture 24); context makes the meaning clear.
* Every practical in this course belongs to one of these three activities.

<!--
* "Structural genomics" is also used for determining protein structures on a
  genome scale (Lecture 24); context makes the meaning clear.
* Every practical in this course belongs to one of these three activities.
-->


---

## Slide 5: The Data: Where Genomes Live

```text
Topic: Records you will open in Practical S01

* NCBI Nucleotide: RefSeq records such as NC_000913.3 (E. coli K-12)
* NCBI Assembly / Datasets: GCF_000005845.2 with statistics and annotation
* Ensembl, UCSC: eukaryotic genome browsers
* Annotation: CDS, rRNA, tRNA features with coordinates and products
```

**Speaker notes:**
* NC_ = RefSeq complete genomic molecule; GCF_ = RefSeq assembly.
* The version number after the dot changes when the sequence changes.

<!--
* NC_ = RefSeq complete genomic molecule; GCF_ = RefSeq assembly.
* The version number after the dot changes when the sequence changes.
-->


---

## Slide 6: The Course Thread

```text
Topic: One organism pair all semester

  lambda (48.5 kb)  -> first runs of every tool, live in notebooks
  E. coli K-12      -> main genome: gene finding, BLAST, GO, KEGG, GEO data
  E. coli O157:H7   -> pathogen for comparison: what does it have extra?
  human HBB, TP53   -> exons and introns
```

**Speaker notes:**
* K-12 MG1655 is a harmless laboratory strain; O157:H7 Sakai caused a large
  food-borne outbreak in Japan in 1996.
* The question "what makes O157:H7 a pathogen?" is answered in Lecture 23.

<!--
* K-12 MG1655 is a harmless laboratory strain; O157:H7 Sakai caused a large
  food-borne outbreak in Japan in 1996.
* The question "what makes O157:H7 a pathogen?" is answered in Lecture 23.
-->


---

## Slide 7: Teaching Order

```text
Topic: Why Unit 3 comes before Unit 2

  Weeks 1-4   Unit 1  genome organisation
  Weeks 4-9   Unit 3  annotation and gene function
  Weeks 9-12  Unit 2  proteome and proteomics tools
  Weeks 13-15 Unit 4  expression profiling
```

**Speaker notes:**
* The practicals are mostly genome annotation and need that theory early.
* Proteomics then leads straight into expression profiling.

<!--
* The practicals are mostly genome annotation and need that theory early.
* Proteomics then leads straight into expression profiling.
-->


---

## Slide 8: Summary

```text
* Genomics studies whole genomes rather than single genes.
* Genome, transcriptome, proteome: fixed, then increasingly dynamic.
* Sequencing went from 5 kb (1977) to complete human (2022).
* Our thread: lambda -> E. coli K-12 -> O157:H7, plus two human genes.
```

**Speaker notes:**
* Next lecture: how big are genomes, and how do we measure them?

<!--
* Next lecture: how big are genomes, and how do we measure them?
-->
