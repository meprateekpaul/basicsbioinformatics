# Lecture 06 — Prokaryotic Genomes

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Genome structure in prokaryotes  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 3 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: The E. coli K-12 Chromosome
================================================================================
Topic: NC_000913.3

  4,641,652 bp, circular, GC 50.8 %
  4,290 protein-coding genes (RefSeq), 86 tRNA, 22 rRNA genes
  coding fraction 0.86, ~924 genes per Mb

Speaker Bullets:
* One circular chromosome, no nucleus; DNA is compacted into a nucleoid by
  supercoiling and nucleoid proteins (H-NS, HU, Fis, IHF).
* The 22 rRNA genes are 7 rrn operons (16S, 23S, 5S, with an extra 5S in one).
```

```
================================================================================
SLIDE 2: Replication Organises the Chromosome
================================================================================
Topic: oriC, ter and two replichores

  oriC at 3,925,744-3,925,975 bp; replication proceeds in both directions
  and meets near ter, roughly opposite.

Speaker Bullets:
* Each half (replichore) is replicated by one fork.
* Genes are biased to the leading strand, especially highly expressed ones.
```

```
================================================================================
SLIDE 3: GC Skew Finds the Origin
================================================================================
Topic: (G - C) / (G + C) in windows

[Visual: cumulative GC skew of K-12 in 10-kb windows (U01_C2):
 minimum at 3,930,000 bp next to oriC, maximum at 1,550,000 bp near ter]

Speaker Bullets:
* The leading strand is G-rich, so GC skew changes sign at ori and ter.
* The cumulative skew minimum marks the origin; Practical S02 plots it.
```

```
================================================================================
SLIDE 4: Operons
================================================================================
Topic: Co-transcribed gene groups

  lac operon: lacZ lacY lacA under one promoter, repressed by LacI
  thr operon: thrL thrA thrB thrC at the start of the K-12 sequence

Speaker Bullets:
* Genes of one pathway are often adjacent and transcribed as one mRNA.
* Intergenic gaps inside operons are short or genes overlap by a few bases
  (ATGA overlaps of stop and start).
```

```
================================================================================
SLIDE 5: Plasmids
================================================================================
Topic: Extra-chromosomal replicons

  pO157 of E. coli O157:H7 Sakai: 92,721 bp, GC 47.6 % (chromosome 50.5 %)
  carries the enterohaemolysin (hly) operon and other virulence genes

Speaker Bullets:
* Plasmids carry accessory functions: antibiotic resistance, virulence,
  metabolism of unusual compounds.
* Lower GC than the chromosome hints at foreign origin.
```

```
================================================================================
SLIDE 6: Genomic Islands and Horizontal Transfer
================================================================================
Topic: O157:H7 Sakai (5.50 Mb) vs K-12 (4.64 Mb)

* Sakai has ~0.86 Mb more DNA, mostly prophages and islands.
* LEE island (~35 kb at selC): type III secretion system, intimin (eae).
* Islands: atypical GC and codon usage, flanked by tRNA genes, IS elements.

Speaker Bullets:
* Horizontal gene transfer by transformation, transduction and conjugation.
* Notebook U03_P1 analyses a 20-kb piece of the LEE (GC well below 50 %).
```

```
================================================================================
SLIDE 7: Genome Reduction
================================================================================
Topic: Intracellular bacteria lose genes

  organism              size     CDS    pseudo   coding fraction
  Buchnera aphidicola   641 kb   568     11      0.86
  Rickettsia prowazekii 1.11 Mb  823     33      0.73
  Mycobacterium leprae  3.27 Mb  2,245   679     0.53

Speaker Bullets:
* Hosts supply nutrients; unneeded genes decay into pseudogenes and are lost.
* M. leprae is caught mid-decay: hundreds of pseudogenes.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Mostly one circular chromosome, dense with genes, few non-coding regions.
* Replication (ori/ter) shapes GC skew and gene orientation.
* Operons, plasmids, islands and horizontal transfer define bacterial genomes.

