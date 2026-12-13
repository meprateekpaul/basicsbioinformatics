---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 22: Gene Ontology and Pathways"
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
# Lecture 22 — Gene Ontology and Pathways
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.


---

## Slide 1: Why a Controlled Vocabulary

```text
* Free-text products ("heat shock protein 70", "chaperone DnaK", "Hsp70")
  cannot be counted or compared by computer.
* Gene Ontology (GO, 2000): defined terms with IDs (GO:0006457) and
  relationships.
```

**Speaker notes:**
* Founded by the fly, yeast and mouse databases; now covers all organisms.

<!--
* Founded by the fly, yeast and mouse databases; now covers all organisms.
-->


---

## Slide 2: Three Aspects

```text
  molecular function (F)   ATP hydrolysis activity, protein folding chaperone
  biological process (P)   protein folding, response to heat
  cellular component (C)   cytosol, plasma membrane
```

**Speaker notes:**
* E. coli DnaK in our table: 32 annotation rows, 24 distinct terms (10 F, 8 P, 6 C).

<!--
* E. coli DnaK in our table: 32 annotation rows, 24 distinct terms (10 F, 8 P, 6 C).
-->


---

## Slide 3: GO Is a Graph

```text
  protein folding (GO:0006457)
     is_a  protein metabolic process
  "part_of", "regulates" relations as well
```

**Speaker notes:**
* A term can have several parents (directed acyclic graph, DAG).
* Annotation to a term implies its ancestors (true path rule).

<!--
* A term can have several parents (directed acyclic graph, DAG).
* Annotation to a term implies its ancestors (true path rule).
-->


---

## Slide 4: Annotation Files (GAF)

```text
  gene, qualifier, GO ID, reference, evidence code, aspect, assigned_by, date

  b3018 plsC enables GO:0003841 IDA PMID:27711229 EcoCyc
```

**Speaker notes:**
* Course file: data/function/ecoli_k12_go_annotations.tsv, 42,822 rows
  for 3,918 genes, from the EcoCyc GAF (GO release 2026-07-26).

<!--
* Course file: data/function/ecoli_k12_go_annotations.tsv, 42,822 rows
  for 3,918 genes, from the EcoCyc GAF (GO release 2026-07-26).
-->


---

## Slide 5: Evidence Codes

```text
  experimental:  EXP IDA IPI IMP IGI IEP
  phylogenetic:  IBA ...
  computational: ISS ISO ISA ISM IGC RCA
  author/curator: TAS NAS IC ND
  electronic:    IEA (no curator review)
```

**Speaker notes:**
* K-12: IEA 33.7 % of rows, experimental 40.6 %.
* Always check the evidence before trusting a term.

<!--
* K-12: IEA 33.7 % of rows, experimental 40.6 %.
* Always check the evidence before trusting a term.
-->


---

## Slide 6: Using GO

```text
* Browse: QuickGO, AmiGO 2.
* Summarise gene sets (GO slims).
* Enrichment: are genes from an experiment over-represented in a term?
```

**Speaker notes:**
* Enrichment tests need the correct background (all genes measured).

<!--
* Enrichment tests need the correct background (all genes measured).
-->


---

## Slide 7: Pathway Databases: KEGG

```text
* KEGG PATHWAY: reference maps; organism codes eco (K-12), ecs (Sakai).
* KEGG Orthology (KO) links genes to map nodes.
* K-12 glycolysis/gluconeogenesis (eco00010): 46 genes; gapA in 7 maps.
```

**Speaker notes:**
* Also MetaCyc/EcoCyc and Reactome (human).
* Practical S08 colours maps with KEGG Mapper.

<!--
* Also MetaCyc/EcoCyc and Reactome (human).
* Practical S08 colours maps with KEGG Mapper.
-->


---

## Slide 8: Summary

```text
* GO gives computable function terms in three aspects, linked as a DAG.
* Every annotation has an evidence code; IEA is unreviewed.
* KEGG places genes in pathways.
```

**Speaker notes:**
* Notebook U03_C4 explores the K-12 annotations.

<!--
* Notebook U03_C4 explores the K-12 annotations.
-->
