# Lecture 17 — Detecting Open Reading Frames

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Detecting open-reading frames  
**Primary Learning Outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.  
**Teaching week:** 5 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Six Reading Frames
================================================================================
  5'-ATGAAACGCATTAGC...-3'   frames +1, +2, +3
  3'-TACTTTGCGTAATCG...-5'   frames -1, -2, -3 (read the reverse complement)

Speaker Bullets:
* Any DNA sequence can be translated in six ways; only one (or none) is
  the real coding frame at each position.
```

```
================================================================================
SLIDE 2: Definition of an ORF
================================================================================
* Start codon (ATG; GTG and TTG in bacteria) ... in-frame stop (TAA, TAG, TGA)
* No internal stop codon
* Variants: stop-to-stop ("open frame") or start-to-stop

Speaker Bullets:
* EMBOSS getorf -find 1 reports start-to-stop ORFs; -find 0 stop-to-stop.
* Bacteria use translation table 11 (same codons, more start codons).
```

```
================================================================================
SLIDE 3: Why Long ORFs Are Probably Genes
================================================================================
  P(codon is a stop) = 3/64 in random sequence
  P(no stop in n codons) = (61/64)^n
  n = 100 -> 0.0082     n = 300 -> 5.5 x 10^-7

Speaker Bullets:
* Long stop-free stretches are unlikely by chance; selection keeps real
  coding sequences open.
* GC-rich genomes have fewer stops (stops are AT-rich), so random ORFs are longer.
```

```
================================================================================
SLIDE 4: Lambda in Numbers (U03_C1, getorf)
================================================================================
  min length (nt)   ORFs   sensitivity   PPV
        90           319      0.944      0.210
       300            67      0.676      0.716
       600            30      0.366      0.867

Speaker Bullets:
* Lambda has 73 CDS (71 distinct stop codons).
* Short cut-off: finds almost all genes, but most ORFs are not genes.
* Long cut-off: precise, but misses short genes.
```

```
================================================================================
SLIDE 5: Why ORF Is Not Gene
================================================================================
* Shadow ORFs: the opposite strand of a real gene often has long ORFs
  (no stop pressure on the antisense frame... but codon structure leaves
  few stops in some frames).
* Nested starts: one stop, several possible ATGs upstream.
* Short real genes (<100 codons) look like random ORFs.

Speaker Bullets:
* GLIMMER's "shadow" problem: orf00006 in our K-12 test region sits on the
  strand opposite yaaX and has no BLAST hit (U03_C3).
```

```
================================================================================
SLIDE 6: Tools
================================================================================
  NCBI ORFfinder         web, graphical, six frames, choice of genetic code
  EMBOSS getorf          command line: -minsize, -find, -table
  EMBOSS sixpack         six-frame translation display
  Biopython              Seq.translate(table=11), reverse_complement()

Speaker Bullets:
* Practical S03 runs ORFfinder and getorf on lambda.
```

```
================================================================================
SLIDE 7: Eukaryotes
================================================================================
* Introns interrupt ORFs: the coding sequence of TP53 is split over 10 exons.
* ORF scanning of genomic DNA therefore finds exon fragments, not genes.
* ORF scanning of cDNA/mRNA works: the CDS is the longest ORF in most mRNAs.

Speaker Bullets:
* Eukaryotic gene finders model splice sites (Lecture 19).
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* ORF = start to in-frame stop in one of six frames.
* Length is a strong but imperfect signal; it trades sensitivity for precision.
* ORF scanning works for bacteria and mRNAs, not for intron-rich genomic DNA.

Speaker Bullets:
* Next: gene finders that use codon statistics (Lecture 18).
```

---

## Detailed Comprehensive Technical Notes

### 1. Reading frames

A double-stranded DNA sequence has three reading frames on each strand. Frame +1 starts at the first base, +2 at the second, +3 at the third; frames −1 to −3 are read on the reverse complement. A protein-coding gene occupies one frame over its length.

### 2. Defining an ORF

The strict definition is an ATG start codon followed by codons up to the first in-frame stop codon. In bacteria about 80 % of genes start with ATG, about 12–14 % with GTG and about 8 % with TTG (*E. coli* figures). Translation table 11 lists these alternative starts. EMBOSS `getorf -find 1` reports ATG-to-stop regions and measures length without the stop codon; `-find 0` reports regions between stops.

### 3. The probability argument

If the four bases are equally frequent, the probability that a random codon is a stop is 3/64 ≈ 0.047, so a stop appears on average every 21 codons. The probability of 100 consecutive non-stop codons is (61/64)¹⁰⁰ ≈ 0.008. In a genome of a few Mb there are millions of codon positions in six frames, so short ORFs arise by chance constantly; long ones rarely. Base composition changes this: in a GC-rich genome stop codons (TAA, TAG, TGA, all AT-rich) are rarer and random ORFs longer, which makes ORF-based prediction harder in GC-rich genomes.

### 4. Results on lambda

Notebook U03_C1 implements the same rule as getorf and reproduces its counts exactly (319, 67 and 30 ORFs at 90, 300 and 600 nt). Comparing ORFs with the 71 distinct annotated stop codons:

| Cut-off (nt) | ORFs | True genes found | Sensitivity | PPV |
|---|---|---|---|---|
| 90 | 319 | 67 | 0.944 | 0.210 |
| 150 | 186 | 67 | 0.944 | 0.360 |
| 300 | 67 | 48 | 0.676 | 0.716 |
| 600 | 30 | 26 | 0.366 | 0.867 |

### 5. Sources of error

- **Overlapping and shadow ORFs**: real genes constrain the base composition of the opposite strand and other frames, so long ORFs appear there too.
- **Start ambiguity**: an ORF has one stop but may contain several ATG/GTG/TTG codons; the true start is often not the most upstream one.
- **Short genes**: genes under about 100 codons (many ribosomal proteins, leader peptides such as *thrL*, 21 codons) are hard to separate from chance ORFs.
- **Frameshifts and selenocysteine**: programmed frameshifts and UGA read as selenocysteine break the simple ORF model.

---

## Worked Example: Expected Random ORFs

**Question:** in a 48.5-kb sequence with equal base frequencies, how many ATG-initiated ORFs of at least 300 nt (100 codons) would you expect by chance?

**Step 1.** Codon positions in six frames ≈ 2 × 48,502 = 97,004 (each position starts one codon on each strand).  
**Step 2.** P(position is ATG) = 1/64. P(next 100 codons have no stop) = (61/64)¹⁰⁰ ≈ 0.0082.  
**Step 3.** Expected ≈ 97,004 × (1/64) × 0.0082 ≈ 12 ORFs (an overestimate, since nested ATGs in the same ORF are counted once by getorf).  
**Interpretation.** Lambda has 67 such ORFs, far more than 12; most long ORFs in lambda are genes (PPV 0.72 at this cut-off).

---

## Formative In-Class Checks

### Question 1
How many reading frames must be examined to find all ORFs in a double-stranded sequence?  
**Answer:** Six (three per strand).

### Question 2
Why do ORF finders give more false positives in GC-rich genomes?  
**Answer:** Stop codons are AT-rich, so they are rarer in GC-rich DNA and long ORFs arise by chance more often.

### Question 3
Why is ORF scanning of human genomic DNA a poor gene finder?  
**Answer:** Introns interrupt the coding sequence and often contain stops in frame, so a gene appears as several short exon pieces rather than one ORF.