Speaker Bullets:
* Next: eukaryotic gene structure (Lecture 7).
```

---

## Detailed Comprehensive Technical Notes

### 1. General features

Most bacteria and archaea have one circular chromosome of 0.5–10 Mb, sometimes with plasmids. Exceptions exist: *Vibrio cholerae* has two chromosomes, *Borrelia burgdorferi* a linear chromosome and many linear plasmids, and *Streptomyces* linear chromosomes of 8–10 Mb. Genes are densely packed: in our feature tables *E. coli* K-12 has a coding fraction of 0.858 and O157:H7 Sakai 0.848. There are no spliceosomal introns; a few self-splicing group I/II introns occur.

### 2. Replication and its signature

Replication starts at a single origin (*oriC* in *E. coli*, at 3,925,744–3,925,975 in NC_000913.3) and the two forks meet in the terminus region bounded by *ter* sites. Because the leading and lagging strands are replicated differently, mutational biases leave the leading strand slightly richer in G than C. GC skew, (G − C)/(G + C), therefore changes sign at the origin and terminus. In K-12 the cumulative GC skew calculated in 10-kb windows has its minimum at 3,930,000 bp, within 5 kb of the annotated *oriC*, and its maximum at 1,550,000 bp (`data/genome_stats/ecoli_k12_gc_skew_10kb.tsv`). The method is used to locate origins in newly sequenced genomes.

### 3. Operons and gene order

An operon is a group of genes transcribed from one promoter into a polycistronic mRNA. The first genes of NC_000913.3 form the threonine operon: *thrL* (190–255, leader peptide), *thrA* (337–2799), *thrB* (2801–3733) and *thrC* (3734–5020). Spacing is tight: *thrB* ends at 3733 and *thrC* starts at 3734. Gene order within operons is conserved over long evolutionary distances, which helps in predicting function (Lecture 23).

### 4. Plasmids

Plasmids are replicons that are not essential under all conditions. pO157 (NC_002128.1, 92,721 bp, GC 47.6 %) of the Sakai strain carries the enterohaemolysin operon *hlyCABD*, the catalase–peroxidase *katP* and the protease *espP*. Its lower GC content than the chromosome (50.5 %) is typical of horizontally acquired DNA.

### 5. Genomic islands

A **genomic island** is a large (10–200 kb) block acquired by horizontal transfer. Signs: different GC content and codon usage, insertion next to a tRNA gene, flanking direct repeats, integrase or IS genes. **Pathogenicity islands** carry virulence genes. The locus of enterocyte effacement (LEE) of O157:H7, inserted at the *selC* tRNA gene, encodes a type III secretion system, the adhesin intimin (*eae*) and its translocated receptor Tir. Strain K-12 lacks the LEE.

### 6. Genome reduction

Bacteria living inside host cells lose genes the host makes redundant. Our feature tables give: *Buchnera aphidicola* APS (aphid endosymbiont) 640,681 bp, 568 CDS of which 11 pseudo, coding fraction 0.864; *Rickettsia prowazekii* (typhus) 1,111,523 bp, coding fraction 0.732; *Mycobacterium leprae* 3,268,203 bp with 679 pseudogene CDS and coding fraction 0.532. *Buchnera* finished the process long ago (dense, few pseudogenes); *M. leprae* is still in the middle of it.

---

## Worked Example: Locating the Origin from GC Skew

**Data:** `ecoli_k12_gc_skew_10kb.tsv` (columns window_start, window_end, gc_percent, gc_skew, cumulative_skew).

**Step 1.** Find the window with minimum `cumulative_skew`: it starts at 3,930,000 bp.  
**Step 2.** Compare with the annotated *oriC* (3,925,744–3,925,975): the distance is about 4 kb, less than one window.  
**Step 3.** Find the maximum: 1,550,000 bp. The two extremes are 2.38 Mb apart around one side of the circle and 2.26 Mb around the other (genome 4.64 Mb), close to opposite positions, as expected for bidirectional replication.

---

## Formative In-Class Checks

### Question 1
Why does cumulative GC skew reach its minimum at the origin of replication?  
**Answer:** Skew is negative on the lagging-strand side and positive on the leading-strand side (in the conventional strand), so the running sum falls until the origin and rises after it.

### Question 2
List three features that suggest a region of a bacterial genome is a genomic island.  
**Answer:** Atypical GC content or codon usage; insertion next to a tRNA gene; presence of integrase, transposase or phage genes (also flanking direct repeats).

### Question 3
*M. leprae* has a coding fraction of 0.53 while *E. coli* has 0.86. Explain.  
**Answer:** *M. leprae* is an obligate intracellular pathogen undergoing reductive evolution; many genes have decayed into pseudogenes (679 in the RefSeq annotation) that no longer count as coding sequence.
