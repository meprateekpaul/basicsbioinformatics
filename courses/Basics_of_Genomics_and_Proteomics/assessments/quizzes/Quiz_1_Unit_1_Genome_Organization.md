# Quiz 1: Unit 1 — Organization and Structure of Genomes

**Course Code:** CBBI-504 (Basics of Genomics & Proteomics)  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Covers:** Lectures L01–L07 · **Week:** 4  
**Time Allowed:** 15 minutes · **Maximum Marks:** 10 · Closed book, calculator allowed

---

## Part I: Student Test Paper

### Question 1: Multiple choice (4 marks, 1 each) [LO1]

**(a)** The C-value of an organism is  
A) the number of chromosomes B) the DNA content of a haploid genome C) the GC content D) the number of protein-coding genes

**(b)** Which statement about bacterial genomes is correct?  
A) They contain many spliceosomal introns B) About half of their DNA is transposable elements C) Most of their DNA codes for protein D) Gene number is unrelated to genome size

**(c)** Alu elements are  
A) LINEs of about 6 kb B) microsatellites C) centromeric satellites D) SINEs of about 300 bp

**(d)** The cumulative GC skew of a bacterial chromosome reaches its minimum near  
A) the terminus B) a rRNA operon C) the origin of replication D) the largest gene

### Question 2: Gene density (4 marks) [LO1]

| Organism | Genome size | Protein-coding genes |
|---|---|---|
| *M. genitalium* | 580,076 bp | 503 |
| *E. coli* K-12 | 4,641,652 bp | 4,290 |
| *S. cerevisiae* | 12,071,326 bp | 6,021 |
| *A. thaliana* | 119,146,348 bp | 27,562 |
| *H. sapiens* | 3,099,441,038 bp | 20,054 |

(a) Compute the gene density (genes per Mb) of each organism, to the nearest whole number (2.5 marks).  
(b) Which organism is the outlier, and what kinds of DNA explain it? (1.5 marks)

### Question 3: Gene structure (2 marks) [LO1]
Human *HBB* has exons of 142, 223 and 263 bp and introns of 130 and 850 bp. Its CDS is 444 bp.  
(a) What is the gene span? (b) What fraction of the span is coding (3 decimals)?

---

## Part II: Answer Key and Marking Scheme

**Q1.** (a) B (b) C (c) D (d) C.

**Q2 (a).** 867; 924; 499; 231; 6 (accept ±1). 0.5 mark each.  
**(b)** Human: about 6.5 genes per Mb, two orders of magnitude below the others. Most human DNA is non-coding: introns (~25 %), transposable-element-derived sequence (~45 %) and other intergenic DNA; protein-coding exons are ~1.5 %. (1.5 marks: outlier 0.5, two DNA classes 1.0.)

**Q3.** (a) 142 + 130 + 223 + 850 + 263 = 1,608 bp (1 mark). (b) 444/1,608 = 0.276 (1 mark).

*Data: `data/genome_stats/genome_sizes.tsv`, `data/human_genes/hbb_human_NG_059281.gb`.*
