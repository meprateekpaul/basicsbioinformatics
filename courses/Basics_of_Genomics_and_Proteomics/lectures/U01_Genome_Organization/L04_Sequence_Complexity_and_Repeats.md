# Lecture 04 — Sequence Complexity and Repetitive DNA

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** Sequence complexity  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 2 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: What "Sequence Complexity" Means
================================================================================
Topic: How much different sequence is in a genome?

* Complexity = total length of unique (non-repeated) sequence.
* A genome of 1 Mb made of one 1-kb unit repeated 1,000 times has a
  complexity of only 1 kb.

Speaker Bullets:
* Before sequencing, complexity was measured by how fast DNA strands re-pair.
* Repeated sequences find partners quickly; unique sequences slowly.
```

```
================================================================================
SLIDE 2: Reassociation Kinetics (Cot curves)
================================================================================
Topic: Britten and Kohne, 1968

  1. Shear DNA to ~400 bp, melt to single strands.
  2. Let it reanneal; measure the fraction still single-stranded.
  3. Plot against Cot = C0 (mol/L of nucleotide) x t (s), log scale.

[Visual: E. coli gives one smooth step; calf DNA gives three steps]

Speaker Bullets:
* Cot1/2 (half-reassociation) is proportional to complexity for a single
  class of sequence.
* Eukaryotic DNA shows several steps: several frequency classes.
```

```
================================================================================
SLIDE 3: Three Frequency Classes
================================================================================
Topic: Eukaryotic DNA by copy number

  Highly repetitive      >10^5 copies   satellites, telomeres
  Moderately repetitive  10-10^5        transposable elements, rRNA genes
  Unique (single-copy)   1-few          most protein-coding genes

Speaker Bullets:
* Bacterial DNA is almost entirely in the unique class.
* In humans roughly half the genome is repeated.
```

```
================================================================================
SLIDE 4: Tandem Repeats
================================================================================
Topic: Units repeated head to tail

* Satellites: long arrays at centromeres (human alpha-satellite, 171-bp unit).
* Minisatellites (VNTRs): 10-100 bp units; DNA fingerprinting.
* Microsatellites (STRs): 1-6 bp units such as (CA)n; forensic markers.
* Telomeres: (TTAGGG)n in vertebrates.

Speaker Bullets:
* Tandem repeats mutate by slippage, so copy number varies between people.
* EMBOSS etandem finds tandem repeats (Practical S02).
```

```
================================================================================
SLIDE 5: Interspersed Repeats
================================================================================
Topic: Transposable elements scattered through the genome

  LINEs   long interspersed elements, ~6 kb (L1: ~17 % of human genome)
  SINEs   short, ~300 bp (Alu: ~10 %, >1 million copies)
  LTR retrotransposons and endogenous retroviruses (~8 %)
  DNA transposons (~3 %)

Speaker Bullets:
* Retrotransposons copy through an RNA intermediate: copy-and-paste.
* DNA transposons move by cut-and-paste.
* Bacterial equivalents: insertion sequences (IS elements) and transposons.
```

```
================================================================================
SLIDE 6: Repeats in Lambda
================================================================================
Topic: EMBOSS etandem on NC_001416.1 (data/expected)

  Start    End    Size  Count  Identity
  20099  20560     42     11    61.5 %
  21786  21893     27      4    75.9 %
  21468  21557     30      3    80.0 %

Speaker Bullets:
* Even a 48.5-kb phage has a few imperfect tandem arrays, here within the
  tail-fibre region.
* Identity < 100 % means the copies have diverged.
```

```
================================================================================
SLIDE 7: Why Repeats Matter for Bioinformatics
================================================================================
Topic: Assembly, alignment and annotation

* Assembly: reads shorter than a repeat cannot place it; contigs break.
* Alignment: repeated sequence gives many equally good hits.
* Annotation: transposon ORFs look like genes; repeats are masked first
  (RepeatMasker, Dfam).

Speaker Bullets:
* Long reads (>10 kb) solved most bacterial repeats and many human ones.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Complexity = amount of different sequence; measured first by Cot analysis.
* Eukaryotic DNA: unique, moderately and highly repetitive classes.
* Tandem (satellites, mini-, microsatellites) vs interspersed (LINEs, SINEs, LTR, DNA).
* Repeats complicate assembly and annotation.

