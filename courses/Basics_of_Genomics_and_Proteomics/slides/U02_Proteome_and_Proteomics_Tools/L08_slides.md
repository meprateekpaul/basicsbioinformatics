---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 08: The Proteome"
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
# Lecture 08 — The Proteome
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO2 — Distinguish genome, transcriptome and proteome, and explain why the proteome cannot be read directly off the genome.


---

## Slide 1: Defining the Proteome

```text
Topic: PROTEin complement of a genOME

* Term coined by Marc Wilkins (1994-1995).
* The set of proteins expressed by a genome, cell or tissue at a given time
  under given conditions.
```

**Speaker notes:**
* Unlike the genome, the proteome is not one fixed list: it depends on cell
  type, developmental stage, environment and time.

<!--
* Unlike the genome, the proteome is not one fixed list: it depends on cell
  type, developmental stage, environment and time.
-->


---

## Slide 2: One Gene, Many Proteins

```text
Topic: Why the proteome is larger than the gene list

  ~20,000 human protein-coding genes
  -> alternative splicing and promoters  (TP53: 7 isoforms in RefSeq)
  -> post-translational modifications   (>400 PTM types)
  -> proteolytic processing              (signal peptides, pro-proteins)
  = many distinct "proteoforms"
```

**Speaker notes:**
* A proteoform is one specific molecular form of a protein: sequence plus
  all its modifications.

<!--
* A proteoform is one specific molecular form of a protein: sequence plus
  all its modifications.
-->


---

## Slide 3: Post-Translational Modifications

```text
Topic: Chemistry added after translation

  phosphorylation   (S, T, Y)          +79.966 Da
  acetylation       (K, N-terminus)    +42.011 Da
  glycosylation     (N, S/T)           variable
  ubiquitination    (K)                +114.043 Da (GG remnant after trypsin)
  disulfide bonds, lipidation, methylation, ...
```

**Speaker notes:**
* Mass shifts are how mass spectrometry detects PTMs (Lecture 13).
* Phosphorylation changes charge, so a spot moves along the pI axis on a 2D gel.

<!--
* Mass shifts are how mass spectrometry detects PTMs (Lecture 13).
* Phosphorylation changes charge, so a spot moves along the pI axis on a 2D gel.
-->


---

## Slide 4: Processing and Localisation

```text
Topic: The mature protein differs from the gene product

* E. coli OmpA: 346-aa precursor, 21-aa signal peptide removed on export.
* Insulin: preproinsulin -> proinsulin -> A and B chains.
* N-terminal methionine often removed in bacteria.
```

**Speaker notes:**
* Predicted mass from the gene is the precursor mass; the gel shows the
  mature protein (U02_C1 "common mistakes").

<!--
* Predicted mass from the gene is the precursor mass; the gel shows the
  mature protein (U02_C1 "common mistakes").
-->


---

## Slide 5: The Proteome Is Dynamic

```text
Topic: Abundance changes with condition

* Synthesis and degradation set abundance; half-lives from minutes to days.
* E. coli heat shock: DnaK, GroEL rise within minutes.
* Dynamic range in human plasma: albumin ~40 mg/mL vs cytokines ~pg/mL
  (10 orders of magnitude).
```

**Speaker notes:**
* No current method sees the whole range at once; abundant proteins mask
  rare ones.

<!--
* No current method sees the whole range at once; abundant proteins mask
  rare ones.
-->


---

## Slide 6: Sizes of Proteomes

```text
Topic: Predicted proteomes from genome annotation

  M. genitalium      504 proteins (RefSeq CDS in course data)
  E. coli K-12       4,290 protein-coding genes
  yeast              6,021
  human              20,054 genes, >100,000 isoforms
```

**Speaker notes:**
* A "reference proteome" in UniProt is the predicted set of proteins from
  one genome, one isoform per gene in its canonical set.

<!--
* A "reference proteome" in UniProt is the predicted set of proteins from
  one genome, one isoform per gene in its canonical set.
-->


---

## Slide 7: Measuring the Proteome

```text
Topic: The rest of Unit 2

  separate   -> 2D-PAGE (L10), liquid chromatography (L11)
  measure    -> mass spectrometry (L12)
  identify   -> peptide mass fingerprinting, MS/MS (L13)
  interpret  -> database search, repositories (L14)
```

**Speaker notes:**
* No amplification method exists for proteins (no protein PCR), so detection
  depends on abundance.

<!--
* No amplification method exists for proteins (no protein PCR), so detection
  depends on abundance.
-->


---

## Slide 8: Summary

```text
* Proteome: all proteins of a cell or organism in a given state.
* Splicing, PTMs and processing make many proteoforms per gene.
* The proteome is dynamic and spans a huge concentration range.
```

**Speaker notes:**
* Next: what genomics and proteomics each measure (Lecture 9).

<!--
* Next: what genomics and proteomics each measure (Lecture 9).
-->
