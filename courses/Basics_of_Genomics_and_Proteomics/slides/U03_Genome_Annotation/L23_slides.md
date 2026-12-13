---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 23: Overview of Comparative Genomics"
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
# Lecture 23 — Overview of Comparative Genomics
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO6 — Compare two genomes and interpret synteny, shared and unique genes.


---

## Slide 1: Why Compare Genomes

```text
* What is conserved is probably important (selection).
* What differs explains differences in biology (pathogen vs lab strain).
* Comparison improves annotation (conserved genes, starts, operons).
```

**Speaker notes:**
* Today's case: E. coli K-12 MG1655 vs O157:H7 Sakai.

<!--
* Today's case: E. coli K-12 MG1655 vs O157:H7 Sakai.
-->


---

## Slide 2: Levels of Comparison

```text
  genome size and GC        K-12 4.64 Mb, 50.8 %; Sakai 5.50 Mb, 50.5 %
  gene content              orthologs, strain-specific genes
  gene order (synteny)      collinear blocks, inversions, insertions
  sequence                  identity of orthologs, SNPs
```

**Speaker notes:**
* Each level answers a different question.

<!--
* Each level answers a different question.
-->


---

## Slide 3: Orthologs by Reciprocal Best Hits (U03_C5)

```text
  K-12 proteins 4,300; Sakai 5,067
  RBH pairs 3,675, mean identity 98.1 %
  Sakai proteins without K-12 ortholog: 1,392
```

**Speaker notes:**
* BLASTP 2.17.0 both ways, best hit per query, E <= 1e-5.
* COGs/eggNOG extend this idea to many genomes.

<!--
* BLASTP 2.17.0 both ways, best hit per query, E <= 1e-5.
* COGs/eggNOG extend this idea to many genomes.
-->


---

## Slide 4: Synteny and Dot Plots

```text
[Visual: BLASTN K-12 vs Sakai, 459 alignments >= 1 kb; one main diagonal
 with gaps; longest alignment 107.6 kb]
```

**Speaker notes:**
* Diagonal = conserved order; breaks = insertions (islands, prophages);
  anti-diagonal segments = inversions.
* Tools: BLASTN + plot, ACT, Mauve, progressiveMauve.

<!--
* Diagonal = conserved order; breaks = insertions (islands, prophages);
  anti-diagonal segments = inversions.
* Tools: BLASTN + plot, ACT, Mauve, progressiveMauve.
-->


---

## Slide 5: Core and Accessory Genome

```text
* Core: genes in all strains of a species. Accessory: in some.
* Pan-genome = core + accessory; E. coli pan-genome is open
  (tens of thousands of gene families).
```

**Speaker notes:**
* Any single E. coli genome contains only a minority of the species
  pan-genome.

<!--
* Any single E. coli genome contains only a minority of the species
  pan-genome.
-->


---

## Slide 6: What Makes O157:H7 a Pathogen

```text
  Sakai-specific (no RBH): stx1A/B, stx2A/B (Shiga toxins, on prophages)
  LEE island: T3SS genes, intimin (eae), Tir
  pO157 plasmid: enterohaemolysin (hly)
  phage-related products: 322 of the Sakai-specific proteins
```

**Speaker notes:**
* Hayashi et al. (2001): Sakai carries 1.4 Mb of "S-loops" absent from K-12,
  many of them prophages.

<!--
* Hayashi et al. (2001): Sakai carries 1.4 Mb of "S-loops" absent from K-12,
  many of them prophages.
-->


---

## Slide 7: Comparative Genomics at Larger Distances

```text
* Mycoplasma genitalium vs M. pneumoniae: 478 RBH, 94.8 % of M. genitalium
  proteins, mean identity 68.7 %.
* Human vs mouse: ~90 % of genome in conserved syntenic blocks.
* Conservation of non-coding DNA reveals regulatory elements.
```

**Speaker notes:**
* Practice notebook U03_P2 repeats the analysis for the Mycoplasma pair.

<!--
* Practice notebook U03_P2 repeats the analysis for the Mycoplasma pair.
-->


---

## Slide 8: Summary

```text
* Compare size, content, order and sequence.
* RBH gives orthologs; dot plots show synteny and islands.
* Pathogen-specific genes sit in islands, prophages and plasmids.
```

**Speaker notes:**
* Mid-semester test this week. Practicals S10-S11 do this comparison.

<!--
* Mid-semester test this week. Practicals S10-S11 do this comparison.
-->
