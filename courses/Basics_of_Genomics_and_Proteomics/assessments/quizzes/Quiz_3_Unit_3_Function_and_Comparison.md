# Quiz 3: Unit 3 — Gene Function, GO and Comparative Genomics

**Course Code:** CBBI-504 (Basics of Genomics & Proteomics)  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Covers:** Lectures L20–L24, Practicals S06–S10 · **Week:** 11  
**Time Allowed:** 15 minutes · **Maximum Marks:** 10 · Closed book

---

## Part I: Student Test Paper

### Question 1: Multiple choice (4 marks, 1 each) [LO5, LO6]

**(a)** Two genes in different species that diverged through a speciation event are  
A) paralogs B) orthologs C) xenologs D) pseudogenes

**(b)** The GO evidence code IEA means  
A) inferred from direct assay B) inferred from mutant phenotype C) assigned automatically without curator review D) traceable author statement

**(c)** "Cytosol" belongs to which GO aspect?  
A) molecular function B) biological process C) cellular component D) none; it is a KEGG term

**(d)** In a dot plot of two genomes, a segment with negative slope shows  
A) an inversion B) a deletion C) a duplication within one genome D) a sequencing error

### Question 2: BLAST interpretation (3 marks) [LO5]
Best BLASTP hits of three predicted *E. coli* proteins against Swiss-Prot:

| Query | Best hit | Identity | Query coverage | E-value |
|---|---|---|---|---|
| orf00002 | KHSE_SALTY | 93.5 % | 99 % | 0 |
| orf00001 | AK3_BACSU | 28.0 % | 56 % | 3e-39 |
| orf00014 | none | – | – | – |

For each, state the annotation you would assign and why (1 mark each).

### Question 3: Comparative counts (3 marks) [LO6]
K-12 has 4,300 proteins and O157:H7 Sakai 5,067. There are 3,675 reciprocal best hits.  
(a) How many Sakai proteins lack a K-12 ortholog? (b) What percentage of the Sakai proteome is that (1 decimal)? (c) Name two classes of genes you expect among them.

---

## Part II: Answer Key and Marking Scheme

**Q1.** (a) B (b) C (c) C (d) A.

**Q2.** orf00002: homoserine kinase (ThrB); high identity over the full length, ortholog of the *Salmonella* enzyme. orf00001: do not transfer the full name; partial similarity to aspartokinase domains only (fused protein; RefSeq *thrA* is a bifunctional aspartokinase/homoserine dehydrogenase). orf00014: "hypothetical protein" (no hit in this database; RefSeq *yaaW*); absence of a hit does not prove the gene is false.

**Q3.** (a) 5,067 − 3,675 = 1,392 (1). (b) 27.5 % (1). (c) Any two: prophage genes, Shiga toxin genes (*stx1*, *stx2*), LEE type III secretion genes and effectors (*eae*, *tir*, *esp*), transposases/IS elements (1).

*Data: `data/expected/blastp_*`; notebooks U03_C3, U03_C5.*
