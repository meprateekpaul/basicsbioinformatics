# Lecture 01 — What Is Genomics

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Introduction: organization and structure of genomes  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 1 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: From Genes to Genomes
================================================================================
Topic: What changes when we study all the DNA at once

[Visual: left, one gene on a plasmid map (lacZ); right, the circular map of the
 whole E. coli K-12 chromosome, 4,641,652 bp, with 4,290 protein-coding genes]

Speaker Bullets:
* Genetics studies one gene at a time: mutate it, observe the phenotype.
* Genomics studies the complete DNA content of an organism, and all its genes,
  together.
* The change is one of scale and of question: not "what does this gene do?"
  but "what does this organism encode, and how is it arranged?"
```

```
================================================================================
SLIDE 2: Definitions We Will Use All Semester
================================================================================
Topic: Genome, gene, transcriptome, proteome

* Genome: the complete set of DNA (or RNA, for some viruses) of an organism,
  including organelle and plasmid DNA.
* Gene: a DNA segment that is transcribed into a functional RNA or protein,
  with its regulatory sequences.
* Transcriptome: all RNA molecules present in a cell at a given time.
* Proteome: all proteins present in a cell, tissue or organism at a given time.

Speaker Bullets:
* The genome is (almost) fixed for an individual; transcriptome and proteome
  change with cell type and conditions.
* Units 1 and 3 study the genome, Unit 4 the transcriptome, Unit 2 the proteome.
```

```
================================================================================
SLIDE 3: Milestones in Genome Sequencing
================================================================================
Topic: Fifty years from one phage to every species

  1977  phage phiX174         5,386 nt     first DNA genome (Sanger)
  1982  phage lambda         48,502 bp
  1995  Haemophilus influenzae  1.83 Mb    first free-living cell (shotgun)
  1996  Saccharomyces cerevisiae 12 Mb     first eukaryote
  1997  E. coli K-12 MG1655   4.64 Mb
  1998  Caenorhabditis elegans  100 Mb     first animal
  2001  Human draft            ~3.1 Gb      (finished 2004; gapless T2T 2022)

Speaker Bullets:
* Each step needed a new method: Sanger sequencing, whole-genome shotgun
  assembly, then (after 2005) massively parallel sequencing.
* Sequencing a bacterium now costs less than a lab practical's reagents.
```

```
================================================================================
SLIDE 4: Structural, Functional and Comparative Genomics
================================================================================
Topic: The three questions of the field

* Structural genomics (of the genome): sequence, assemble, map genes.
* Functional genomics: what do the genes do? (expression, knockouts, proteins)
* Comparative genomics: what differs between related genomes, and why?

Speaker Bullets:
* "Structural genomics" is also used for determining protein structures on a
  genome scale (Lecture 24); context makes the meaning clear.
* Every practical in this course belongs to one of these three activities.
```

```
================================================================================
SLIDE 5: The Data: Where Genomes Live
================================================================================
Topic: Records you will open in Practical S01

* NCBI Nucleotide: RefSeq records such as NC_000913.3 (E. coli K-12)
* NCBI Assembly / Datasets: GCF_000005845.2 with statistics and annotation
* Ensembl, UCSC: eukaryotic genome browsers
* Annotation: CDS, rRNA, tRNA features with coordinates and products

Speaker Bullets:
* NC_ = RefSeq complete genomic molecule; GCF_ = RefSeq assembly.
* The version number after the dot changes when the sequence changes.
```

```
================================================================================
SLIDE 6: The Course Thread
================================================================================
Topic: One organism pair all semester

  lambda (48.5 kb)  -> first runs of every tool, live in notebooks
  E. coli K-12      -> main genome: gene finding, BLAST, GO, KEGG, GEO data
  E. coli O157:H7   -> pathogen for comparison: what does it have extra?
  human HBB, TP53   -> exons and introns

Speaker Bullets:
* K-12 MG1655 is a harmless laboratory strain; O157:H7 Sakai caused a large
  food-borne outbreak in Japan in 1996.
* The question "what makes O157:H7 a pathogen?" is answered in Lecture 23.
```

```
================================================================================
SLIDE 7: Teaching Order
================================================================================
Topic: Why Unit 3 comes before Unit 2

  Weeks 1-4   Unit 1  genome organisation
  Weeks 4-9   Unit 3  annotation and gene function
  Weeks 9-12  Unit 2  proteome and proteomics tools
  Weeks 13-15 Unit 4  expression profiling

Speaker Bullets:
* The practicals are mostly genome annotation and need that theory early.
* Proteomics then leads straight into expression profiling.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Genomics studies whole genomes rather than single genes.
* Genome, transcriptome, proteome: fixed, then increasingly dynamic.
* Sequencing went from 5 kb (1977) to complete human (2022).
* Our thread: lambda -> E. coli K-12 -> O157:H7, plus two human genes.

