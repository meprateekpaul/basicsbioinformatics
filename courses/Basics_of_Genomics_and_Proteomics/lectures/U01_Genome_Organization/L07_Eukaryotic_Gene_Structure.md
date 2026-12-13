# Lecture 07 — Eukaryotic Gene Structure: Exons and Introns

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Introns and exons  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 4 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Split Genes
================================================================================
Topic: The 1977 surprise

* Adenovirus mRNAs hybridised to DNA left loops of unpaired DNA (R-loops):
  the mRNA was made from separated pieces of the gene.
* Exon: segment present in the mature RNA. Intron: removed by splicing.

Speaker Bullets:
* Discovered by the Sharp and Roberts laboratories (Nobel Prize 1993).
* Exons include UTRs, so "exon" is not the same as "coding".
```

```
================================================================================
SLIDE 2: Anatomy of a Protein-Coding Gene
================================================================================
Topic: From promoter to poly(A) site

  promoter -> [5'UTR | CDS exon 1] - intron 1 - [exon 2] - intron 2 - [exon 3 | 3'UTR] -> poly(A)

* Promoter (TATA box, initiator), enhancers far away
* Splice signals: GT...AG at intron ends, branch point A
* Start codon ATG in exon; stop codon; polyadenylation signal AATAAA

Speaker Bullets:
* The "GT-AG rule" covers more than 99 % of human introns.
```

```
================================================================================
SLIDE 3: Case 1 - Human HBB (NG_059281.1)
================================================================================
Topic: A small, compact gene

  3 exons: 142, 223, 263 bp       2 introns: 130, 850 bp
  gene span 1,608 bp; mRNA 628 nt; CDS 444 bp -> 147 aa
  coding fraction of the span: 0.276

Speaker Bullets:
* Values computed from the GenBank record in notebook U01_C3.
* Sickle-cell mutation: codon 6 GAG -> GTG (Glu -> Val) in exon 1.
```

```
================================================================================
SLIDE 4: Case 2 - Human TP53 (NM_000546.5 within NG_017013.2)
================================================================================
Topic: A long gene with a non-coding first exon

  11 exons; exon 1 (174 bp) is entirely 5' UTR; exon 3 is only 22 bp
  intron 1: 10,754 bp
  span 19,149 bp; mRNA 2,591 nt; CDS 1,182 bp -> 393 aa
  coding fraction of the span: 0.062

Speaker Bullets:
* The protein-coding part is 6 % of the gene; the rest is intron and UTR.
* The neighbouring gene WRAP53 overlaps TP53 on the opposite strand.
```

```
================================================================================
SLIDE 5: Splicing
================================================================================
Topic: The spliceosome

* snRNPs U1, U2, U4/U6, U5 recognise 5' splice site, branch point, 3' site.
* Two transesterifications release the intron as a lariat.

Speaker Bullets:
* Introns are removed co-transcriptionally in most genes.
* Splice-site mutations are a common cause of genetic disease
  (for example several beta-thalassaemia alleles in HBB intron 1).
```

```
================================================================================
SLIDE 6: Alternative Splicing
================================================================================
Topic: One gene, several proteins

* Exon skipping, alternative 5' or 3' splice sites, intron retention,
  mutually exclusive exons, alternative promoters and poly(A) sites.
* TP53: the RefSeq region NG_017013.2 annotates 8 protein records
  (isoforms a, b, c, ...); two different transcripts give isoform a.

Speaker Bullets:
* Over 90 % of human multi-exon genes are alternatively spliced.
* This is one reason the proteome is larger than the gene count (Unit 2).
```

```
================================================================================
SLIDE 7: Organelle Genomes
================================================================================
Topic: Mitochondria and chloroplasts

  human mtDNA: 16,569 bp circle, 13 protein genes, 22 tRNA, 2 rRNA
  plant chloroplast DNA: ~120-160 kb, ~100-120 genes

Speaker Bullets:
* Organelle genomes are remnants of bacterial endosymbionts.
* Human mtDNA has almost no non-coding DNA except the D-loop.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Eukaryotic genes are split: exons (kept) and introns (spliced out).
* HBB: 3 exons, coding fraction 0.28; TP53: 11 exons, coding fraction 0.06.
* Alternative splicing gives several proteins per gene.

