---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 15: From Sequencing to Annotation"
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
# Lecture 15 — From Sequencing to Annotation
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.


---

## Slide 1: From Reads to a Genome

```text
  DNA -> fragments -> reads -> overlaps -> contigs -> scaffolds -> finished genome
```

**Speaker notes:**
* A sequencer reads short pieces; the genome must be reconstructed.
* Annotation can only start once there is an assembly.

<!--
* A sequencer reads short pieces; the genome must be reconstructed.
* Annotation can only start once there is an assembly.
-->


---

## Slide 2: Sequencing Technologies in Outline

```text
  Sanger (1977-)          ~800 bp reads, very accurate, low throughput
  Illumina (2006-)        100-300 bp reads, billions per run, ~0.1 % error
  PacBio HiFi, Nanopore   10-100+ kb reads; HiFi >99.9 % accurate
```

**Speaker notes:**
* Detail is left to CBBI-615 (Next Generation Sequencing).
* Long reads span repeats and now give complete bacterial genomes routinely.

<!--
* Detail is left to CBBI-615 (Next Generation Sequencing).
* Long reads span repeats and now give complete bacterial genomes routinely.
-->


---

## Slide 3: Assembly

```text
* Overlap-layout-consensus (Sanger, long reads) or de Bruijn graphs (short reads).
* Contig: continuous assembled sequence. Scaffold: contigs ordered with gaps (N).
* Quality: N50, number of contigs, completeness (BUSCO / CheckM).
```

**Speaker notes:**
* Repeats longer than the reads break contigs (Lecture 4).
* N50: half of the assembly is in contigs of at least this length.

<!--
* Repeats longer than the reads break contigs (Lecture 4).
* N50: half of the assembly is in contigs of at least this length.
-->


---

## Slide 4: Coverage

```text
  coverage C = (number of reads x read length) / genome size

  E. coli 4.64 Mb, 2 million reads x 150 bp -> C = 65x
```

**Speaker notes:**
* Lander-Waterman: fraction of genome not covered ~ e^(-C).
* At 65x virtually every base is covered; gaps come from repeats and bias.

<!--
* Lander-Waterman: fraction of genome not covered ~ e^(-C).
* At 65x virtually every base is covered; gaps come from repeats and bias.
-->


---

## Slide 5: What Annotation Means

```text
  structural annotation: where are the genes, exons, RNAs, repeats?
  functional annotation: what does each product do?
```

**Speaker notes:**
* Structural: ORFs, gene finders, tRNA/rRNA finders (Lectures 16-19).
* Functional: similarity, domains, GO, pathways (Lectures 20-22).

<!--
* Structural: ORFs, gene finders, tRNA/rRNA finders (Lectures 16-19).
* Functional: similarity, domains, GO, pathways (Lectures 20-22).
-->


---

## Slide 6: Annotation Pipelines

```text
  NCBI PGAP      RefSeq prokaryotes (GeneMarkS-2 + protein evidence)
  Prokka/Bakta   fast local bacterial annotation (Prodigal inside)
  Ensembl, NCBI Eukaryotic, BRAKER   eukaryotes with RNA-seq evidence
```

**Speaker notes:**
* Every pipeline combines ab-initio prediction with evidence from known
  proteins and transcripts.

<!--
* Every pipeline combines ab-initio prediction with evidence from known
  proteins and transcripts.
-->


---

## Slide 7: The Product: a Feature Table

```text
  locus_tag  gene  type  start  end  strand  product
  b0002      thrA  CDS   337    2799  +      fused aspartate kinase/homoserine dehydrogenase 1
  b0008      talB  CDS   8238   9191  +      transaldolase B
```

**Speaker notes:**
* The course data has such tables for eight genomes (data/annotation/).
* Practicals S03-S08 rebuild part of this table from raw sequence.

<!--
* The course data has such tables for eight genomes (data/annotation/).
* Practicals S03-S08 rebuild part of this table from raw sequence.
-->


---

## Slide 8: Summary

```text
* Sequence -> assemble -> annotate structurally -> annotate functionally.
* Coverage and read length decide assembly quality.
* Pipelines merge prediction and evidence.
```

**Speaker notes:**
* Next: how genes were identified before genome sequencing.

<!--
* Next: how genes were identified before genome sequencing.
-->
