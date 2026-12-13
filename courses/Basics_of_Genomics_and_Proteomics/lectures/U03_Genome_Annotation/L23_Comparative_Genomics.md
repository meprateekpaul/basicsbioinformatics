# Lecture 23 — Overview of Comparative Genomics

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Overview of comparative genomics  
**Primary Learning Outcome:** LO6 — Compare two genomes and interpret synteny, shared and unique genes.  
**Teaching week:** 8 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Why Compare Genomes
================================================================================
* What is conserved is probably important (selection).
* What differs explains differences in biology (pathogen vs lab strain).
* Comparison improves annotation (conserved genes, starts, operons).

Speaker Bullets:
* Today's case: E. coli K-12 MG1655 vs O157:H7 Sakai.
```

```
================================================================================
SLIDE 2: Levels of Comparison
================================================================================
  genome size and GC        K-12 4.64 Mb, 50.8 %; Sakai 5.50 Mb, 50.5 %
  gene content              orthologs, strain-specific genes
  gene order (synteny)      collinear blocks, inversions, insertions
  sequence                  identity of orthologs, SNPs

Speaker Bullets:
* Each level answers a different question.
```

```
================================================================================
SLIDE 3: Orthologs by Reciprocal Best Hits (U03_C5)
================================================================================
  K-12 proteins 4,300; Sakai 5,067
  RBH pairs 3,675, mean identity 98.1 %
  Sakai proteins without K-12 ortholog: 1,392

Speaker Bullets:
* BLASTP 2.17.0 both ways, best hit per query, E <= 1e-5.
* COGs/eggNOG extend this idea to many genomes.
```

```
================================================================================
SLIDE 4: Synteny and Dot Plots
================================================================================
[Visual: BLASTN K-12 vs Sakai, 459 alignments >= 1 kb; one main diagonal
 with gaps; longest alignment 107.6 kb]

Speaker Bullets:
* Diagonal = conserved order; breaks = insertions (islands, prophages);
  anti-diagonal segments = inversions.
* Tools: BLASTN + plot, ACT, Mauve, progressiveMauve.
```

```
================================================================================
SLIDE 5: Core and Accessory Genome
================================================================================
* Core: genes in all strains of a species. Accessory: in some.
* Pan-genome = core + accessory; E. coli pan-genome is open
  (tens of thousands of gene families).

Speaker Bullets:
* Any single E. coli genome contains only a minority of the species
  pan-genome.
```

```
================================================================================
SLIDE 6: What Makes O157:H7 a Pathogen
================================================================================
  Sakai-specific (no RBH): stx1A/B, stx2A/B (Shiga toxins, on prophages)
  LEE island: T3SS genes, intimin (eae), Tir
  pO157 plasmid: enterohaemolysin (hly)
  phage-related products: 322 of the Sakai-specific proteins

Speaker Bullets:
* Hayashi et al. (2001): Sakai carries 1.4 Mb of "S-loops" absent from K-12,
  many of them prophages.
```

```
================================================================================
SLIDE 7: Comparative Genomics at Larger Distances
================================================================================
* Mycoplasma genitalium vs M. pneumoniae: 478 RBH, 94.8 % of M. genitalium
  proteins, mean identity 68.7 %.
* Human vs mouse: ~90 % of genome in conserved syntenic blocks.
* Conservation of non-coding DNA reveals regulatory elements.

Speaker Bullets:
* Practice notebook U03_P2 repeats the analysis for the Mycoplasma pair.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Compare size, content, order and sequence.
* RBH gives orthologs; dot plots show synteny and islands.
* Pathogen-specific genes sit in islands, prophages and plasmids.

Speaker Bullets:
* Mid-semester test this week. Practicals S10-S11 do this comparison.
```

---

## Detailed Comprehensive Technical Notes

### 1. Gene content

Orthologs between two genomes are commonly found as **reciprocal best hits** (RBH): protein *a* in genome A and *b* in genome B are each other's best BLAST hit. RBH misses orthologs when one genome has lost a gene and kept a paralog, or when duplications make several co-orthologs. Cluster-based methods (COG, eggNOG, OrthoFinder) handle many genomes and duplications.

For K-12 against Sakai (course BLAST tables): 3,916 K-12 proteins have a Sakai hit and 4,139 Sakai proteins have a K-12 hit; 3,675 pairs are reciprocal, with mean identity 98.1 %. 1,392 of 5,067 Sakai proteins have no RBH partner. Among these, 322 products mention "phage", 76 "transposase", 74 "T3SS", and the four Shiga toxin subunits are present.

### 2. Synteny

Genes that keep the same order in two genomes are **syntenic** (strictly, collinear). A dot plot places genome A on one axis and genome B on the other and draws each significant alignment. In the K-12 versus Sakai BLASTN plot (459 alignments ≥ 1 kb, longest 107,558 bp at 98.7 % identity) the backbone is collinear, interrupted by insertions. Inversions appear as segments with negative slope.

### 3. Pan-genome

Tettelin et al. (2005) defined the pan-genome as the union of genes in all strains of a species: core genes present in all, accessory genes in some, unique genes in one. *E. coli* has an open pan-genome: each new strain adds new gene families. The accessory genome carries much of the adaptive variation: virulence, antibiotic resistance, metabolic capabilities.

### 4. The O157:H7 case

Hayashi et al. (2001, *DNA Res* 8:11) compared Sakai with K-12 and found a backbone of about 4.1 Mb shared by both and about 1.4 Mb of Sakai-specific sequence in "S-loops", many of them prophages and prophage-like elements. Virulence genes are largely in these elements: Shiga toxin genes *stx1* and *stx2* on prophages, the LEE island encoding the type III secretion system and intimin, and the pO157 plasmid.

### 5. Wider applications

Comparisons of distant species identify conserved genes (candidate essential functions; *M. genitalium* and *M. pneumoniae* share 478 RBH pairs at 68.7 % mean identity) and conserved non-coding elements (candidate regulatory regions in vertebrates). Comparisons of many strains track outbreaks (genomic epidemiology).

---

## Worked Example: Shared and Unique Counts

**Data:** K-12 4,300 proteins; Sakai 5,067; RBH 3,675.

**Step 1.** K-12 proteins without RBH: 4,300 − 3,675 = 625.  
**Step 2.** Sakai proteins without RBH: 5,067 − 3,675 = 1,392.  
**Step 3.** Fraction of Sakai proteome without a K-12 ortholog: 1,392/5,067 = 27.5 %.  
**Step 4.** Interpretation: a quarter of the pathogen's proteins are in its accessory genome, mostly phage-derived; some of these "unique" proteins may still have a K-12 homolog that failed the reciprocal test (paralogs, fragments).

---

## Formative In-Class Checks

### Question 1
What does a segment with negative slope in a genome dot plot indicate?  
**Answer:** An inversion: the region is present in both genomes but in opposite orientation.

### Question 2
Define core and accessory genome.  
**Answer:** Core genes are present in all strains of a species; accessory genes in only some strains.

### Question 3
Why might a Sakai gene lack an RBH partner although K-12 has a similar gene?  
**Answer:** The K-12 gene's best hit may be a different Sakai paralog (so the hit is not reciprocal), or the K-12 copy may be a fragment or pseudogene.
