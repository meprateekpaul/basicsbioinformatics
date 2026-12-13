---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 04: Sequence Complexity and Repetitive DNA"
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
# Lecture 04 — Sequence Complexity and Repetitive DNA
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 1:** Organization and Structure of Genomes
**Learning outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.


---

## Slide 1: What "Sequence Complexity" Means

```text
Topic: How much different sequence is in a genome?

* Complexity = total length of unique (non-repeated) sequence.
* A genome of 1 Mb made of one 1-kb unit repeated 1,000 times has a
  complexity of only 1 kb.
```

**Speaker notes:**
* Before sequencing, complexity was measured by how fast DNA strands re-pair.
* Repeated sequences find partners quickly; unique sequences slowly.

<!--
* Before sequencing, complexity was measured by how fast DNA strands re-pair.
* Repeated sequences find partners quickly; unique sequences slowly.
-->


---

## Slide 2: Reassociation Kinetics (Cot curves)

```text
Topic: Britten and Kohne, 1968

  1. Shear DNA to ~400 bp, melt to single strands.
  2. Let it reanneal; measure the fraction still single-stranded.
  3. Plot against Cot = C0 (mol/L of nucleotide) x t (s), log scale.

[Visual: E. coli gives one smooth step; calf DNA gives three steps]
```

**Speaker notes:**
* Cot1/2 (half-reassociation) is proportional to complexity for a single
  class of sequence.
* Eukaryotic DNA shows several steps: several frequency classes.

<!--
* Cot1/2 (half-reassociation) is proportional to complexity for a single
  class of sequence.
* Eukaryotic DNA shows several steps: several frequency classes.
-->


---

## Slide 3: Three Frequency Classes

```text
Topic: Eukaryotic DNA by copy number

  Highly repetitive      >10^5 copies   satellites, telomeres
  Moderately repetitive  10-10^5        transposable elements, rRNA genes
  Unique (single-copy)   1-few          most protein-coding genes
```

**Speaker notes:**
* Bacterial DNA is almost entirely in the unique class.
* In humans roughly half the genome is repeated.

<!--
* Bacterial DNA is almost entirely in the unique class.
* In humans roughly half the genome is repeated.
-->


---

## Slide 4: Tandem Repeats

```text
Topic: Units repeated head to tail

* Satellites: long arrays at centromeres (human alpha-satellite, 171-bp unit).
* Minisatellites (VNTRs): 10-100 bp units; DNA fingerprinting.
* Microsatellites (STRs): 1-6 bp units such as (CA)n; forensic markers.
* Telomeres: (TTAGGG)n in vertebrates.
```

**Speaker notes:**
* Tandem repeats mutate by slippage, so copy number varies between people.
* EMBOSS etandem finds tandem repeats (Practical S02).

<!--
* Tandem repeats mutate by slippage, so copy number varies between people.
* EMBOSS etandem finds tandem repeats (Practical S02).
-->


---

## Slide 5: Interspersed Repeats

```text
Topic: Transposable elements scattered through the genome

  LINEs   long interspersed elements, ~6 kb (L1: ~17 % of human genome)
  SINEs   short, ~300 bp (Alu: ~10 %, >1 million copies)
  LTR retrotransposons and endogenous retroviruses (~8 %)
  DNA transposons (~3 %)
```

**Speaker notes:**
* Retrotransposons copy through an RNA intermediate: copy-and-paste.
* DNA transposons move by cut-and-paste.
* Bacterial equivalents: insertion sequences (IS elements) and transposons.

<!--
* Retrotransposons copy through an RNA intermediate: copy-and-paste.
* DNA transposons move by cut-and-paste.
* Bacterial equivalents: insertion sequences (IS elements) and transposons.
-->


---

## Slide 6: Repeats in Lambda

```text
Topic: EMBOSS etandem on NC_001416.1 (data/expected)

  Start    End    Size  Count  Identity
  20099  20560     42     11    61.5 %
  21786  21893     27      4    75.9 %
  21468  21557     30      3    80.0 %
```

**Speaker notes:**
* Even a 48.5-kb phage has a few imperfect tandem arrays, here within the
  tail-fibre region.
* Identity < 100 % means the copies have diverged.

<!--
* Even a 48.5-kb phage has a few imperfect tandem arrays, here within the
  tail-fibre region.
* Identity < 100 % means the copies have diverged.
-->


---

## Slide 7: Why Repeats Matter for Bioinformatics

```text
Topic: Assembly, alignment and annotation

* Assembly: reads shorter than a repeat cannot place it; contigs break.
* Alignment: repeated sequence gives many equally good hits.
* Annotation: transposon ORFs look like genes; repeats are masked first
  (RepeatMasker, Dfam).
```

**Speaker notes:**
* Long reads (>10 kb) solved most bacterial repeats and many human ones.

<!--
* Long reads (>10 kb) solved most bacterial repeats and many human ones.
-->


---

## Slide 8: Summary

```text
* Complexity = amount of different sequence; measured first by Cot analysis.
* Eukaryotic DNA: unique, moderately and highly repetitive classes.
* Tandem (satellites, mini-, microsatellites) vs interspersed (LINEs, SINEs, LTR, DNA).
* Repeats complicate assembly and annotation.
```

**Speaker notes:**
* Notebook U01_C2 finds simple tandem repeats in lambda with a regular expression.

<!--
* Notebook U01_C2 finds simple tandem repeats in lambda with a regular expression.
-->
