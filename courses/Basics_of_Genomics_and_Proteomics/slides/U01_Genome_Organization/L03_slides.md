---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 03: The C-value Paradox"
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
# Lecture 03 — The C-value Paradox
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: The Paradox

```text
Topic: Why is a salamander genome ten times a human genome?

  human     3.10 Gb    20,054 protein-coding genes
  axolotl  29.1 Gb     24,121 protein-coding genes
  onion    ~16 Gb      (about five human genomes)
```

**Speaker notes:**
* C-value: haploid DNA content. Paradox: it does not correlate with the
  complexity of the organism.
* Named by C.A. Thomas (1971); the observation dates from the 1950s.

<!--
* C-value: haploid DNA content. Paradox: it does not correlate with the
  complexity of the organism.
* Named by C.A. Thomas (1971); the observation dates from the 1950s.
-->


---

## Slide 2: Two Questions in One

```text
Topic: From "paradox" to "enigma"

* Question 1 (resolved): why is there more DNA than genes need?
  -> most eukaryotic DNA is non-coding.
* Question 2 (still studied): why does the amount of non-coding DNA vary so
  much between related species?
```

**Speaker notes:**
* T.R. Gregory proposed "C-value enigma" because the first question has an
  answer and the second is a set of questions, not a contradiction.

<!--
* T.R. Gregory proposed "C-value enigma" because the first question has an
  answer and the second is a set of questions, not a contradiction.
-->


---

## Slide 3: Where the Extra DNA Is

```text
Topic: Composition of the human genome (approximate)

  protein-coding exons            ~1.5 %
  introns                         ~25 %
  transposable-element derived    ~45 %
  other repeats, intergenic       rest
```

**Speaker notes:**
* Most of the genome is non-coding; about half is recognisably derived from
  transposable elements (LINEs, SINEs, LTR elements, DNA transposons).
* Some non-coding DNA is regulatory or encodes functional RNAs.

<!--
* Most of the genome is non-coding; about half is recognisably derived from
  transposable elements (LINEs, SINEs, LTR elements, DNA transposons).
* Some non-coding DNA is regulatory or encodes functional RNAs.
-->


---

## Slide 4: Mechanisms that Enlarge Genomes

```text
Topic: How genomes grow

* Transposable element proliferation (main driver in maize, axolotl, lungfish).
* Whole-genome duplication / polyploidy (wheat, many plants; ancient in vertebrates).
* Segmental duplications and tandem gene duplication.
* Expansion of introns and intergenic regions.
```

**Speaker notes:**
* Maize (2.18 Gb): most of the genome is LTR retrotransposons.
* Genomes also shrink by deletion; the balance sets the size.

<!--
* Maize (2.18 Gb): most of the genome is LTR retrotransposons.
* Genomes also shrink by deletion; the balance sets the size.
-->


---

## Slide 5: Compact Eukaryotic Genomes

```text
Topic: The other end of the scale

  yeast S. cerevisiae   12.1 Mb   few introns (~280 genes have one)
  pufferfish Takifugu  ~390 Mb   a compact vertebrate
  Arabidopsis           119 Mb   a small plant genome
```

**Speaker notes:**
* The pufferfish has roughly the same gene set as other vertebrates in about
  one-eighth of the human genome size.
* Compact genomes have short introns and few repeats.

<!--
* The pufferfish has roughly the same gene set as other vertebrates in about
  one-eighth of the human genome size.
* Compact genomes have short introns and few repeats.
-->


---

## Slide 6: Gene Density Across Life

```text
Topic: From the notebook U01_C1

  bacteria     ~900-1,000 genes / Mb
  yeast        ~500
  fly            ~100
  human          ~6.5
  axolotl        ~0.8
```

**Speaker notes:**
* Density falls as non-coding DNA increases.
* Practical S01 asks you to compute these values and explain the outliers.

<!--
* Density falls as non-coding DNA increases.
* Practical S01 asks you to compute these values and explain the outliers.
-->


---

## Slide 7: Is the Extra DNA Functional?

```text
Topic: A live debate

* Evidence for little function: closely related species differ several-fold in
  size; most sites show no evolutionary constraint (~5-10 % of human genome
  is conserved).
* Evidence for some function: enhancers, non-coding RNAs, structural roles,
  correlation of genome size with cell and nucleus size.
```

**Speaker notes:**
* "Junk" overstates the case, "all functional" overstates the opposite.
* Genome size correlates with cell size and cell-cycle length.

<!--
* "Junk" overstates the case, "all functional" overstates the opposite.
* Genome size correlates with cell size and cell-cycle length.
-->


---

## Slide 8: Summary

```text
* C-value does not track complexity because most eukaryotic DNA is non-coding.
* Transposable elements and polyploidy are the main sources of extra DNA.
* Gene density summarises the effect.
```

**Speaker notes:**
* Next: sequence complexity and repeated DNA (Lecture 4).

<!--
* Next: sequence complexity and repeated DNA (Lecture 4).
-->
