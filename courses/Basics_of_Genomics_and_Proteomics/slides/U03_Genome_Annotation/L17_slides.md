---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 17: Detecting Open Reading Frames"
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
# Lecture 17 — Detecting Open Reading Frames
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.


---

## Slide 1: Six Reading Frames

```text
  5'-ATGAAACGCATTAGC...-3'   frames +1, +2, +3
  3'-TACTTTGCGTAATCG...-5'   frames -1, -2, -3 (read the reverse complement)
```

**Speaker notes:**
* Any DNA sequence can be translated in six ways; only one (or none) is
  the real coding frame at each position.

<!--
* Any DNA sequence can be translated in six ways; only one (or none) is
  the real coding frame at each position.
-->


---

## Slide 2: Definition of an ORF

```text
* Start codon (ATG; GTG and TTG in bacteria) ... in-frame stop (TAA, TAG, TGA)
* No internal stop codon
* Variants: stop-to-stop ("open frame") or start-to-stop
```

**Speaker notes:**
* EMBOSS getorf -find 1 reports start-to-stop ORFs; -find 0 stop-to-stop.
* Bacteria use translation table 11 (same codons, more start codons).

<!--
* EMBOSS getorf -find 1 reports start-to-stop ORFs; -find 0 stop-to-stop.
* Bacteria use translation table 11 (same codons, more start codons).
-->


---

## Slide 3: Why Long ORFs Are Probably Genes

```text
  P(codon is a stop) = 3/64 in random sequence
  P(no stop in n codons) = (61/64)^n
  n = 100 -> 0.0082     n = 300 -> 5.5 x 10^-7
```

**Speaker notes:**
* Long stop-free stretches are unlikely by chance; selection keeps real
  coding sequences open.
* GC-rich genomes have fewer stops (stops are AT-rich), so random ORFs are longer.

<!--
* Long stop-free stretches are unlikely by chance; selection keeps real
  coding sequences open.
* GC-rich genomes have fewer stops (stops are AT-rich), so random ORFs are longer.
-->


---

## Slide 4: Lambda in Numbers (U03_C1, getorf)

```text
  min length (nt)   ORFs   sensitivity   PPV
        90           319      0.944      0.210
       300            67      0.676      0.716
       600            30      0.366      0.867
```

**Speaker notes:**
* Lambda has 73 CDS (71 distinct stop codons).
* Short cut-off: finds almost all genes, but most ORFs are not genes.
* Long cut-off: precise, but misses short genes.

<!--
* Lambda has 73 CDS (71 distinct stop codons).
* Short cut-off: finds almost all genes, but most ORFs are not genes.
* Long cut-off: precise, but misses short genes.
-->


---

## Slide 5: Why ORF Is Not Gene

```text
* Shadow ORFs: the opposite strand of a real gene often has long ORFs
  (no stop pressure on the antisense frame... but codon structure leaves
  few stops in some frames).
* Nested starts: one stop, several possible ATGs upstream.
* Short real genes (<100 codons) look like random ORFs.
```

**Speaker notes:**
* GLIMMER's "shadow" problem: orf00006 in our K-12 test region sits on the
  strand opposite yaaX and has no BLAST hit (U03_C3).

<!--
* GLIMMER's "shadow" problem: orf00006 in our K-12 test region sits on the
  strand opposite yaaX and has no BLAST hit (U03_C3).
-->


---

## Slide 6: Tools

```text
  NCBI ORFfinder         web, graphical, six frames, choice of genetic code
  EMBOSS getorf          command line: -minsize, -find, -table
  EMBOSS sixpack         six-frame translation display
  Biopython              Seq.translate(table=11), reverse_complement()
```

**Speaker notes:**
* Practical S03 runs ORFfinder and getorf on lambda.

<!--
* Practical S03 runs ORFfinder and getorf on lambda.
-->


---

## Slide 7: Eukaryotes

```text
* Introns interrupt ORFs: the coding sequence of TP53 is split over 10 exons.
* ORF scanning of genomic DNA therefore finds exon fragments, not genes.
* ORF scanning of cDNA/mRNA works: the CDS is the longest ORF in most mRNAs.
```

**Speaker notes:**
* Eukaryotic gene finders model splice sites (Lecture 19).

<!--
* Eukaryotic gene finders model splice sites (Lecture 19).
-->


---

## Slide 8: Summary

```text
* ORF = start to in-frame stop in one of six frames.
* Length is a strong but imperfect signal; it trades sensitivity for precision.
* ORF scanning works for bacteria and mRNAs, not for intron-rich genomic DNA.
```

**Speaker notes:**
* Next: gene finders that use codon statistics (Lecture 18).

<!--
* Next: gene finders that use codon statistics (Lecture 18).
-->
