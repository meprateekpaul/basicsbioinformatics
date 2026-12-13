# Lecture 26 — From Single Genes to Global: EST Counting, SAGE and Differential Display

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 4:** Global Expression Profiling  
**Syllabus Topic:** Traditional approaches to expression profiling  
**Primary Learning Outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.  
**Teaching week:** 13 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Counting Transcripts by Sequencing
================================================================================
* Sequence random cDNAs; count how often each gene appears.
* Count is proportional to transcript abundance (digital expression).

Speaker Bullets:
* This idea, sequencing-based counting, returns in RNA-seq (Lecture 29).
```

```
================================================================================
SLIDE 2: EST Counting
================================================================================
* ESTs from a non-normalised library: tag frequency ~ abundance.
* "Digital Northern": compare EST counts for a gene between libraries.

Speaker Bullets:
* Expensive per transcript counted (one read = one transcript).
```

```
================================================================================
SLIDE 3: SAGE (Velculescu et al., 1995)
================================================================================
  mRNA -> cDNA -> cut with anchoring enzyme (NlaIII, CATG)
  -> tagging enzyme (BsmFI) releases a 10-14 bp tag near the 3' end
  -> ditags -> concatemers -> Sanger sequencing (20-50 tags per read)

Speaker Bullets:
* Each tag identifies a transcript; counting tags measures abundance.
* Concatenation made sequencing ~30x more efficient than ESTs.
```

```
================================================================================
SLIDE 4: Reading SAGE Data
================================================================================
  tag              library A   library B
  CATGGCCTTCCTGA      120          8
  CATGTTTGATCCTG       45         47

Speaker Bullets:
* Tags are mapped to genes through databases (SAGEmap).
* Normalise to tags per million before comparing libraries.
```

```
================================================================================
SLIDE 5: Variants of SAGE
================================================================================
* LongSAGE (21 bp tags): better mapping to genomes.
* SuperSAGE (26 bp), CAGE (5' ends, transcription start sites).

Speaker Bullets:
* CAGE survives today in FANTOM projects for promoter mapping.
```

```
================================================================================
SLIDE 6: Differential Display
================================================================================
* Liang and Pardee (1992): RT-PCR with anchored oligo-dT and arbitrary
  primers; compare band patterns of two samples on a gel.
* Bands present in one sample only are cut out and sequenced.

Speaker Bullets:
* Open (no prior knowledge needed) but many false positives.
```

```
================================================================================
SLIDE 7: Strengths and Weaknesses
================================================================================
  method              needs genome?  quantitative  throughput
  EST counting        no             roughly       low
  SAGE                no             yes (counts)  medium
  differential disp.  no             no            low
  microarray          yes (probes)   yes (relative) high

Speaker Bullets:
* SAGE could discover unknown transcripts; arrays could not.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* EST counts and SAGE tags measure expression digitally.
* SAGE: short tags, concatenated, counted.
* Differential display finds differences without probes.

Speaker Bullets:
* Next: DNA microarrays.
```

---

## Detailed Comprehensive Technical Notes

### 1. Digital expression

If cDNA clones are picked at random from a library that has not been normalised, the number of clones from each gene is proportional to its mRNA abundance. Sequencing thousands of clones and counting gives a digital measure. With ESTs, one sequencing read counts one transcript, so measuring rare transcripts needs very many reads.

### 2. SAGE

Serial Analysis of Gene Expression (Velculescu, Zhang, Vogelstein and Kinzler 1995, *Science* 270:484) made counting efficient:
1. Double-stranded cDNA is made with biotinylated oligo-dT and cut with an anchoring enzyme (NlaIII, site CATG); the 3′-most fragment is captured on streptavidin beads.
2. Linkers containing a site for a type IIS tagging enzyme (BsmFI) are ligated; this enzyme cuts a fixed distance away, releasing a short tag (10 bp plus the CATG).
3. Tags are ligated into ditags, amplified, concatenated and cloned; each Sanger read contains dozens of tags.
4. Tags are counted and matched to genes.

A 10-bp tag can in principle distinguish 4¹⁰ ≈ 1 million sequences, enough for most transcripts, though some tags match several genes; LongSAGE (21 bp) improved mapping.

### 3. Comparing libraries

Counts are scaled to tags per million (TPM-like). Differences are tested with statistics for count data (for example a binomial or Fisher test). The same logic underlies RNA-seq count analysis.

### 4. Differential display

RNA from two samples is reverse-transcribed with an anchored oligo-dT primer and amplified with arbitrary short primers. Products are separated side by side on a sequencing gel; bands that differ are excised and sequenced. The method needs no sequence knowledge but suffers from false positives and poor quantification.

### 5. Legacy

SAGE introduced tag counting, the core idea of RNA-seq. CAGE (cap analysis of gene expression) adapted the approach to 5′ ends to map transcription start sites.

---

## Worked Example: Normalising SAGE Counts

Library A has 50,000 tags, library B 80,000. A tag is seen 120 times in A and 8 times in B.

**Step 1.** Tags per million: A = 120/50,000 × 10⁶ = 2,400; B = 8/80,000 × 10⁶ = 100.  
**Step 2.** Ratio A/B = 24; log2 = 4.6.  
**Step 3.** A raw-count ratio (120/8 = 15) would have underestimated the difference because library B was larger.

---

## Formative In-Class Checks

### Question 1
What does the anchoring enzyme do in SAGE?  
**Answer:** It cuts the cDNA at a frequent site (CATG for NlaIII), defining the position from which the tag is taken near the 3′ end.

### Question 2
Why was SAGE more efficient than EST sequencing for counting?  
**Answer:** Tags are short and concatenated, so one sequencing read counts dozens of transcripts instead of one.

### Question 3
Name one advantage SAGE has over microarrays.  
**Answer:** It needs no prior knowledge of the genes and can detect unknown transcripts; counts are absolute rather than relative intensities.
