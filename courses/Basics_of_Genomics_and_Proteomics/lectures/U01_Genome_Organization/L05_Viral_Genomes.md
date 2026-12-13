# Lecture 05 — Viral Genomes

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Genome structure in viruses  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 3 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Viral Genomes Break Every Rule
================================================================================
Topic: DNA or RNA, single or double, linear, circular or segmented

* Nucleic acid: DNA or RNA
* Strandedness: single (ss) or double (ds); ssRNA can be + or - sense
* Topology: linear, circular, segmented
* Size: ~1.7 kb (circoviruses) to >2 Mb (Pandoravirus)

Speaker Bullets:
* No cellular genome is made of RNA; many viral genomes are.
* The Baltimore classification groups viruses by how they make mRNA.
```

```
================================================================================
SLIDE 2: The Baltimore Classes
================================================================================
Topic: Seven routes to mRNA

  I    dsDNA            lambda, herpesviruses
  II   ssDNA            phiX174
  III  dsRNA            rotavirus
  IV   (+)ssRNA         SARS-CoV-2, poliovirus
  V    (-)ssRNA         influenza, measles
  VI   ssRNA-RT         HIV
  VII  dsDNA-RT         hepatitis B

Speaker Bullets:
* (+) sense RNA can be translated directly; (-) sense must first be copied.
* Classes VI and VII use reverse transcriptase.
```

```
================================================================================
SLIDE 3: Case 1 - Phage Lambda (NC_001416.1)
================================================================================
Topic: The course's warm-up genome

  48,502 bp, linear dsDNA in the virion, GC 49.9 %
  73 annotated CDS, coding fraction 0.88
  12-nt single-stranded cos ends: GGGCGGCGACCT (left end)

Speaker Bullets:
* The cos ends are complementary; after injection they pair and the genome
  circularises.
* Left half (head and tail genes) is GC-richer (54.9 %) than the right half
  (44.8 %): notebook U01_C2.
```

```
================================================================================
SLIDE 4: Lambda Gene Organisation
================================================================================
Topic: Genes clustered by function and time of expression

  left arm:  head (A, W, B, C, D, E, F) and tail (Z, U, V, G, T, H, M, L, K, I, J)
  centre:    att site, int, xis; recombination (exo, bet, gam)
  right arm: regulation (cI, cro, N, cII, O, P, Q), lysis (S, R, Rz)

Speaker Bullets:
* Functionally related genes sit together and are transcribed together.
* The choice between lysis and lysogeny is set by cI and Cro.
```

```
================================================================================
SLIDE 5: Overlapping Genes
================================================================================
Topic: Using the same DNA twice

* phiX174 (5,386 nt): gene E lies inside gene D in a different frame.
* Lambda: Rz1 lies inside Rz in the +1 frame.
* Small genomes gain coding capacity without getting longer.

Speaker Bullets:
* Overlapping genes constrain evolution: one mutation can change two proteins.
* Gene finders that forbid long overlaps can miss these genes.
```

```
================================================================================
SLIDE 6: Case 2 - SARS-CoV-2 (NC_045512.2)
================================================================================
Topic: A large (+) sense RNA genome

  29,903 nt, single-stranded (+) RNA, 5' cap, 3' poly(A)
  ORF1a / ORF1ab: two-thirds of the genome, polyproteins; -1 frameshift
  structural genes S, E, M, N from subgenomic mRNAs

Speaker Bullets:
* Coronaviruses have among the largest RNA genomes; a proofreading
  exonuclease (nsp14) helps keep them stable.
* Ribosomal frameshifting makes two proteins from overlapping frames.
```

```
================================================================================
SLIDE 7: Segmented Genomes
================================================================================
Topic: Influenza A

  8 segments of (-) sense RNA, ~13.5 kb in total
  each segment encodes 1-2 main proteins (HA, NA, PB1, PB2, PA, NP, M, NS)

Speaker Bullets:
* Co-infection of one cell by two strains can swap segments (reassortment),
  the origin of pandemic strains.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Viral genomes vary in nucleic acid, strandedness, topology and size.
* Small viral genomes are dense and use overlapping genes and frameshifts.
* Lambda: 48.5 kb linear dsDNA with cohesive ends, genes clustered by function.