Speaker Bullets:
* Next lecture: how big are genomes, and how do we measure them?
```

---

## Detailed Comprehensive Technical Notes

### 1. Genetics and genomics

Classical genetics starts from a phenotype and searches for the gene responsible. Molecular biology then isolates that gene, sequences it and studies its product. Both work one gene at a time. Genomics starts from the complete DNA sequence of an organism and asks questions about all genes together: how many are there, how are they arranged, which are shared with other species, which are switched on in a given condition.

Genomics became possible when DNA sequencing became cheap enough to read millions of bases. Frederick Sanger's chain-termination method (1977) gave the first genome, bacteriophage ΦX174 (5,386 nucleotides of single-stranded DNA). The phage lambda genome (48,502 bp, NC_001416) was completed in 1982 and is still the reference phage; we use it throughout the course because every tool runs on it in seconds.

### 2. The first cellular genomes

In 1995 the group at The Institute for Genomic Research (TIGR) sequenced *Haemophilus influenzae* (1.83 Mb) by **whole-genome shotgun** sequencing: the genome was broken randomly into small fragments, each was sequenced, and a computer assembled the overlapping reads. This showed that a cellular genome could be assembled without first building a physical map. The yeast *Saccharomyces cerevisiae* (about 12 Mb, 16 chromosomes) followed in 1996 through an international consortium, *E. coli* K-12 MG1655 (4.64 Mb) in 1997 (Blattner et al., *Science* 277:1453) and *C. elegans* (about 100 Mb) in 1998.

The Human Genome Project and Celera published drafts in 2001 and a "finished" euchromatic sequence in 2004. The remaining gaps (centromeres, rDNA arrays, some segmental duplications) were closed by the Telomere-to-Telomere consortium in 2022 using long reads.

### 3. Genome, transcriptome, proteome

| Level | Molecule | Changes with cell type? | Measured with |
|---|---|---|---|
| Genome | DNA | No (with rare exceptions such as immune receptor genes) | sequencing |
| Transcriptome | RNA | Yes | microarrays, RNA-seq (Unit 4) |
| Proteome | protein | Yes, and with modifications | 2D-PAGE, mass spectrometry (Unit 2) |

A liver cell and a neuron carry the same genome but different transcriptomes and proteomes. This is why Unit 2 calls the proteome "dynamic".

### 4. Branches of genomics

- **Structural genomics** in the sense used in Unit 1 and 3: sequencing, assembly, mapping and annotation of genomes.
- **Functional genomics**: genome-wide measurement of gene activity and function (expression profiling, mutant libraries, protein interaction maps).
- **Comparative genomics**: comparison of genomes to find conserved and variable genes and gene order (Lecture 23).
- **Protein structural genomics** (Lecture 24): high-throughput determination of protein three-dimensional structures to sample fold space.

### 5. Genome records

A RefSeq genome record contains the sequence and **features**: `gene`, `CDS` (coding sequence, with its translation), `rRNA`, `tRNA`, `ncRNA`, repeat regions. Each feature has a location such as `complement(5683..6459)` meaning the minus strand from 5,683 to 6,459. In Practical S01 students download these records and compute summary statistics with EMBOSS `infoseq` and `geecee`.

---

## Worked Example: Reading a Genome Record Summary

**Objective:** Read three numbers from a RefSeq record and derive a fourth.

From `data/genome_stats/record_lengths.tsv` and the K-12 feature table:

| Accession | Length (bp) | GC % | Protein-coding genes |
|---|---|---|---|
| NC_001416.1 lambda | 48,502 | 49.86 | 73 |
| NC_000913.3 E. coli K-12 | 4,641,652 | 50.79 | 4,290 |

**Step 1.** Gene density = genes / (length in Mb).  
Lambda: 73 / 0.0485 = **1,505 genes per Mb**. K-12: 4,290 / 4.642 = **924 genes per Mb**.

**Step 2.** Interpretation: both are densely packed. A phage has almost no room for anything except genes; *E. coli* also devotes about 86 % of its chromosome to coding sequence (computed in notebook U01_C1).

**Step 3.** Compare with human (from `genome_sizes.tsv`): 20,054 protein-coding genes in 3,099 Mb gives **6.5 genes per Mb**, more than 100 times sparser. Lecture 3 explains why.

---

## Formative In-Class Checks

### Question 1
Which of the following changes between a liver cell and a neuron of the same person?  
(a) the genome (b) the proteome (c) the number of chromosomes (d) the mitochondrial DNA sequence  
**Answer:** (b). Both cells carry the same genome; the set of expressed proteins differs.

### Question 2
What did the 1995 *H. influenzae* project show that was new?  
**Answer:** That a whole cellular genome could be sequenced by random shotgun fragmentation and computer assembly, without a prior physical map.

### Question 3
In NC_000913.3 the gene *satP* has the feature `CDS complement(9928..10494)`. On which strand is it and how many amino acids does it encode?  
**Answer:** Minus strand; 10,494 − 9,928 + 1 = 567 bp = 189 codons, of which the last is the stop, so 188 amino acids.
