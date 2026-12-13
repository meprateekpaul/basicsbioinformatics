# Lecture 02 — Genome Size

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Genome size  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 1 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Units of Genome Size
================================================================================
Topic: bp, kb, Mb, Gb and picograms

  1 kb = 1,000 bp     1 Mb = 10^6 bp     1 Gb = 10^9 bp
  1 pg of double-stranded DNA  ~  978 Mb

Speaker Bullets:
* Sequence people count base pairs; cytologists weighed DNA per nucleus in
  picograms. The two are linked by the mass of a base pair (~650 Da).
* "C-value" = DNA content of one haploid set of chromosomes (C for "constant").
```

```
================================================================================
SLIDE 2: Measuring Genome Size
================================================================================
Topic: Before and after sequencing

* Feulgen densitometry and flow cytometry: stain DNA, measure fluorescence per
  nucleus against a standard of known size.
* Reassociation kinetics (Cot analysis, Lecture 4).
* Assembly length from sequencing; k-mer counting of raw reads.

Speaker Bullets:
* Flow cytometry is still used for plants and animals with huge genomes.
* An assembly can be shorter than the real genome if repeats collapse.
```

```
================================================================================
SLIDE 3: The Range of Genome Sizes
================================================================================
Topic: Six orders of magnitude (NCBI RefSeq assemblies)

  phage lambda              48.5 kb
  Mycoplasma genitalium    580 kb
  E. coli K-12             4.64 Mb
  yeast S. cerevisiae      12.1 Mb
  fruit fly                 144 Mb
  human                     3.10 Gb
  bread wheat (hexaploid)  14.6 Gb
  axolotl                  29.1 Gb

Speaker Bullets:
* The values are from the course table data/genome_stats/genome_sizes.tsv,
  built from NCBI Datasets.
* The axolotl genome is almost ten times the human genome.
```

```
================================================================================
SLIDE 4: Viruses and Prokaryotes
================================================================================
Topic: Small genomes, packed with genes

* Viruses: ~2 kb (circoviruses) to >2 Mb (giant viruses such as Pandoravirus).
* Bacteria: ~0.15 Mb (insect endosymbionts) to ~14 Mb (some Myxobacteria).
* Free-living bacteria mostly 2-7 Mb.

Speaker Bullets:
* Obligate intracellular bacteria (Mycoplasma, Rickettsia, Buchnera) have small
  genomes because the host supplies many metabolites.
```

```
================================================================================
SLIDE 5: Eukaryotes
================================================================================
Topic: Size varies far more than gene number

  organism        size (Mb)   protein-coding genes
  yeast               12          6,021
  C. elegans         100         19,983
  Arabidopsis        119         27,562
  human            3,099         20,054
  axolotl         29,118         24,121

Speaker Bullets:
* A 2,400-fold range in size, but less than a 5-fold range in gene number.
* This mismatch is the C-value paradox (Lecture 3).
```

```
================================================================================
SLIDE 6: Gene Number versus Genome Size
================================================================================
Topic: The log-log plot from notebook U01_C1

[Visual: log10(genome size) on x, log10(protein-coding genes) on y;
 viruses and bacteria on a straight line of ~1 gene per kb;
 eukaryotes flatten out at 10^4 genes]

Speaker Bullets:
* In bacteria gene number rises almost linearly with size (about 1 gene/kb).
* In eukaryotes the line flattens: extra DNA is mostly not genes.
```

```
================================================================================
SLIDE 7: Gene Density
================================================================================
Topic: genes per Mb

  lambda        1,505      E. coli K-12    924
  yeast           499      human             6.5

Speaker Bullets:
* Gene density = protein-coding genes / genome size in Mb.
* It falls by two orders of magnitude from bacteria to mammals.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Genome size is measured in bp (sequence) or pg (cytology).
* Sizes range from kb (viruses) to tens of Gb (amphibians, plants).
* Bacteria: ~1 gene per kb; eukaryotes: far fewer genes per kb.

