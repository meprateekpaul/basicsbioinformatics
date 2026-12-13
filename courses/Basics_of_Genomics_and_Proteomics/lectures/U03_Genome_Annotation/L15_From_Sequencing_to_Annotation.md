# Lecture 15 — From Sequencing to Annotation

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Genome annotation: introduction  
**Primary Learning Outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.  
**Teaching week:** 4 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: From Reads to a Genome
================================================================================
  DNA -> fragments -> reads -> overlaps -> contigs -> scaffolds -> finished genome

Speaker Bullets:
* A sequencer reads short pieces; the genome must be reconstructed.
* Annotation can only start once there is an assembly.
```

```
================================================================================
SLIDE 2: Sequencing Technologies in Outline
================================================================================
  Sanger (1977-)          ~800 bp reads, very accurate, low throughput
  Illumina (2006-)        100-300 bp reads, billions per run, ~0.1 % error
  PacBio HiFi, Nanopore   10-100+ kb reads; HiFi >99.9 % accurate

Speaker Bullets:
* Detail is left to CBBI-615 (Next Generation Sequencing).
* Long reads span repeats and now give complete bacterial genomes routinely.
```

```
================================================================================
SLIDE 3: Assembly
================================================================================
* Overlap-layout-consensus (Sanger, long reads) or de Bruijn graphs (short reads).
* Contig: continuous assembled sequence. Scaffold: contigs ordered with gaps (N).
* Quality: N50, number of contigs, completeness (BUSCO / CheckM).

Speaker Bullets:
* Repeats longer than the reads break contigs (Lecture 4).
* N50: half of the assembly is in contigs of at least this length.
```

```
================================================================================
SLIDE 4: Coverage
================================================================================
  coverage C = (number of reads x read length) / genome size

  E. coli 4.64 Mb, 2 million reads x 150 bp -> C = 65x

Speaker Bullets:
* Lander-Waterman: fraction of genome not covered ~ e^(-C).
* At 65x virtually every base is covered; gaps come from repeats and bias.
```

```
================================================================================
SLIDE 5: What Annotation Means
================================================================================
  structural annotation: where are the genes, exons, RNAs, repeats?
  functional annotation: what does each product do?

Speaker Bullets:
* Structural: ORFs, gene finders, tRNA/rRNA finders (Lectures 16-19).
* Functional: similarity, domains, GO, pathways (Lectures 20-22).
```

```
================================================================================
SLIDE 6: Annotation Pipelines
================================================================================
  NCBI PGAP      RefSeq prokaryotes (GeneMarkS-2 + protein evidence)
  Prokka/Bakta   fast local bacterial annotation (Prodigal inside)
  Ensembl, NCBI Eukaryotic, BRAKER   eukaryotes with RNA-seq evidence

Speaker Bullets:
* Every pipeline combines ab-initio prediction with evidence from known
  proteins and transcripts.
```

```
================================================================================
SLIDE 7: The Product: a Feature Table
================================================================================
  locus_tag  gene  type  start  end  strand  product
  b0002      thrA  CDS   337    2799  +      fused aspartate kinase/homoserine dehydrogenase 1
  b0008      talB  CDS   8238   9191  +      transaldolase B

Speaker Bullets:
* The course data has such tables for eight genomes (data/annotation/).
* Practicals S03-S08 rebuild part of this table from raw sequence.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Sequence -> assemble -> annotate structurally -> annotate functionally.
* Coverage and read length decide assembly quality.
* Pipelines merge prediction and evidence.

Speaker Bullets:
* Next: how genes were identified before genome sequencing.
```

---

## Detailed Comprehensive Technical Notes

### 1. Shotgun sequencing and assembly

Whole-genome shotgun sequencing fragments DNA randomly and sequences the fragments to high redundancy. An assembler finds overlaps between reads and merges them into **contigs**. Two algorithm families exist: overlap–layout–consensus (used for Sanger and long reads) and de Bruijn graphs (used for short reads, built from k-mers). Paired reads (or long reads) link contigs into **scaffolds**, with gaps of estimated size filled by N.

### 2. Coverage and the Lander–Waterman model

Coverage C = N × L / G (N reads of length L, genome size G). If reads are placed at random, the probability that a base is not covered is e^(−C). At C = 8 this is 0.03 %; at 65× it is negligible. Real gaps arise from repeats longer than the read or insert length, and from sequences that are hard to sequence (very high or low GC).

### 3. Assembly quality

**N50** is the length such that contigs of that length or longer contain half the assembly. Completeness is estimated by searching for single-copy genes expected in the lineage (BUSCO for eukaryotes, CheckM for bacteria). A complete bacterial genome is one circular contig per replicon, now standard with long reads.

### 4. Structural and functional annotation

**Structural annotation** places features: protein-coding genes (ORF finding and gene prediction), tRNA genes (tRNAscan-SE), rRNA genes (barrnap, Infernal with Rfam models), non-coding RNAs, repeats and mobile elements. **Functional annotation** names the products and assigns roles: BLAST against curated proteins, domain searches (InterPro), Gene Ontology terms, EC numbers and pathways (KEGG).

### 5. Pipelines and their output

NCBI's Prokaryotic Genome Annotation Pipeline (PGAP) combines ab-initio prediction (GeneMarkS-2) with alignments to curated protein families (HMMs and BlastRules). Prokka and Bakta run Prodigal for coding genes and add RNA and function searches. The output is a GenBank or GFF3 file whose CDS features carry `locus_tag`, `gene`, `product`, `protein_id` and `/translation`. Our `data/annotation/*_features.tsv` files were extracted from such RefSeq records.

---

## Worked Example: Coverage and Expected Gaps

**Data:** *E. coli* K-12, G = 4,641,652 bp; 400,000 Illumina reads of 150 bp.

**Step 1.** C = 400,000 × 150 / 4,641,652 = 12.9×.  
**Step 2.** Fraction uncovered = e^(−12.9) ≈ 2.4 × 10⁻⁶.  
**Step 3.** Expected uncovered bases ≈ 4,641,652 × 2.4 × 10⁻⁶ ≈ 11 bp, so random gaps are negligible. The assembly will still break at the seven rRNA operons (about 5 kb each, longer than any read) and at IS elements.

---

## Formative In-Class Checks

### Question 1
Define contig and scaffold.  
**Answer:** A contig is a continuous sequence assembled from overlapping reads; a scaffold is an ordered and oriented set of contigs separated by gaps of estimated length.

### Question 2
An assembly has contigs of 50, 30, 10, 5, 5 kb (total 100 kb). What is its N50?  
**Answer:** Sorted lengths 50, 30, ...; the 50-kb contig alone holds half of 100 kb, so N50 = 50 kb.

### Question 3
Which is structural and which functional: (a) assigning GO:0006457 to a gene; (b) predicting the start codon of a gene.  
**Answer:** (a) functional; (b) structural.
