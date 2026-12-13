---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 06: Prokaryotic Genomes"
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
# Lecture 06 — Prokaryotic Genomes
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: The E. coli K-12 Chromosome

```text
Topic: NC_000913.3

  4,641,652 bp, circular, GC 50.8 %
  4,290 protein-coding genes (RefSeq), 86 tRNA, 22 rRNA genes
  coding fraction 0.86, ~924 genes per Mb
```

**Speaker notes:**
* One circular chromosome, no nucleus; DNA is compacted into a nucleoid by
  supercoiling and nucleoid proteins (H-NS, HU, Fis, IHF).
* The 22 rRNA genes are 7 rrn operons (16S, 23S, 5S, with an extra 5S in one).

<!--
* One circular chromosome, no nucleus; DNA is compacted into a nucleoid by
  supercoiling and nucleoid proteins (H-NS, HU, Fis, IHF).
* The 22 rRNA genes are 7 rrn operons (16S, 23S, 5S, with an extra 5S in one).
-->


---

## Slide 2: Replication Organises the Chromosome

```text
Topic: oriC, ter and two replichores

  oriC at 3,925,744-3,925,975 bp; replication proceeds in both directions
  and meets near ter, roughly opposite.
```

**Speaker notes:**
* Each half (replichore) is replicated by one fork.
* Genes are biased to the leading strand, especially highly expressed ones.

<!--
* Each half (replichore) is replicated by one fork.
* Genes are biased to the leading strand, especially highly expressed ones.
-->


---

## Slide 3: GC Skew Finds the Origin

```text
Topic: (G - C) / (G + C) in windows

[Visual: cumulative GC skew of K-12 in 10-kb windows (U01_C2):
 minimum at 3,930,000 bp next to oriC, maximum at 1,550,000 bp near ter]
```

**Speaker notes:**
* The leading strand is G-rich, so GC skew changes sign at ori and ter.
* The cumulative skew minimum marks the origin; Practical S02 plots it.

<!--
* The leading strand is G-rich, so GC skew changes sign at ori and ter.
* The cumulative skew minimum marks the origin; Practical S02 plots it.
-->


---

## Slide 4: Operons

```text
Topic: Co-transcribed gene groups

  lac operon: lacZ lacY lacA under one promoter, repressed by LacI
  thr operon: thrL thrA thrB thrC at the start of the K-12 sequence
```

**Speaker notes:**
* Genes of one pathway are often adjacent and transcribed as one mRNA.
* Intergenic gaps inside operons are short or genes overlap by a few bases
  (ATGA overlaps of stop and start).

<!--
* Genes of one pathway are often adjacent and transcribed as one mRNA.
* Intergenic gaps inside operons are short or genes overlap by a few bases
  (ATGA overlaps of stop and start).
-->


---

## Slide 5: Plasmids

```text
Topic: Extra-chromosomal replicons

  pO157 of E. coli O157:H7 Sakai: 92,721 bp, GC 47.6 % (chromosome 50.5 %)
  carries the enterohaemolysin (hly) operon and other virulence genes
```

**Speaker notes:**
* Plasmids carry accessory functions: antibiotic resistance, virulence,
  metabolism of unusual compounds.
* Lower GC than the chromosome hints at foreign origin.

<!--
* Plasmids carry accessory functions: antibiotic resistance, virulence,
  metabolism of unusual compounds.
* Lower GC than the chromosome hints at foreign origin.
-->


---

## Slide 6: Genomic Islands and Horizontal Transfer

```text
Topic: O157:H7 Sakai (5.50 Mb) vs K-12 (4.64 Mb)

* Sakai has ~0.86 Mb more DNA, mostly prophages and islands.
* LEE island (~35 kb at selC): type III secretion system, intimin (eae).
* Islands: atypical GC and codon usage, flanked by tRNA genes, IS elements.
```

**Speaker notes:**
* Horizontal gene transfer by transformation, transduction and conjugation.
* Notebook U03_P1 analyses a 20-kb piece of the LEE (GC well below 50 %).

<!--
* Horizontal gene transfer by transformation, transduction and conjugation.
* Notebook U03_P1 analyses a 20-kb piece of the LEE (GC well below 50 %).
-->


---

## Slide 7: Genome Reduction

```text
Topic: Intracellular bacteria lose genes

  organism              size     CDS    pseudo   coding fraction
  Buchnera aphidicola   641 kb   568     11      0.86
  Rickettsia prowazekii 1.11 Mb  823     33      0.73
  Mycobacterium leprae  3.27 Mb  2,245   679     0.53
```

**Speaker notes:**
* Hosts supply nutrients; unneeded genes decay into pseudogenes and are lost.
* M. leprae is caught mid-decay: hundreds of pseudogenes.

<!--
* Hosts supply nutrients; unneeded genes decay into pseudogenes and are lost.
* M. leprae is caught mid-decay: hundreds of pseudogenes.
-->


---

## Slide 8: Summary

```text
* Mostly one circular chromosome, dense with genes, few non-coding regions.
* Replication (ori/ter) shapes GC skew and gene orientation.
* Operons, plasmids, islands and horizontal transfer define bacterial genomes.
```

**Speaker notes:**
* Next: eukaryotic gene structure (Lecture 7).

<!--
* Next: eukaryotic gene structure (Lecture 7).
-->
