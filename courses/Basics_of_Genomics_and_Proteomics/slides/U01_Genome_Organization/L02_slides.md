---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 02: Genome Size"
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
# Lecture 02 — Genome Size
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: Units of Genome Size

```text
Topic: bp, kb, Mb, Gb and picograms

  1 kb = 1,000 bp     1 Mb = 10^6 bp     1 Gb = 10^9 bp
  1 pg of double-stranded DNA  ~  978 Mb
```

**Speaker notes:**
* Sequence people count base pairs; cytologists weighed DNA per nucleus in
  picograms. The two are linked by the mass of a base pair (~650 Da).
* "C-value" = DNA content of one haploid set of chromosomes (C for "constant").

<!--
* Sequence people count base pairs; cytologists weighed DNA per nucleus in
  picograms. The two are linked by the mass of a base pair (~650 Da).
* "C-value" = DNA content of one haploid set of chromosomes (C for "constant").
-->


---

## Slide 2: Measuring Genome Size

```text
Topic: Before and after sequencing

* Feulgen densitometry and flow cytometry: stain DNA, measure fluorescence per
  nucleus against a standard of known size.
* Reassociation kinetics (Cot analysis, Lecture 4).
* Assembly length from sequencing; k-mer counting of raw reads.
```

**Speaker notes:**
* Flow cytometry is still used for plants and animals with huge genomes.
* An assembly can be shorter than the real genome if repeats collapse.

<!--
* Flow cytometry is still used for plants and animals with huge genomes.
* An assembly can be shorter than the real genome if repeats collapse.
-->


---

## Slide 3: The Range of Genome Sizes

```text
Topic: Six orders of magnitude (NCBI RefSeq assemblies)

  phage lambda              48.5 kb
  Mycoplasma genitalium    580 kb
  E. coli K-12             4.64 Mb
  yeast S. cerevisiae      12.1 Mb
  fruit fly                 144 Mb
  human                     3.10 Gb
  bread wheat (hexaploid)  14.6 Gb
  axolotl                  29.1 Gb
```

**Speaker notes:**
* The values are from the course table data/genome_stats/genome_sizes.tsv,
  built from NCBI Datasets.
* The axolotl genome is almost ten times the human genome.

<!--
* The values are from the course table data/genome_stats/genome_sizes.tsv,
  built from NCBI Datasets.
* The axolotl genome is almost ten times the human genome.
-->


---

## Slide 4: Viruses and Prokaryotes

```text
Topic: Small genomes, packed with genes

* Viruses: ~2 kb (circoviruses) to >2 Mb (giant viruses such as Pandoravirus).
* Bacteria: ~0.15 Mb (insect endosymbionts) to ~14 Mb (some Myxobacteria).
* Free-living bacteria mostly 2-7 Mb.
```

**Speaker notes:**
* Obligate intracellular bacteria (Mycoplasma, Rickettsia, Buchnera) have small
  genomes because the host supplies many metabolites.

<!--
* Obligate intracellular bacteria (Mycoplasma, Rickettsia, Buchnera) have small
  genomes because the host supplies many metabolites.
-->


---

## Slide 5: Eukaryotes

```text
Topic: Size varies far more than gene number

  organism        size (Mb)   protein-coding genes
  yeast               12          6,021
  C. elegans         100         19,983
  Arabidopsis        119         27,562
  human            3,099         20,054
  axolotl         29,118         24,121
```

**Speaker notes:**
* A 2,400-fold range in size, but less than a 5-fold range in gene number.
* This mismatch is the C-value paradox (Lecture 3).

<!--
* A 2,400-fold range in size, but less than a 5-fold range in gene number.
* This mismatch is the C-value paradox (Lecture 3).
-->


---

## Slide 6: Gene Number versus Genome Size

```text
Topic: The log-log plot from notebook U01_C1

[Visual: log10(genome size) on x, log10(protein-coding genes) on y;
 viruses and bacteria on a straight line of ~1 gene per kb;
 eukaryotes flatten out at 10^4 genes]
```

**Speaker notes:**
* In bacteria gene number rises almost linearly with size (about 1 gene/kb).
* In eukaryotes the line flattens: extra DNA is mostly not genes.

<!--
* In bacteria gene number rises almost linearly with size (about 1 gene/kb).
* In eukaryotes the line flattens: extra DNA is mostly not genes.
-->


---

## Slide 7: Gene Density

```text
Topic: genes per Mb

  lambda        1,505      E. coli K-12    924
  yeast           499      human             6.5
```

**Speaker notes:**
* Gene density = protein-coding genes / genome size in Mb.
* It falls by two orders of magnitude from bacteria to mammals.

<!--
* Gene density = protein-coding genes / genome size in Mb.
* It falls by two orders of magnitude from bacteria to mammals.
-->


---

## Slide 8: Summary

```text
* Genome size is measured in bp (sequence) or pg (cytology).
* Sizes range from kb (viruses) to tens of Gb (amphibians, plants).
* Bacteria: ~1 gene per kb; eukaryotes: far fewer genes per kb.
```

**Speaker notes:**
* Practical S01: compute these numbers yourself from NCBI records.
* Notebook U01_C1 draws the size-versus-genes plot.

<!--
* Practical S01: compute these numbers yourself from NCBI records.
* Notebook U01_C1 draws the size-versus-genes plot.
-->
