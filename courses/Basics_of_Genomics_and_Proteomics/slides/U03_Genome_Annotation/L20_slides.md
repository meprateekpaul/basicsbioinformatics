---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 20: Identifying the Function of a New Gene I: Sequence Comparison"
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
# Lecture 20 — Identifying the Function of a New Gene I: Sequence Comparison
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.


---

## Slide 1: Annotation by Similarity

```text
Topic: Homology implies shared ancestry, often shared function

  new protein --BLASTP--> curated database --best hits--> transferred name
```

**Speaker notes:**
* Most genes in a new genome are named this way.
* Similar sequence -> common ancestor (homology) -> probably similar function.

<!--
* Most genes in a new genome are named this way.
* Similar sequence -> common ancestor (homology) -> probably similar function.
-->


---

## Slide 2: Orthologs and Paralogs

```text
  orthologs: separated by speciation (E. coli DnaK and Salmonella DnaK)
  paralogs:  separated by duplication (E. coli DnaK and HscA)
```

**Speaker notes:**
* Orthologs usually keep the same function; paralogs often diverge.
* Function transfer is safest between orthologs (reciprocal best hits).

<!--
* Orthologs usually keep the same function; paralogs often diverge.
* Function transfer is safest between orthologs (reciprocal best hits).
-->


---

## Slide 3: Reading a BLAST Hit

```text
  E-value   expected number of hits this good by chance in this database
  bit score normalised score, comparable across searches
  % identity, alignment length, query coverage (qcovs)
```

**Speaker notes:**
* E depends on database size; bit score does not.
* High identity over a short stretch is not enough: check coverage.

<!--
* E depends on database size; bit score does not.
* High identity over a short stretch is not enough: check coverage.
-->


---

## Slide 4: Thresholds for Transfer

```text
  identity >= 40 % over >= 70 % of query, E <= 1e-10  -> transfer name
  25-40 %                                               -> family / domain-level only
  < 25 % ("twilight zone")                              -> homology uncertain
```

**Speaker notes:**
* Enzyme function (full EC number) is conserved reliably above ~50-60 %
  identity; below ~40 % it often changes.

<!--
* Enzyme function (full EC number) is conserved reliably above ~50-60 %
  identity; below ~40 % it often changes.
-->


---

## Slide 5: The Course Test Region (U03_C3)

```text
  12 GLIMMER proteins from K-12 bases 1-15,000 vs Swiss-Prot (Salmonella LT2 + B. subtilis)
  KHSE_SALTY 93.5 %, 99 % cov  -> homoserine kinase (thrB) 
  DNAK_SALTY 96.9 %, 100 % cov -> DnaK
  AK3_BACSU  28.0 %, 56 % cov  -> thrA is a fused protein: partial hit
  no hit: orf00006, orf00012 (satP), orf00014 (yaaW)
```

**Speaker notes:**
* 6 confident transfers, 3 weak hits, 3 without hits.

<!--
* 6 confident transfers, 3 weak hits, 3 without hits.
-->


---

## Slide 6: Pitfalls

```text
* Multidomain and fused proteins: the best hit may cover one domain only.
* Error propagation: copying "putative" annotations from earlier copies.
* Paralogs: a best hit to a paralog can transfer the wrong specificity.
* Absence of a hit does not mean the gene is not real.
```

**Speaker notes:**
* Schnoes et al. (2009) found high misannotation rates in uncurated databases.

<!--
* Schnoes et al. (2009) found high misannotation rates in uncurated databases.
-->


---

## Slide 7: "Hypothetical Protein"

```text
* No significant similarity to characterised proteins.
* ~25-35 % of genes in a newly sequenced bacterial genome.
* "Conserved hypothetical": homologs exist, but none characterised.
```

**Speaker notes:**
* Next lecture: domains and structure can still suggest a function.

<!--
* Next lecture: domains and structure can still suggest a function.
-->


---

## Slide 8: Summary

```text
* BLAST against curated proteins is the first step of functional annotation.
* Judge hits by bit score, identity and coverage together.
* Orthologs transfer function best; beware fused proteins and paralogs.
```

**Speaker notes:**
* Practical S06: makeblastdb + blastp on the course region.

<!--
* Practical S06: makeblastdb + blastp on the course region.
-->
