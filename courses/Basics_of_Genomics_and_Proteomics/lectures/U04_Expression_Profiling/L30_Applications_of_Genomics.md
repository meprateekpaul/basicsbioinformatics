# Lecture 30 — Applications of Genome Analysis and Genomics; Course Wrap-up

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Applications of genome analysis and genomics  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 15 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Medicine I - Disease Genes
================================================================================
* Mendelian disease genes: positional cloning (CFTR 1989) -> exome and
  genome sequencing in diagnosis today.
* Common disease: genome-wide association studies (GWAS).

Speaker Bullets:
* Clinical exome/genome sequencing diagnoses a substantial fraction of
  rare-disease patients who had no diagnosis before.
```

```
================================================================================
SLIDE 2: Medicine II - Pharmacogenomics and Cancer
================================================================================
* Variants in drug-metabolising genes (CYP2C19, CYP2D6, TPMT) change dose
  or drug choice.
* Tumour sequencing finds actionable mutations (EGFR, BRAF V600E).
* Expression signatures classify tumours (breast cancer subtypes).

Speaker Bullets:
* Links to CBBI-612 (Clinical Bioinformatics).
```

```
================================================================================
SLIDE 3: Pathogen Genomics
================================================================================
* Outbreak tracing by whole-genome SNP comparison (E. coli O157:H7,
  Salmonella, M. tuberculosis).
* Resistance gene detection from genomes.
* SARS-CoV-2 variant surveillance.

Speaker Bullets:
* The K-12 vs O157:H7 comparison of Lecture 23 is the same toolkit.
```

```
================================================================================
SLIDE 4: Agriculture
================================================================================
* Marker-assisted selection and genomic selection in crops and livestock.
* Rice and wheat genomes: disease-resistance and yield genes.
* Genome editing targets chosen from genome annotation.

Speaker Bullets:
* Polyploid crops (wheat, 14.6 Gb) needed long-read assemblies.
```

```
================================================================================
SLIDE 5: Evolution
================================================================================
* Comparative genomics dates duplications and gene losses.
* Ancient DNA: Neanderthal genome and admixture in modern humans.
* Genome reduction in endosymbionts (Buchnera, Lecture 6).

Speaker Bullets:
* Unit 1's genome sizes and Unit 3's orthologs are evolutionary data.
```

```
================================================================================
SLIDE 6: Metagenomics
================================================================================
* Sequence DNA from a whole community without culture.
* Gene finding with Prodigal -p meta on short contigs (as for lambda, LEE).
* Human gut microbiome, ocean surveys, soil.

Speaker Bullets:
* Metagenome-assembled genomes now outnumber cultured reference genomes
  for many lineages.
```

```
================================================================================
SLIDE 7: The Course in One Pipeline
================================================================================
  genome organisation (U1) -> sequence -> assemble -> find genes (U3) ->
  assign function (U3) -> compare (U3) -> measure proteins (U2) and
  transcripts (U4) -> biology

Speaker Bullets:
* Every step has a wet-lab measurement behind it and a confidence to report.
```

```
================================================================================
SLIDE 8: Where Next
================================================================================
  CBBI-507 Computational Analysis of Biomolecules
  CBBI-508 Biological Databases
  CBBI-615 Next Generation Sequencing
  CBBI-612 Clinical Bioinformatics

Speaker Bullets:
* Mini-project due this week; practical exam in session 15.
```

---

## Detailed Comprehensive Technical Notes

### 1. Human genetics and medicine

Before genome sequencing, disease genes were found by positional cloning. Today exome or genome sequencing of a patient and parents identifies candidate variants, which are filtered by frequency in population databases (gnomAD), predicted effect and inheritance pattern. Genome-wide association studies test hundreds of thousands of common variants for association with common traits; most associated variants lie in non-coding regulatory DNA, which is why the expression and annotation methods of this course matter for interpreting them.

### 2. Pharmacogenomics and cancer genomics

Germline variants in drug-metabolising enzymes alter drug exposure; for example, *CYP2C19* loss-of-function alleles reduce activation of clopidogrel, and *TPMT* deficiency makes thiopurines toxic. Tumour genomes carry somatic mutations; some are targets of specific drugs (EGFR inhibitors in lung cancer, BRAF inhibitors in melanoma). Expression signatures (for example PAM50 for breast cancer) classify tumours into subtypes with different prognosis.

### 3. Microbial genomics

Whole-genome sequencing is the reference method for outbreak investigation in public-health laboratories: isolates differing by a few SNPs belong to one transmission chain. Genome comparison also predicts antibiotic resistance and virulence (Shiga toxin genes in O157:H7). During the COVID-19 pandemic, genome sequencing tracked SARS-CoV-2 variants worldwide.

### 4. Agriculture and evolution

Genomic selection uses genome-wide markers to predict breeding values. Reference genomes of crops guide genome editing. Comparative genomics reconstructs gene family histories, whole-genome duplications and genome reduction; ancient DNA studies revealed that non-African humans carry about 1–2 % Neanderthal ancestry.

### 5. Metagenomics

Shotgun sequencing of DNA from environmental or host-associated samples, followed by assembly, binning and annotation, reveals uncultured organisms and community functions. Gene prediction on fragmented metagenomic contigs uses models such as Prodigal's metagenomic mode, the same mode used for the short lambda genome and the LEE contig in this course.

---

## Worked Example: Outbreak Reasoning

Five O157:H7 isolates from patients are sequenced. Pairwise SNP distances: isolates 1–4 differ by 0–3 SNPs from each other; isolate 5 differs from all by more than 150 SNPs.

**Step 1.** Isolates 1–4 likely share a recent common source (outbreak cluster).  
**Step 2.** Isolate 5 is a sporadic case unrelated to the cluster.  
**Step 3.** Gene content check: all carry *stx2* and the LEE (as in Sakai), confirming the pathotype; differences in prophage content can add resolution.

---

## Formative In-Class Checks

### Question 1
Give one application of genomics in each of medicine, agriculture and public health.  
**Answer:** Diagnosis of rare genetic disease by exome sequencing; genomic selection in crop breeding; outbreak tracing of food-borne bacteria by genome SNPs.

### Question 2
Why does Prodigal's metagenomic mode suit metagenome contigs?  
**Answer:** Contigs are short and from unknown organisms, too short to train a model, so pre-trained models selected by GC content are used.

### Question 3
How does expression profiling help interpret GWAS results?  
**Answer:** Most associated variants are non-coding; expression data (for example, which genes change with the variant, eQTLs) point to the gene and tissue affected.