Speaker Bullets:
* Quiz 1 (Unit 1) this week. Notebook U01_C3 reproduces these numbers.
```

---

## Detailed Comprehensive Technical Notes

### 1. Parts of a eukaryotic gene

A protein-coding gene transcribed by RNA polymerase II has a **core promoter** (TATA box about 25–30 bp upstream in some genes, initiator element at the start site) and more distant **enhancers**. The primary transcript (pre-mRNA) contains exons and introns. Processing adds a 5′ cap, removes introns and adds a poly(A) tail after cleavage downstream of the AAUAAA signal. The mature mRNA has a 5′ UTR, the coding sequence (start codon to stop codon) and a 3′ UTR.

### 2. Introns

Spliceosomal introns start with GT and end with AG (GU–AG in RNA), with a branch-point adenine 18–40 nt upstream of the 3′ end and a polypyrimidine tract. Intron length varies enormously: *HBB* intron 1 is 130 bp while *TP53* intron 1 is 10,754 bp. Yeast has introns in only about 280 genes; human genes have on average about eight to nine introns.

### 3. Two genes from the course data

Values from `data/human_genes/` (GenBank records NG_059281.1 and NG_017013.2), computed in notebook U01_C3:

| Property | *HBB* | *TP53* (NM_000546.5) |
|---|---|---|
| Exons | 3 (142, 223, 263 bp) | 11 (exon 1 = 174 bp, exon 3 = 22 bp) |
| Introns | 130, 850 bp | 10 (intron 1 = 10,754 bp) |
| Gene span | 1,608 bp | 19,149 bp |
| Mature mRNA | 628 nt | 2,591 nt |
| CDS | 444 bp | 1,182 bp |
| Protein | 147 aa | 393 aa |
| Coding fraction of span | 0.276 | 0.062 |

CDS length = 3 × (protein length + 1) because the stop codon is included: 3 × 148 = 444 and 3 × 394 = 1,182.

### 4. Alternative splicing and isoforms

Alternative splicing patterns: cassette exons (skipped or included), alternative 5′ and 3′ splice sites, retained introns and mutually exclusive exons; alternative promoters and polyadenylation sites also change the transcript. The *TP53* RefSeqGene record annotates eight protein (CDS) records. Two transcripts that differ in their 5′ UTR (NP_000537.3 and NP_001119584.1) encode the same 393-aa isoform a. The other six records are isoforms b–g of 209–354 aa, made by alternative splicing near the 3′ end (which changes the C-terminus) and by internal promoters or start codons (which remove part of the N-terminus). Together these 8 records give 7 distinct proteins from one gene. The same region also contains four CDS records of *WRAP53* on the opposite strand.

### 5. Organelle genomes

Mitochondria and chloroplasts descend from an α-proteobacterium and a cyanobacterium. Their genomes are small because most genes moved to the nucleus. Human mtDNA (16,569 bp) encodes 13 respiratory-chain proteins, 22 tRNAs and 2 rRNAs, with overlapping genes (ATP8/ATP6) and stop codons completed by polyadenylation.

---

## Worked Example: Coding Fraction of HBB

**Data:** exon lengths 142, 223, 263 bp; intron lengths 130, 850 bp; CDS 444 bp.

**Step 1. Span** = 142 + 130 + 223 + 850 + 263 = 1,608 bp.  
**Step 2. mRNA** (exons only) = 142 + 223 + 263 = 628 nt.  
**Step 3. UTRs** = 628 − 444 = 184 nt (5′ and 3′ combined).  
**Step 4. Coding fraction** = 444 / 1,608 = 0.276.  
**Compare:** the whole *E. coli* chromosome has a coding fraction of 0.86, and *TP53* only 0.062.

---

## Formative In-Class Checks

### Question 1
A protein has 393 amino acids. How long is its CDS including the stop codon?  
**Answer:** (393 + 1) × 3 = 1,182 bp.

### Question 2
Why is "exon" not a synonym for "coding sequence"?  
**Answer:** Exons also include 5′ and 3′ UTRs; *TP53* exon 1 contains no coding sequence at all.

### Question 3
Name three types of alternative splicing.  
**Answer:** Exon skipping, alternative 5′ or 3′ splice-site choice, intron retention (also mutually exclusive exons).
