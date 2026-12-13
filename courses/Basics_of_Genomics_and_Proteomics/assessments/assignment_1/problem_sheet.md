# Assignment 1 — Annotate a Contig

**Course:** CBBI-504 Basics of Genomics & Proteomics · **Weight:** 5 % · **Issued:** week 9 · **Due:** week 12  
**Learning outcomes:** LO4 (gene finding and evaluation), LO5 (function and GO)

## Your data
Each student receives one file `contigs/contig_NN.fasta` (NN = your number on the class list). It is a 20,000-bp region
of a complete bacterial chromosome from NCBI RefSeq. The organism is not named. No two students have the same organism,
and none of the contigs comes from *E. coli* (the practice contig in U03_P1 does).

## Tasks

1. **Describe the contig (10 %).** Length, GC %, and your guess about whether it comes from a low-, medium- or high-GC
   bacterium.
2. **Find ORFs (15 %).** Run EMBOSS `getorf -find 1 -table 11 -minsize 300` (or NCBI ORFfinder with code 11) and report the
   number of ORFs on each strand.
3. **Predict genes (25 %).** Run Prodigal in metagenomic mode (`prodigal -i contig_NN.fasta -p meta -f gff -o contig_NN.gff`).
   GLIMMER3 may be run as well, but note that a 20-kb sequence is too short to train it well. Give a table: gene number,
   start, end, strand, length (codons).
4. **Assign functions (30 %).** For every predicted gene, run BLASTP (NCBI web, database Swiss-Prot) and record best hit,
   identity, query coverage and E-value. Name the gene only if identity ≥ 40 % over ≥ 70 % of its length; otherwise write a
   domain-level description from InterPro or "hypothetical protein". Give at least one GO term with its evidence code for
   five genes (QuickGO / UniProt).
5. **Identify the organism (10 %).** From your BLAST hits, propose the genus (and species if you can). Explain your reasoning.
6. **Reflect (10 %).** Name two places where you are least confident of your annotation and say what extra evidence would help.

## Deliverables
A PDF or notebook of at most 6 pages with the tables above and the exact commands used (copy from your terminal).

## Rules
Work alone. You may use any public web tool. Do not search NCBI for the contig sequence with BLASTN against complete
genomes to find its source; the point is to infer it from the proteins (task 5 is marked on reasoning).
