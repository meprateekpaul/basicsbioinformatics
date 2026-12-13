# Quiz 2: Gene Finding (Unit 3, Lectures L15–L19)

**Course Code:** CBBI-504 (Basics of Genomics & Proteomics)  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Covers:** Lectures L15–L19, Practicals S03–S05 · **Week:** 7  
**Time Allowed:** 15 minutes · **Maximum Marks:** 10 · Closed book, calculator allowed

---

## Part I: Student Test Paper

### Question 1: Multiple choice (4 marks, 1 each) [LO4]

**(a)** In random sequence with equal base frequencies, a stop codon occurs on average once every  
A) 3 codons B) 21 codons C) 64 codons D) 300 codons

**(b)** GLIMMER3 obtains its training genes from  
A) a curated database of *E. coli* genes B) RNA-seq reads C) long non-overlapping ORFs of the genome being analysed D) BLAST hits

**(c)** Which feature does Prodigal model that improves its start-codon predictions?  
A) the ribosome-binding site B) introns C) the poly(A) signal D) CpG islands

**(d)** Gene finding in human genomic DNA is harder than in *E. coli* mainly because  
A) human DNA has no stop codons B) genes are split by introns and coding density is low C) humans use a different genetic code D) human genes are all on one strand

### Question 2: Reading output (3 marks) [LO4]
A GLIMMER3 file contains:
```
orf00008      6459      5683  -1    12.41
orf00010      8280      9191  +3    13.99
```
(a) Give the strand, start codon position and length in bp of orf00008 (1.5 marks).  
(b) RefSeq *talB* is CDS 8238..9191 (+). Is orf00010 a true positive under the stop-codon rule? Is its start correct? (1.5 marks)

### Question 3: Accuracy (3 marks) [LO4]
On the *E. coli* K-12 genome Prodigal predicted 4,319 genes; 4,119 have a stop codon matching one of the 4,290 RefSeq protein-coding genes.  
Compute (a) sensitivity, (b) specificity (PPV), (c) the number of false negatives.

---

## Part II: Answer Key and Marking Scheme

**Q1.** (a) B (b) C (c) A (d) B.

**Q2.** (a) Minus strand; start codon at 6459; length 6459 − 5683 + 1 = 777 bp (0.5 each). (b) Yes, a true positive: the stop (9191, + strand) matches (0.75). The start differs: GLIMMER chose 8280, RefSeq 8238, a 42-bp disagreement (0.75).

**Q3.** (a) 4,119/4,290 = 0.960 (1). (b) 4,119/4,319 = 0.954 (1). (c) 4,290 − 4,119 = 171 (1).

*Data: `data/expected/glimmer3_ecoli_k12.predict`, `prodigal_ecoli_k12.tsv`; notebook U03_C2.*
