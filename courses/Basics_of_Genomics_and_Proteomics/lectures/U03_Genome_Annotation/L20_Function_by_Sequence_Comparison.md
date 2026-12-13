# Lecture 20 — Identifying the Function of a New Gene I: Sequence Comparison

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Identifying the function of a new gene; determining gene function by sequence comparison  
**Primary Learning Outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.  
**Teaching week:** 7 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Annotation by Similarity
================================================================================
Topic: Homology implies shared ancestry, often shared function

  new protein --BLASTP--> curated database --best hits--> transferred name

Speaker Bullets:
* Most genes in a new genome are named this way.
* Similar sequence -> common ancestor (homology) -> probably similar function.
```

```
================================================================================
SLIDE 2: Orthologs and Paralogs
================================================================================
  orthologs: separated by speciation (E. coli DnaK and Salmonella DnaK)
  paralogs:  separated by duplication (E. coli DnaK and HscA)

Speaker Bullets:
* Orthologs usually keep the same function; paralogs often diverge.
* Function transfer is safest between orthologs (reciprocal best hits).
```

```
================================================================================
SLIDE 3: Reading a BLAST Hit
================================================================================
  E-value   expected number of hits this good by chance in this database
  bit score normalised score, comparable across searches
  % identity, alignment length, query coverage (qcovs)

Speaker Bullets:
* E depends on database size; bit score does not.
* High identity over a short stretch is not enough: check coverage.
```

```
================================================================================
SLIDE 4: Thresholds for Transfer
================================================================================
  identity >= 40 % over >= 70 % of query, E <= 1e-10  -> transfer name
  25-40 %                                               -> family / domain-level only
  < 25 % ("twilight zone")                              -> homology uncertain

Speaker Bullets:
* Enzyme function (full EC number) is conserved reliably above ~50-60 %
  identity; below ~40 % it often changes.
```

```
================================================================================
SLIDE 5: The Course Test Region (U03_C3)
================================================================================
  12 GLIMMER proteins from K-12 bases 1-15,000 vs Swiss-Prot (Salmonella LT2 + B. subtilis)
  KHSE_SALTY 93.5 %, 99 % cov  -> homoserine kinase (thrB) 
  DNAK_SALTY 96.9 %, 100 % cov -> DnaK
  AK3_BACSU  28.0 %, 56 % cov  -> thrA is a fused protein: partial hit
  no hit: orf00006, orf00012 (satP), orf00014 (yaaW)

Speaker Bullets:
* 6 confident transfers, 3 weak hits, 3 without hits.
```

```
================================================================================
SLIDE 6: Pitfalls
================================================================================
* Multidomain and fused proteins: the best hit may cover one domain only.
* Error propagation: copying "putative" annotations from earlier copies.
* Paralogs: a best hit to a paralog can transfer the wrong specificity.
* Absence of a hit does not mean the gene is not real.

Speaker Bullets:
* Schnoes et al. (2009) found high misannotation rates in uncurated databases.
```

```
================================================================================
SLIDE 7: "Hypothetical Protein"
================================================================================
* No significant similarity to characterised proteins.
* ~25-35 % of genes in a newly sequenced bacterial genome.
* "Conserved hypothetical": homologs exist, but none characterised.

Speaker Bullets:
* Next lecture: domains and structure can still suggest a function.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* BLAST against curated proteins is the first step of functional annotation.
* Judge hits by bit score, identity and coverage together.
* Orthologs transfer function best; beware fused proteins and paralogs.

Speaker Bullets:
* Practical S06: makeblastdb + blastp on the course region.
```

---

## Detailed Comprehensive Technical Notes

### 1. Homology and function

Two sequences are homologous if they share a common ancestor; similarity is the observable evidence. **Orthologs** diverged by speciation and usually keep the ancestral function; **paralogs** diverged by gene duplication and often acquire new functions (sub- or neo-functionalisation). *E. coli* DnaK and *Salmonella* DnaK are orthologs (96.9 % identical in our BLAST table); DnaK and HscA are paralogous Hsp70 chaperones with different partners.

### 2. BLAST statistics

For a local alignment score S, the E-value E = K m n e^(−λS) is the expected number of alignments with score ≥ S in a search of a database of size n with a query of length m. The bit score S′ = (λS − ln K)/ln 2 removes the scoring-system constants, so E = m n 2^(−S′). Because E grows with database size, the same alignment has a larger E in a bigger database; bit scores are comparable across searches. Use E ≤ 1e-5 to 1e-10 to collect homologs, then check identity and coverage.

### 3. Rules of thumb

Above about 40 % identity over most of the length, proteins nearly always share fold and general function. Specific enzymatic function (all four EC digits) is reliably conserved only above about 50–60 % (Tian and Skolnick 2003). Between 20 and 30 % identity ("twilight zone") similarity may be chance; profile methods (PSI-BLAST, HMMs) are needed.

### 4. The course example

Notebook U03_C3 and Practical S06 search 12 GLIMMER-predicted proteins from the first 15 kb of K-12 against a 6,024-sequence Swiss-Prot subset (reviewed *Salmonella* Typhimurium LT2 and *B. subtilis* 168 entries) with BLASTP 2.17.0. Six predictions meet the transfer rule. *thrA* encodes a fused aspartokinase–homoserine dehydrogenase whose best hits (*B. subtilis* aspartokinases) cover only 56 % of it. *satP* and *yaaW* have no hit in these two species; orf00006 is a GLIMMER prediction opposite *yaaX* and is probably false.

### 5. Annotation errors

Automated pipelines transfer names from the best hit. If that hit was itself annotated by transfer, errors accumulate. Good practice: search curated databases (Swiss-Prot), require coverage, prefer experimentally characterised proteins, and record the evidence with the annotation.

---

## Worked Example: Deciding on a Name

| Query | Best hit | Identity | Coverage | E-value | Decision |
|---|---|---|---|---|---|
| orf00010 | TALB_SALTY | 94.4 % | 100 % | 0 | transaldolase B; transfer |
| orf00011 | MOAB_BACSU | 32.7 % | 49 % | 4e-9 | family only: "MoaB/MogA domain protein" |
| orf00012 | none | – | – | – | "hypothetical protein" (RefSeq: *satP*, acetate/succinate symporter) |

The third row shows a real, experimentally characterised gene that has no detectable homolog in the database used: the conclusion depends on the database.

---

## Formative In-Class Checks

### Question 1
Define ortholog and paralog.  
**Answer:** Orthologs are homologs separated by a speciation event; paralogs are homologs separated by a gene duplication.

### Question 2
Why is the bit score preferred to the E-value for comparing searches of different databases?  
**Answer:** The E-value depends on database size; the bit score depends only on the alignment and scoring system.

### Question 3
A query has 85 % identity to an enzyme over 30 % of its length. What do you conclude?  
**Answer:** One domain is shared; the rest of the protein may have another function. Annotate the domain, not the whole protein.