Speaker Bullets:
* Practical S01: compute these numbers yourself from NCBI records.
* Notebook U01_C1 draws the size-versus-genes plot.
```

---

## Detailed Comprehensive Technical Notes

### 1. Units and the C-value

The **C-value** is the amount of DNA in a haploid nucleus (the gametic genome). It was originally measured in picograms. One base pair of double-stranded DNA weighs on average about 650 daltons, so 1 pg ≈ 0.978 × 10⁹ bp (Doležel et al. 2003). A human haploid genome of 3.1 Gb therefore weighs about 3.2 pg.

For sequenced genomes we use the **assembly length**. NCBI Datasets reports the total sequence length of an assembly, which includes gaps represented as runs of N. For the human GRCh38.p14 assembly (GCF_000001405.40) this is 3,099,441,038 bp.

### 2. Methods

- **Feulgen densitometry**: DNA is stained stoichiometrically and the optical density of each nucleus is compared with a standard.
- **Flow cytometry**: nuclei are stained with a DNA dye (propidium iodide) and the fluorescence of thousands of nuclei is measured; the genome size is the ratio to a standard of known size, multiplied by the standard's size.
- **Sequencing**: the assembly length, or an estimate from the k-mer frequency spectrum of raw reads (the depth of the main k-mer peak gives coverage, and total k-mers / coverage gives size).

### 3. The range

The table below comes from `data/genome_stats/genome_sizes.tsv` (NCBI Datasets, RefSeq annotation reports, fetched December 2026).

| Organism | Group | Size | Protein-coding genes |
|---|---|---|---|
| phage lambda | virus | 48.5 kb | 73 |
| *M. genitalium* | bacterium | 580 kb | 503 |
| *E. coli* K-12 | bacterium | 4.64 Mb | 4,290 |
| *B. subtilis* 168 | bacterium | 4.22 Mb | 4,237 |
| *S. cerevisiae* | fungus | 12.1 Mb | 6,021 |
| *P. falciparum* | protist | 23.3 Mb | 5,285 |
| *C. elegans* | animal | 100 Mb | 19,983 |
| *D. melanogaster* | animal | 144 Mb | 13,962 |
| *A. thaliana* | plant | 119 Mb | 27,562 |
| human | animal | 3.10 Gb | 20,054 |
| bread wheat | plant | 14.6 Gb | 103,793 |
| axolotl | animal | 29.1 Gb | 24,121 |

Bread wheat is hexaploid (three subgenomes, A, B and D), which explains its large gene count.

### 4. Size and gene number

In bacteria and viruses gene number is roughly proportional to genome size, at about one gene per kilobase, because almost all of the genome is coding sequence. In eukaryotes gene number rises slowly while size spans more than three orders of magnitude. On a log-log plot (notebook U01_C1) the eukaryotes form a nearly horizontal band around 10⁴ genes. The **C-value paradox** (Lecture 3) is the observation that C-value does not correlate with apparent organismal complexity.

### 5. Gene density as a summary

Gene density = protein-coding genes ÷ size in Mb. It is a compact way to compare genomes, but it hides the cause. A low density can come from long introns, abundant transposable elements, polyploidy or large intergenic regions. Coding fraction (the share of bases inside CDS features) is a related measure computed in notebooks U01_C1 and U01_C3.

---

## Worked Example: Gene Density of Four Genomes

**Data:** `genome_sizes.tsv`.

| Organism | Size (bp) | Genes | Size (Mb) | Density (genes/Mb) |
|---|---|---|---|---|
| lambda | 48,502 | 73 | 0.0485 | 73 / 0.0485 = **1,505** |
| *E. coli* K-12 | 4,641,652 | 4,290 | 4.642 | **924** |
| yeast | 12,071,326 | 6,021 | 12.07 | **499** |
| human | 3,099,441,038 | 20,054 | 3,099 | **6.5** |

**Interpretation.** Yeast, a eukaryote with few introns, is still dense; human is 140 times less dense than *E. coli*. The difference is non-coding DNA, which Lectures 3 and 4 examine.

---

## Formative In-Class Checks

### Question 1
A nucleus contains 6.4 pg of DNA and the cell is diploid. Estimate the haploid genome size in Gb.  
**Answer:** C-value = 3.2 pg; 3.2 × 0.978 ≈ 3.1 Gb (a human-sized genome).

### Question 2
Why does the gene number of bacteria rise roughly in proportion to genome size?  
**Answer:** Bacterial genomes are mostly coding (about 85–90 %), with short intergenic regions and no introns, so more DNA means more genes.

### Question 3
Bread wheat has five times as many protein-coding genes as humans. Give the main reason.  
**Answer:** It is hexaploid: it carries three related subgenomes (A, B, D), so most genes are present in three copies.