Speaker Bullets:
* Notebook U01_C2 finds simple tandem repeats in lambda with a regular expression.
```

---

## Detailed Comprehensive Technical Notes

### 1. Reassociation kinetics

When denatured DNA is allowed to reanneal, the rate depends on the concentration of complementary sequences. For a sequence present once per genome the effective concentration is low and reassociation is slow; for a sequence present 10⁵ times it is fast. Britten and Kohne (1968) plotted the fraction of DNA still single-stranded against **Cot** (initial concentration × time). For a genome without repeats (*E. coli*), the curve is a single sigmoid and its midpoint (Cot½) is proportional to genome size. Eukaryotic DNA (calf thymus) gave several steps, revealing classes of sequence with different copy numbers.

### 2. Classes of eukaryotic DNA

| Class | Copy number | Examples |
|---|---|---|
| Highly repetitive | 10⁵–10⁷ | centromeric satellites, telomere repeats |
| Moderately repetitive | 10–10⁵ | LINEs, SINEs, LTR elements, rRNA and histone gene clusters |
| Unique | 1–10 | most protein-coding genes |

### 3. Tandem repeats

- **Satellite DNA**: named because it formed separate ("satellite") bands in CsCl density gradients. Human α-satellite has a 171-bp monomer organised into higher-order repeats at every centromere.
- **Minisatellites** (variable number tandem repeats, VNTRs): units of 10–100 bp; Alec Jeffreys used them for the first DNA fingerprinting (1985).
- **Microsatellites** (short tandem repeats, STRs): units of 1–6 bp; highly polymorphic and used in forensic panels and genetic mapping. Expansions of trinucleotide repeats cause diseases such as Huntington's disease (CAG in *HTT*).

### 4. Interspersed repeats

Transposable elements (TEs) are segments that can move or copy themselves:
- **Class I, retrotransposons**: transcribed to RNA, reverse-transcribed and inserted. LINE-1 (about 6 kb) encodes its own reverse transcriptase; Alu (about 300 bp) is a SINE that relies on LINE-1 proteins.
- **Class II, DNA transposons**: excised and reinserted by a transposase.

In bacteria, insertion sequences (IS elements, 0.7–2.5 kb) encode only a transposase and are flanked by inverted repeats. The IS transposase at the left end of the O157:H7 LEE contig (practice notebook U03_P1) is an example.

### 5. Finding repeats computationally

- **Tandem repeats**: EMBOSS `etandem` (consensus-based), Tandem Repeats Finder; `einverted` for inverted repeats.
- **Interspersed repeats**: RepeatMasker with Dfam or RepBase libraries; masked bases are written in lower case (soft masking) or as N.
- In Practical S02 `etandem -minrepeat 6 -maxrepeat 60 -threshold 20` on lambda reports three arrays (table on Slide 6), and `einverted` with default settings reports none.

---

## Worked Example: Complexity of a Repetitive Genome

A hypothetical genome of 10 Mb contains: 6 Mb of unique sequence; 3 Mb made of a 300-bp element present 10,000 times; 1 Mb of a 10-bp satellite.

**Step 1.** Complexity of each class = length of one copy: 6 Mb, 300 bp and 10 bp.  
**Step 2.** Total complexity ≈ 6,000,310 bp, about 60 % of the genome length.  
**Step 3.** A Cot curve would show three steps: fastest for the satellite, then the 300-bp element, then the unique DNA, with the unique step containing 60 % of the DNA.

---

## Formative In-Class Checks

### Question 1
Why does a repeated sequence reassociate faster than a unique one?  
**Answer:** Its complementary strands are present at higher concentration, so strands meet partners more often.

### Question 2
Classify: (CA)₂₅; Alu; human α-satellite; L1.  
**Answer:** microsatellite (tandem); SINE (interspersed); satellite (tandem); LINE (interspersed).

### Question 3
Why do short sequencing reads fail to assemble across a 6-kb L1 element present in many copies?  
**Answer:** Every read inside the element matches all copies equally well, so the assembler cannot tell which flanking regions are joined.
