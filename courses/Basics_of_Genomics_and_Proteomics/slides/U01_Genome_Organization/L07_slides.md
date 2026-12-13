---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 07: Eukaryotic Gene Structure: Exons and Introns"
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
# Lecture 07 — Eukaryotic Gene Structure: Exons and Introns
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: Split Genes

```text
Topic: The 1977 surprise

* Adenovirus mRNAs hybridised to DNA left loops of unpaired DNA (R-loops):
  the mRNA was made from separated pieces of the gene.
* Exon: segment present in the mature RNA. Intron: removed by splicing.
```

**Speaker notes:**
* Discovered by the Sharp and Roberts laboratories (Nobel Prize 1993).
* Exons include UTRs, so "exon" is not the same as "coding".

<!--
* Discovered by the Sharp and Roberts laboratories (Nobel Prize 1993).
* Exons include UTRs, so "exon" is not the same as "coding".
-->


---

## Slide 2: Anatomy of a Protein-Coding Gene

```text
Topic: From promoter to poly(A) site

  promoter -> [5'UTR | CDS exon 1] - intron 1 - [exon 2] - intron 2 - [exon 3 | 3'UTR] -> poly(A)

* Promoter (TATA box, initiator), enhancers far away
* Splice signals: GT...AG at intron ends, branch point A
* Start codon ATG in exon; stop codon; polyadenylation signal AATAAA
```

**Speaker notes:**
* The "GT-AG rule" covers more than 99 % of human introns.

<!--
* The "GT-AG rule" covers more than 99 % of human introns.
-->


---

## Slide 3: Case 1 - Human HBB (NG_059281.1)

```text
Topic: A small, compact gene

  3 exons: 142, 223, 263 bp       2 introns: 130, 850 bp
  gene span 1,608 bp; mRNA 628 nt; CDS 444 bp -> 147 aa
  coding fraction of the span: 0.276
```

**Speaker notes:**
* Values computed from the GenBank record in notebook U01_C3.
* Sickle-cell mutation: codon 6 GAG -> GTG (Glu -> Val) in exon 1.

<!--
* Values computed from the GenBank record in notebook U01_C3.
* Sickle-cell mutation: codon 6 GAG -> GTG (Glu -> Val) in exon 1.
-->


---

## Slide 4: Case 2 - Human TP53 (NM_000546.5 within NG_017013.2)

```text
Topic: A long gene with a non-coding first exon

  11 exons; exon 1 (174 bp) is entirely 5' UTR; exon 3 is only 22 bp
  intron 1: 10,754 bp
  span 19,149 bp; mRNA 2,591 nt; CDS 1,182 bp -> 393 aa
  coding fraction of the span: 0.062
```

**Speaker notes:**
* The protein-coding part is 6 % of the gene; the rest is intron and UTR.
* The neighbouring gene WRAP53 overlaps TP53 on the opposite strand.

<!--
* The protein-coding part is 6 % of the gene; the rest is intron and UTR.
* The neighbouring gene WRAP53 overlaps TP53 on the opposite strand.
-->


---

## Slide 5: Splicing

```text
Topic: The spliceosome

* snRNPs U1, U2, U4/U6, U5 recognise 5' splice site, branch point, 3' site.
* Two transesterifications release the intron as a lariat.
```

**Speaker notes:**
* Introns are removed co-transcriptionally in most genes.
* Splice-site mutations are a common cause of genetic disease
  (for example several beta-thalassaemia alleles in HBB intron 1).

<!--
* Introns are removed co-transcriptionally in most genes.
* Splice-site mutations are a common cause of genetic disease
  (for example several beta-thalassaemia alleles in HBB intron 1).
-->


---

## Slide 6: Alternative Splicing

```text
Topic: One gene, several proteins

* Exon skipping, alternative 5' or 3' splice sites, intron retention,
  mutually exclusive exons, alternative promoters and poly(A) sites.
* TP53: the RefSeq region NG_017013.2 annotates 8 protein records
  (isoforms a, b, c, ...); two different transcripts give isoform a.
```

**Speaker notes:**
* Over 90 % of human multi-exon genes are alternatively spliced.
* This is one reason the proteome is larger than the gene count (Unit 2).

<!--
* Over 90 % of human multi-exon genes are alternatively spliced.
* This is one reason the proteome is larger than the gene count (Unit 2).
-->


---

## Slide 7: Organelle Genomes

```text
Topic: Mitochondria and chloroplasts

  human mtDNA: 16,569 bp circle, 13 protein genes, 22 tRNA, 2 rRNA
  plant chloroplast DNA: ~120-160 kb, ~100-120 genes
```

**Speaker notes:**
* Organelle genomes are remnants of bacterial endosymbionts.
* Human mtDNA has almost no non-coding DNA except the D-loop.

<!--
* Organelle genomes are remnants of bacterial endosymbionts.
* Human mtDNA has almost no non-coding DNA except the D-loop.
-->


---

## Slide 8: Summary

```text
* Eukaryotic genes are split: exons (kept) and introns (spliced out).
* HBB: 3 exons, coding fraction 0.28; TP53: 11 exons, coding fraction 0.06.
* Alternative splicing gives several proteins per gene.
```

**Speaker notes:**
* Quiz 1 (Unit 1) this week. Notebook U01_C3 reproduces these numbers.

<!--
* Quiz 1 (Unit 1) this week. Notebook U01_C3 reproduces these numbers.
-->
