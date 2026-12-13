---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 05: Viral Genomes"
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
# Lecture 05 — Viral Genomes
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: Viral Genomes Break Every Rule

```text
Topic: DNA or RNA, single or double, linear, circular or segmented

* Nucleic acid: DNA or RNA
* Strandedness: single (ss) or double (ds); ssRNA can be + or - sense
* Topology: linear, circular, segmented
* Size: ~1.7 kb (circoviruses) to >2 Mb (Pandoravirus)
```

**Speaker notes:**
* No cellular genome is made of RNA; many viral genomes are.
* The Baltimore classification groups viruses by how they make mRNA.

<!--
* No cellular genome is made of RNA; many viral genomes are.
* The Baltimore classification groups viruses by how they make mRNA.
-->


---

## Slide 2: The Baltimore Classes

```text
Topic: Seven routes to mRNA

  I    dsDNA            lambda, herpesviruses
  II   ssDNA            phiX174
  III  dsRNA            rotavirus
  IV   (+)ssRNA         SARS-CoV-2, poliovirus
  V    (-)ssRNA         influenza, measles
  VI   ssRNA-RT         HIV
  VII  dsDNA-RT         hepatitis B
```

**Speaker notes:**
* (+) sense RNA can be translated directly; (-) sense must first be copied.
* Classes VI and VII use reverse transcriptase.

<!--
* (+) sense RNA can be translated directly; (-) sense must first be copied.
* Classes VI and VII use reverse transcriptase.
-->


---

## Slide 3: Case 1 - Phage Lambda (NC_001416.1)

```text
Topic: The course's warm-up genome

  48,502 bp, linear dsDNA in the virion, GC 49.9 %
  73 annotated CDS, coding fraction 0.88
  12-nt single-stranded cos ends: GGGCGGCGACCT (left end)
```

**Speaker notes:**
* The cos ends are complementary; after injection they pair and the genome
  circularises.
* Left half (head and tail genes) is GC-richer (54.9 %) than the right half
  (44.8 %): notebook U01_C2.

<!--
* The cos ends are complementary; after injection they pair and the genome
  circularises.
* Left half (head and tail genes) is GC-richer (54.9 %) than the right half
  (44.8 %): notebook U01_C2.
-->


---

## Slide 4: Lambda Gene Organisation

```text
Topic: Genes clustered by function and time of expression

  left arm:  head (A, W, B, C, D, E, F) and tail (Z, U, V, G, T, H, M, L, K, I, J)
  centre:    att site, int, xis; recombination (exo, bet, gam)
  right arm: regulation (cI, cro, N, cII, O, P, Q), lysis (S, R, Rz)
```

**Speaker notes:**
* Functionally related genes sit together and are transcribed together.
* The choice between lysis and lysogeny is set by cI and Cro.

<!--
* Functionally related genes sit together and are transcribed together.
* The choice between lysis and lysogeny is set by cI and Cro.
-->


---

## Slide 5: Overlapping Genes

```text
Topic: Using the same DNA twice

* phiX174 (5,386 nt): gene E lies inside gene D in a different frame.
* Lambda: Rz1 lies inside Rz in the +1 frame.
* Small genomes gain coding capacity without getting longer.
```

**Speaker notes:**
* Overlapping genes constrain evolution: one mutation can change two proteins.
* Gene finders that forbid long overlaps can miss these genes.

<!--
* Overlapping genes constrain evolution: one mutation can change two proteins.
* Gene finders that forbid long overlaps can miss these genes.
-->


---

## Slide 6: Case 2 - SARS-CoV-2 (NC_045512.2)

```text
Topic: A large (+) sense RNA genome

  29,903 nt, single-stranded (+) RNA, 5' cap, 3' poly(A)
  ORF1a / ORF1ab: two-thirds of the genome, polyproteins; -1 frameshift
  structural genes S, E, M, N from subgenomic mRNAs
```

**Speaker notes:**
* Coronaviruses have among the largest RNA genomes; a proofreading
  exonuclease (nsp14) helps keep them stable.
* Ribosomal frameshifting makes two proteins from overlapping frames.

<!--
* Coronaviruses have among the largest RNA genomes; a proofreading
  exonuclease (nsp14) helps keep them stable.
* Ribosomal frameshifting makes two proteins from overlapping frames.
-->


---

## Slide 7: Segmented Genomes

```text
Topic: Influenza A

  8 segments of (-) sense RNA, ~13.5 kb in total
  each segment encodes 1-2 main proteins (HA, NA, PB1, PB2, PA, NP, M, NS)
```

**Speaker notes:**
* Co-infection of one cell by two strains can swap segments (reassortment),
  the origin of pandemic strains.

<!--
* Co-infection of one cell by two strains can swap segments (reassortment),
  the origin of pandemic strains.
-->


---

## Slide 8: Summary

```text
* Viral genomes vary in nucleic acid, strandedness, topology and size.
* Small viral genomes are dense and use overlapping genes and frameshifts.
* Lambda: 48.5 kb linear dsDNA with cohesive ends, genes clustered by function.
```

**Speaker notes:**
* Next: prokaryotic genomes.

<!--
* Next: prokaryotic genomes.
-->
