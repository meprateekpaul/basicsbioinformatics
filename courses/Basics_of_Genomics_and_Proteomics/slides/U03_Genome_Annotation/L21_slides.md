---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 21: Identifying Function II: Conserved Domains and Structure"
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
# Lecture 21 — Identifying Function II: Conserved Domains and Structure
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.


---

## Slide 1: Proteins Are Built from Domains

```text
* Domain: an independently folding, evolutionarily reusable unit (~50-250 aa).
* E. coli ThrA = aspartokinase domain + ACT domains + homoserine dehydrogenase domain.
```

**Speaker notes:**
* Domains recombine; a protein's function often follows from its domains.
* This explains partial BLAST hits (Lecture 20).

<!--
* Domains recombine; a protein's function often follows from its domains.
* This explains partial BLAST hits (Lecture 20).
-->


---

## Slide 2: Profiles Detect Distant Homologs

```text
* A profile (position-specific scoring matrix) or profile HMM summarises
  a whole family alignment.
* Conserved positions weigh more than variable ones.
* Finds homologs below 25 % pairwise identity.
```

**Speaker notes:**
* PSI-BLAST builds profiles iteratively; HMMER searches profile HMMs.

<!--
* PSI-BLAST builds profiles iteratively; HMMER searches profile HMMs.
-->


---

## Slide 3: Domain Databases

```text
  Pfam         profile HMMs of families (now within InterPro)
  CDD (NCBI)   conserved domains; run automatically with BLAST
  SMART, PROSITE, PANTHER, TIGRFAMs ...
  InterPro     integrates member databases; InterProScan runs them all
```

**Speaker notes:**
* InterPro entries map to GO terms (InterPro2GO): source of many IEA terms.

<!--
* InterPro entries map to GO terms (InterPro2GO): source of many IEA terms.
-->


---

## Slide 4: Motifs and Active Sites

```text
* PROSITE patterns: e.g. P-loop (Walker A) G-x(4)-G-K-[ST] for ATP/GTP binding.
* Catalytic residues conserved in an MSA support function (Practical S09).
```

**Speaker notes:**
* A motif match alone is weak evidence (short patterns match by chance);
  combine with domain and context.

<!--
* A motif match alone is weak evidence (short patterns match by chance);
  combine with domain and context.
-->


---

## Slide 5: Structure Is More Conserved than Sequence

```text
* Proteins with < 20 % identity can share the same fold.
* Structural similarity search: DALI, Foldseek.
* Fold classification: SCOP, CATH.
```

**Speaker notes:**
* Chothia and Lesk (1986): structural deviation grows slowly as sequence
  identity falls.

<!--
* Chothia and Lesk (1986): structural deviation grows slowly as sequence
  identity falls.
-->


---

## Slide 6: Function from Predicted Structure

```text
* AlphaFold DB: predicted structures for >200 million UniProt proteins.
* Search a predicted structure against PDB/AFDB with Foldseek.
* A fold match to an enzyme family + conserved active-site geometry
  suggests function.
```

**Speaker notes:**
* Many "hypothetical proteins" now have structure-based family assignments.

<!--
* Many "hypothetical proteins" now have structure-based family assignments.
-->


---

## Slide 7: Context Methods

```text
* Gene neighbourhood: conserved operons (Lecture 23).
* Gene fusion ("Rosetta stone"): fused in one species -> interacting in another.
* Phylogenetic profiles: genes gained and lost together.
* Co-expression (Unit 4), interaction data (Lecture 9).
```

**Speaker notes:**
* STRING combines these signals.

<!--
* STRING combines these signals.
-->


---

## Slide 8: Summary

```text
* Domain databases (Pfam, CDD, InterPro) give function for partial or weak hits.
* Structure is conserved beyond detectable sequence similarity.
* Context methods add evidence without any similarity.
```

**Speaker notes:**
* Practical S07: InterProScan and QuickGO on the course genes.

<!--
* Practical S07: InterProScan and QuickGO on the course genes.
-->
