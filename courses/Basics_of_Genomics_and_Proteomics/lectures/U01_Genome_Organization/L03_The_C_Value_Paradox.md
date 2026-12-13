# Lecture 03 — The C-value Paradox

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 1:** Organization and Structure of Genomes  
**Syllabus Topic:** C-value paradox; genome size  
**Primary Learning Outcome:** LO1 — Describe how viral, prokaryotic and eukaryotic genomes are organised, and explain why genome size does not track organism complexity.  
**Teaching week:** 2 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: The Paradox
================================================================================
Topic: Why is a salamander genome ten times a human genome?

  human     3.10 Gb    20,054 protein-coding genes
  axolotl  29.1 Gb     24,121 protein-coding genes
  onion    ~16 Gb      (about five human genomes)

Speaker Bullets:
* C-value: haploid DNA content. Paradox: it does not correlate with the
  complexity of the organism.
* Named by C.A. Thomas (1971); the observation dates from the 1950s.
```

```
================================================================================
SLIDE 2: Two Questions in One
================================================================================
Topic: From "paradox" to "enigma"

* Question 1 (resolved): why is there more DNA than genes need?
  -> most eukaryotic DNA is non-coding.
* Question 2 (still studied): why does the amount of non-coding DNA vary so
  much between related species?

Speaker Bullets:
* T.R. Gregory proposed "C-value enigma" because the first question has an
  answer and the second is a set of questions, not a contradiction.
```

```
================================================================================
SLIDE 3: Where the Extra DNA Is
================================================================================
Topic: Composition of the human genome (approximate)

  protein-coding exons            ~1.5 %
  introns                         ~25 %
  transposable-element derived    ~45 %
  other repeats, intergenic       rest

Speaker Bullets:
* Most of the genome is non-coding; about half is recognisably derived from
  transposable elements (LINEs, SINEs, LTR elements, DNA transposons).
* Some non-coding DNA is regulatory or encodes functional RNAs.
```

```
================================================================================
SLIDE 4: Mechanisms that Enlarge Genomes
================================================================================
Topic: How genomes grow

* Transposable element proliferation (main driver in maize, axolotl, lungfish).
* Whole-genome duplication / polyploidy (wheat, many plants; ancient in vertebrates).
* Segmental duplications and tandem gene duplication.
* Expansion of introns and intergenic regions.

Speaker Bullets:
* Maize (2.18 Gb): most of the genome is LTR retrotransposons.
* Genomes also shrink by deletion; the balance sets the size.
```

```
================================================================================
SLIDE 5: Compact Eukaryotic Genomes
================================================================================
Topic: The other end of the scale

  yeast S. cerevisiae   12.1 Mb   few introns (~280 genes have one)
  pufferfish Takifugu  ~390 Mb   a compact vertebrate
  Arabidopsis           119 Mb   a small plant genome

Speaker Bullets:
* The pufferfish has roughly the same gene set as other vertebrates in about
  one-eighth of the human genome size.
* Compact genomes have short introns and few repeats.
```

```
================================================================================
SLIDE 6: Gene Density Across Life
================================================================================
Topic: From the notebook U01_C1

  bacteria     ~900-1,000 genes / Mb
  yeast        ~500
  fly            ~100
  human          ~6.5
  axolotl        ~0.8

Speaker Bullets:
* Density falls as non-coding DNA increases.
* Practical S01 asks you to compute these values and explain the outliers.
```

```
================================================================================
SLIDE 7: Is the Extra DNA Functional?
================================================================================
Topic: A live debate

* Evidence for little function: closely related species differ several-fold in
  size; most sites show no evolutionary constraint (~5-10 % of human genome
  is conserved).
* Evidence for some function: enhancers, non-coding RNAs, structural roles,
  correlation of genome size with cell and nucleus size.