Speaker Bullets:
* Next: prokaryotic genomes.
```

---

## Detailed Comprehensive Technical Notes

### 1. Diversity of viral genomes

Viruses are the only biological entities with RNA genomes and the only ones with single-stranded DNA genomes of any length. Their genomes range from about 1.7 kb (porcine circovirus) to more than 2.5 Mb (*Pandoravirus salinus*). David Baltimore's scheme groups viruses by the pathway from genome to mRNA; it predicts which enzymes a virus must carry (for example, (−) sense RNA viruses package an RNA-dependent RNA polymerase in the virion).

### 2. Lambda in detail

The RefSeq record NC_001416.1 is the 48,502-bp lambda genome as packaged in the phage head. Facts computed in the course data and notebook U01_C2:

| Property | Value |
|---|---|
| Length | 48,502 bp |
| GC content | 49.86 % |
| Annotated CDS | 73 |
| Coding fraction | 0.878 |
| GC of left half / right half | 54.9 % / 44.8 % |
| Left cohesive end (12 nt) | GGGCGGCGACCT |

The 5′ single-stranded overhangs at the two ends are complementary. After the DNA enters the cell the ends anneal and host ligase seals them, giving a circle. In lysogeny the circle integrates at the bacterial *attB* site by site-specific recombination (Int). In lytic growth it replicates first as theta circles and then as rolling circles, producing concatemers that are cut at *cos* sites by terminase during packaging.

Lambda genes are arranged in functional blocks: head and tail genes on the left arm, integration and recombination in the centre, regulatory genes (cI, cro, N, cII, cIII, O, P, Q) and lysis genes (S, R, Rz) on the right. The GC difference between the arms reflects the mosaic origin of lambdoid phages, which exchange modules by recombination.

### 3. Overlapping genes and frameshifts

ΦX174, only 5,386 nt, encodes 11 proteins; gene E lies entirely within gene D, and gene B within gene A, in different reading frames. Lambda's Rz1 lies within Rz. RNA viruses use **programmed ribosomal frameshifting**: in SARS-CoV-2 a slippery sequence and a downstream pseudoknot shift about a third of ribosomes into the −1 frame, extending ORF1a into ORF1ab. Two genes in our lambda feature table share a stop codon with another gene in the same frame (U03_C2 counts 73 CDS but 71 distinct stops), a case of in-frame overlapping coding sequences.

### 4. RNA genome examples

- **SARS-CoV-2** (NC_045512.2): 29,903 nt (+) sense RNA. ORF1ab encodes 16 non-structural proteins cut from polyproteins; structural and accessory proteins are translated from nested subgenomic mRNAs.
- **Influenza A**: eight (−) sense RNA segments of 0.9–2.3 kb. Reassortment between human and animal strains produced the 1957, 1968 and 2009 pandemic viruses.
- **HIV-1**: two copies of a (+) sense RNA of about 9.7 kb, converted to DNA by reverse transcriptase and integrated into the host genome.

---

## Worked Example: Coding Density of Lambda

**Data:** lambda feature table, 73 CDS, coding fraction 0.878 (U01_C1).

**Step 1.** Coding bases ≈ 0.878 × 48,502 = 42,585 bp.  
**Step 2.** Non-coding ≈ 5,917 bp, about 12 % of the genome: promoters, operators (O_L, O_R), *att*, *cos* and terminators.  
**Step 3.** Average CDS length ≈ 42,585 / 73 ≈ 583 bp (≈ 194 codons). Overlapping genes mean the coding bases are counted once, so the sum of CDS lengths is a little larger.

---

## Formative In-Class Checks

### Question 1
A virus has a single-stranded RNA genome that cannot be translated directly. Which Baltimore class, and what enzyme must the virion carry?  
**Answer:** Class V, (−) sense RNA; it must carry an RNA-dependent RNA polymerase.

### Question 2
What are lambda's cos ends and what do they allow?  
**Answer:** Complementary 12-nt single-stranded 5′ overhangs; they let the linear genome circularise after infection and mark where concatemers are cut during packaging.

### Question 3
Give two ways small viral genomes increase coding capacity.  
**Answer:** Overlapping genes in different reading frames, and programmed ribosomal frameshifting (also alternative splicing in some DNA viruses).
