# Lecture 16 — Traditional Routes of Gene Identification

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Traditional routes of gene identification  
**Primary Learning Outcome:** LO4 — Find genes in a raw prokaryotic sequence using ORF detection and a gene-finding program, and evaluate the predictions against a reference annotation.  
**Teaching week:** 5 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Finding Genes Before Genomes
================================================================================
Topic: Three kinds of evidence

  1. transcripts: cDNA and ESTs show what is expressed
  2. homology: similarity to genes already known
  3. experiment: mapping, mutants, hybridisation

Speaker Bullets:
* These "traditional routes" are still the evidence that modern
  annotation pipelines use to check predictions.
```

```
================================================================================
SLIDE 2: cDNA
================================================================================
  mRNA --reverse transcriptase--> cDNA --clone--> library --sequence-->

* Full-length cDNA gives exon boundaries when aligned to the genome.
* Only expressed genes appear, in proportion to their expression.

Speaker Bullets:
* A gene expressed only in one tissue or condition is missed unless that
  library was made.
```

```
================================================================================
SLIDE 3: Expressed Sequence Tags (ESTs)
================================================================================
* Single-pass reads (300-500 nt) from the ends of random cDNA clones.
* Adams et al. (1991): rapid discovery of human brain genes.
* dbEST held millions of human ESTs; clustered into UniGene.

Speaker Bullets:
* ESTs are cheap, partial and error-prone but mark expressed regions.
* EST counts per gene were an early measure of expression (Lecture 26).
```

```
================================================================================
SLIDE 4: Homology
================================================================================
* A new sequence similar to a known gene in another species is likely a gene.
* Zoo blots: cross-species hybridisation picks out conserved (coding) DNA.
* Today: BLASTX of genomic DNA against proteins; protein-to-genome alignment.

Speaker Bullets:
* Coding sequence is conserved because of selection on the protein;
  most non-coding DNA diverges faster.
```

```
================================================================================
SLIDE 5: Experimental Mapping
================================================================================
* CpG islands mark the 5' ends of many vertebrate genes.
* Exon trapping: cloned genomic DNA in a splicing vector reveals exons.
* Positional cloning: map a disease locus, then find genes in the interval
  (CFTR, 1989).

Speaker Bullets:
* Positional cloning combined all routes: linkage, physical maps,
  zoo blots, cDNA screening, exon trapping.
```

```
================================================================================
SLIDE 6: Strengths and Weaknesses
================================================================================
  route        finds                    misses
  cDNA/EST     expressed genes          silent, rare, tissue-specific genes
  homology     conserved genes          new, fast-evolving genes
  mapping      genes in a region        everything outside that region

Speaker Bullets:
* No single route is complete; this is why ab-initio prediction
  (Lectures 17-19) was developed.
```

```
================================================================================
SLIDE 7: The Modern Successor: RNA-seq
================================================================================
* RNA-seq reads aligned to the genome show exons, splice junctions and
  transcript ends at genome scale.
* Long-read RNA (Iso-Seq, Nanopore) gives full-length isoforms.

Speaker Bullets:
* Current eukaryotic annotation (Ensembl, NCBI) relies primarily on
  transcript and protein evidence, with ab-initio prediction filling gaps.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Gene identification used transcripts, homology and experiments.
* Each route has blind spots.
* RNA-seq and long reads are today's transcript evidence.

Speaker Bullets:
* Next: finding open reading frames in raw sequence (Lecture 17).
```

---

## Detailed Comprehensive Technical Notes

### 1. Transcript evidence

Reverse transcription of mRNA produces complementary DNA (cDNA). A cDNA library contains clones representing the mRNAs of a tissue in proportion to their abundance. Sequencing a full-length cDNA and aligning it to genomic DNA reveals the exon–intron structure, the start and stop codons and the UTRs.

**ESTs** (Adams et al. 1991, *Science* 252:1651) are single sequencing reads from the 5′ or 3′ end of random cDNA clones. They are short and contain errors, but millions of them were generated cheaply. Clustering overlapping ESTs (UniGene) gave a catalogue of expressed genes before the human genome was finished.

### 2. Homology evidence

Coding regions are under purifying selection on the protein and therefore change slowly. A segment of human DNA that hybridises to DNA from mouse, cow and chicken on a **zoo blot** is likely coding. In silico, BLASTX translates a DNA query in six frames and searches protein databases; a significant hit suggests a gene and its reading frame.

### 3. Experimental routes

- **CpG islands**: CG-rich regions, unmethylated, at the promoters of about 60 % of human genes; restriction enzymes that cut at unmethylated CG sites revealed them.
- **Exon trapping (exon amplification)**: genomic fragments are cloned into an intron of a reporter gene in a splicing vector; if a fragment contains an exon with splice sites, it is spliced into the mRNA and can be recovered by RT-PCR.
- **Positional cloning**: genetic linkage localises a disease gene to an interval; genes in the interval are found by the routes above and screened for mutations. The cystic fibrosis gene *CFTR* (1989) was found this way.

### 4. In bacteria

In prokaryotes, transposon mutagenesis and complementation identified genes by phenotype; operon fusions (*lacZ* reporters) showed expression. Because bacterial genes lack introns, ORF scanning (Lecture 17) works well, and the traditional routes are mainly used to confirm predictions and start sites (for example N-terminal protein sequencing).

### 5. From traditional evidence to RNA-seq

RNA-seq (Lecture 29) replaced ESTs as transcript evidence. Reads aligned across splice junctions define introns precisely; assembled transcripts give full gene models. Long-read sequencing of full-length cDNAs (PacBio Iso-Seq) resolves isoforms directly.

---

## Worked Example: Interpreting EST Evidence

A 20-kb human region contains a predicted gene with four exons. ESTs from liver align to exons 1, 2 and 4, and span from exon 2 directly into exon 4.

**Step 1.** Exons 1, 2 and 4 are expressed in liver.  
**Step 2.** The EST joining exon 2 to exon 4 shows that exon 3 is skipped in at least some liver transcripts (alternative splicing).  
**Step 3.** Exon 3 might be used in another tissue or might be a false prediction; ESTs from other tissues or RNA-seq would decide.

---

## Formative In-Class Checks

### Question 1
Why will a cDNA library from liver miss some genes?  
**Answer:** Only genes expressed in liver at the time of sampling are represented, and rare transcripts may not be cloned.

### Question 2
Why does cross-species hybridisation (zoo blot) tend to detect coding DNA?  
**Answer:** Coding sequences are conserved by selection on protein function, while most non-coding DNA diverges too fast to hybridise across species.

### Question 3
What does an EST tell you that a genomic sequence alone does not?  
**Answer:** That the region is transcribed, and (when aligned) where exons and splice junctions are.
