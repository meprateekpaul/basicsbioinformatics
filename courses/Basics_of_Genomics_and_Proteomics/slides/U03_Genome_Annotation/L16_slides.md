---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 16: Traditional Routes of Gene Identification"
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
# Lecture 16 — Traditional Routes of Gene Identification
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.


---

## Slide 1: Finding Genes Before Genomes

```text
Topic: Three kinds of evidence

  1. transcripts: cDNA and ESTs show what is expressed
  2. homology: similarity to genes already known
  3. experiment: mapping, mutants, hybridisation
```

**Speaker notes:**
* These "traditional routes" are still the evidence that modern
  annotation pipelines use to check predictions.

<!--
* These "traditional routes" are still the evidence that modern
  annotation pipelines use to check predictions.
-->


---

## Slide 2: cDNA

```text
  mRNA --reverse transcriptase--> cDNA --clone--> library --sequence-->

* Full-length cDNA gives exon boundaries when aligned to the genome.
* Only expressed genes appear, in proportion to their expression.
```

**Speaker notes:**
* A gene expressed only in one tissue or condition is missed unless that
  library was made.

<!--
* A gene expressed only in one tissue or condition is missed unless that
  library was made.
-->


---

## Slide 3: Expressed Sequence Tags (ESTs)

```text
* Single-pass reads (300-500 nt) from the ends of random cDNA clones.
* Adams et al. (1991): rapid discovery of human brain genes.
* dbEST held millions of human ESTs; clustered into UniGene.
```

**Speaker notes:**
* ESTs are cheap, partial and error-prone but mark expressed regions.
* EST counts per gene were an early measure of expression (Lecture 26).

<!--
* ESTs are cheap, partial and error-prone but mark expressed regions.
* EST counts per gene were an early measure of expression (Lecture 26).
-->


---

## Slide 4: Homology

```text
* A new sequence similar to a known gene in another species is likely a gene.
* Zoo blots: cross-species hybridisation picks out conserved (coding) DNA.
* Today: BLASTX of genomic DNA against proteins; protein-to-genome alignment.
```

**Speaker notes:**
* Coding sequence is conserved because of selection on the protein;
  most non-coding DNA diverges faster.

<!--
* Coding sequence is conserved because of selection on the protein;
  most non-coding DNA diverges faster.
-->


---

## Slide 5: Experimental Mapping

```text
* CpG islands mark the 5' ends of many vertebrate genes.
* Exon trapping: cloned genomic DNA in a splicing vector reveals exons.
* Positional cloning: map a disease locus, then find genes in the interval
  (CFTR, 1989).
```

**Speaker notes:**
* Positional cloning combined all routes: linkage, physical maps,
  zoo blots, cDNA screening, exon trapping.

<!--
* Positional cloning combined all routes: linkage, physical maps,
  zoo blots, cDNA screening, exon trapping.
-->


---

## Slide 6: Strengths and Weaknesses

```text
  route        finds                    misses
  cDNA/EST     expressed genes          silent, rare, tissue-specific genes
  homology     conserved genes          new, fast-evolving genes
  mapping      genes in a region        everything outside that region
```

**Speaker notes:**
* No single route is complete; this is why ab-initio prediction
  (Lectures 17-19) was developed.

<!--
* No single route is complete; this is why ab-initio prediction
  (Lectures 17-19) was developed.
-->


---

## Slide 7: The Modern Successor: RNA-seq

```text
* RNA-seq reads aligned to the genome show exons, splice junctions and
  transcript ends at genome scale.
* Long-read RNA (Iso-Seq, Nanopore) gives full-length isoforms.
```

**Speaker notes:**
* Current eukaryotic annotation (Ensembl, NCBI) relies primarily on
  transcript and protein evidence, with ab-initio prediction filling gaps.

<!--
* Current eukaryotic annotation (Ensembl, NCBI) relies primarily on
  transcript and protein evidence, with ab-initio prediction filling gaps.
-->


---

## Slide 8: Summary

```text
* Gene identification used transcripts, homology and experiments.
* Each route has blind spots.
* RNA-seq and long reads are today's transcript evidence.
```

**Speaker notes:**
* Next: finding open reading frames in raw sequence (Lecture 17).

<!--
* Next: finding open reading frames in raw sequence (Lecture 17).
-->