Speaker Bullets:
* "Junk" overstates the case, "all functional" overstates the opposite.
* Genome size correlates with cell size and cell-cycle length.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* C-value does not track complexity because most eukaryotic DNA is non-coding.
* Transposable elements and polyploidy are the main sources of extra DNA.
* Gene density summarises the effect.

Speaker Bullets:
* Next: sequence complexity and repeated DNA (Lecture 4).
```

---

## Detailed Comprehensive Technical Notes

### 1. Statement of the paradox

By the 1950s it was known that DNA content per haploid nucleus is constant within a species (hence "C" for constant) but varies widely between species. The expectation was that more complex organisms need more genes and therefore more DNA. Measurements did not support this: some amphibians, lungfish and lilies have many times the DNA content of mammals. Thomas (1971) called this the **C-value paradox**.

### 2. Resolution of the first part

The discovery of introns (1977), repetitive DNA (Britten and Kohne 1968, from reassociation kinetics) and transposable elements showed that most eukaryotic DNA is not protein-coding. Genome size therefore measures total DNA, not gene content. In humans protein-coding exons are about 1.5 % of the genome. Introns are about a quarter, and sequences recognisably derived from transposable elements about 45 % (International Human Genome Sequencing Consortium 2001).

### 3. What remains: the C-value enigma

Gregory (2001) argued that what remains is not one paradox but several questions:
- What kinds of non-coding DNA make up large genomes?
- By what mechanisms are they gained and lost?
- What, if any, function do they have?
- Why do some lineages have large genomes and others small ones?

### 4. Mechanisms

| Mechanism | Example |
|---|---|
| Transposable element accumulation | Maize: LTR retrotransposons make up most of the 2.2-Gb genome |
| Polyploidy | Bread wheat, 14.6 Gb, hexaploid (AABBDD) |
| Ancient whole-genome duplications | Two rounds early in vertebrate evolution; one in the yeast lineage |
| Intron expansion | Long introns in mammals (TP53 intron 1 is 10.7 kb; notebook U01_C3) |
| Deletion bias | Small genomes in birds and pufferfish tend to delete DNA faster |

### 5. Correlates of genome size

Genome size correlates positively with nucleus size, cell size and cell-cycle duration, and negatively with metabolic rate in some vertebrate groups. These "nucleotypic" effects suggest that bulk DNA can affect phenotype through cell biology even when its sequence carries no specific information.

### 6. Prokaryotes are different

Bacteria and archaea show no C-value paradox: their genomes are 85–90 % coding and gene number scales with size. Exceptions prove the rule: *Mycobacterium leprae* (3.27 Mb) carries 679 pseudogenes in our feature table and a coding fraction of only 0.53, the result of reductive evolution in an intracellular pathogen (notebook U01_P, Ex 1.3).

---

## Worked Example: Explaining an Outlier

**Data** (genome_sizes.tsv): *D. melanogaster* 143.7 Mb, 13,962 genes; *C. elegans* 100.3 Mb, 19,983 genes.

**Step 1. Gene densities.** Fly: 13,962 / 143.7 = 97 genes per Mb. Worm: 19,983 / 100.3 = 199 genes per Mb.

**Step 2. Interpret.** The worm has more genes in a smaller genome. Gene number does not predict complexity (the fly has a more complex body plan), and genome size does not predict gene number. A larger share of the fly genome is heterochromatin and transposable elements.

**Step 3. Conclude.** Neither size nor gene count measures complexity; complexity depends also on regulation, alternative splicing and protein interactions (Unit 2).

---

## Formative In-Class Checks

### Question 1
State the C-value paradox in one sentence.  
**Answer:** The DNA content of a haploid genome varies enormously between eukaryotes and does not correlate with their apparent complexity or gene number.

### Question 2
Which single class of sequence accounts for the largest share of the human genome?  
**Answer:** Transposable-element-derived sequence (about 45 %).

### Question 3
Why do bacteria show no C-value paradox?  
**Answer:** Their genomes are mostly coding, so DNA content scales with gene number.
