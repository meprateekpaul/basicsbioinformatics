---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 26: From Single Genes to Global: EST Counting, SAGE and Differential Display"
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
# Lecture 26 — From Single Genes to Global: EST Counting, SAGE and Differential Display
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 4:** Global Expression Profiling
**Learning outcome:** LO7 — Describe traditional and global methods of expression profiling and carry out a basic differential-expression query on a public dataset.


---

## Slide 1: Counting Transcripts by Sequencing

```text
* Sequence random cDNAs; count how often each gene appears.
* Count is proportional to transcript abundance (digital expression).
```

**Speaker notes:**
* This idea, sequencing-based counting, returns in RNA-seq (Lecture 29).

<!--
* This idea, sequencing-based counting, returns in RNA-seq (Lecture 29).
-->


---

## Slide 2: EST Counting

```text
* ESTs from a non-normalised library: tag frequency ~ abundance.
* "Digital Northern": compare EST counts for a gene between libraries.
```

**Speaker notes:**
* Expensive per transcript counted (one read = one transcript).

<!--
* Expensive per transcript counted (one read = one transcript).
-->


---

## Slide 3: SAGE (Velculescu et al., 1995)

```text
  mRNA -> cDNA -> cut with anchoring enzyme (NlaIII, CATG)
  -> tagging enzyme (BsmFI) releases a 10-14 bp tag near the 3' end
  -> ditags -> concatemers -> Sanger sequencing (20-50 tags per read)
```

**Speaker notes:**
* Each tag identifies a transcript; counting tags measures abundance.
* Concatenation made sequencing ~30x more efficient than ESTs.

<!--
* Each tag identifies a transcript; counting tags measures abundance.
* Concatenation made sequencing ~30x more efficient than ESTs.
-->


---

## Slide 4: Reading SAGE Data

```text
  tag              library A   library B
  CATGGCCTTCCTGA      120          8
  CATGTTTGATCCTG       45         47
```

**Speaker notes:**
* Tags are mapped to genes through databases (SAGEmap).
* Normalise to tags per million before comparing libraries.

<!--
* Tags are mapped to genes through databases (SAGEmap).
* Normalise to tags per million before comparing libraries.
-->


---

## Slide 5: Variants of SAGE

```text
* LongSAGE (21 bp tags): better mapping to genomes.
* SuperSAGE (26 bp), CAGE (5' ends, transcription start sites).
```

**Speaker notes:**
* CAGE survives today in FANTOM projects for promoter mapping.

<!--
* CAGE survives today in FANTOM projects for promoter mapping.
-->


---

## Slide 6: Differential Display

```text
* Liang and Pardee (1992): RT-PCR with anchored oligo-dT and arbitrary
  primers; compare band patterns of two samples on a gel.
* Bands present in one sample only are cut out and sequenced.
```

**Speaker notes:**
* Open (no prior knowledge needed) but many false positives.

<!--
* Open (no prior knowledge needed) but many false positives.
-->


---

## Slide 7: Strengths and Weaknesses

```text
  method              needs genome?  quantitative  throughput
  EST counting        no             roughly       low
  SAGE                no             yes (counts)  medium
  differential disp.  no             no            low
  microarray          yes (probes)   yes (relative) high
```

**Speaker notes:**
* SAGE could discover unknown transcripts; arrays could not.

<!--
* SAGE could discover unknown transcripts; arrays could not.
-->


---

## Slide 8: Summary

```text
* EST counts and SAGE tags measure expression digitally.
* SAGE: short tags, concatenated, counted.
* Differential display finds differences without probes.
```

**Speaker notes:**
* Next: DNA microarrays.

<!--
* Next: DNA microarrays.
-->
