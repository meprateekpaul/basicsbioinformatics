# Lecture 22 — Gene Ontology and Pathways

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Gene ontology  
**Primary Learning Outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.  
**Teaching week:** 8 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Why a Controlled Vocabulary
================================================================================
* Free-text products ("heat shock protein 70", "chaperone DnaK", "Hsp70")
  cannot be counted or compared by computer.
* Gene Ontology (GO, 2000): defined terms with IDs (GO:0006457) and
  relationships.

Speaker Bullets:
* Founded by the fly, yeast and mouse databases; now covers all organisms.
```

```
================================================================================
SLIDE 2: Three Aspects
================================================================================
  molecular function (F)   ATP hydrolysis activity, protein folding chaperone
  biological process (P)   protein folding, response to heat
  cellular component (C)   cytosol, plasma membrane

Speaker Bullets:
* E. coli DnaK in our table: 32 annotation rows, 24 distinct terms (10 F, 8 P, 6 C).
```

```
================================================================================
SLIDE 3: GO Is a Graph
================================================================================
  protein folding (GO:0006457)
     is_a  protein metabolic process
  "part_of", "regulates" relations as well

Speaker Bullets:
* A term can have several parents (directed acyclic graph, DAG).
* Annotation to a term implies its ancestors (true path rule).
```

```
================================================================================
SLIDE 4: Annotation Files (GAF)
================================================================================
  gene, qualifier, GO ID, reference, evidence code, aspect, assigned_by, date

  b3018 plsC enables GO:0003841 IDA PMID:27711229 EcoCyc

Speaker Bullets:
* Course file: data/function/ecoli_k12_go_annotations.tsv, 42,822 rows
  for 3,918 genes, from the EcoCyc GAF (GO release 2026-07-26).
```

```
================================================================================
SLIDE 5: Evidence Codes
================================================================================
  experimental:  EXP IDA IPI IMP IGI IEP
  phylogenetic:  IBA ...
  computational: ISS ISO ISA ISM IGC RCA
  author/curator: TAS NAS IC ND
  electronic:    IEA (no curator review)

Speaker Bullets:
* K-12: IEA 33.7 % of rows, experimental 40.6 %.
* Always check the evidence before trusting a term.
```

```
================================================================================
SLIDE 6: Using GO
================================================================================
* Browse: QuickGO, AmiGO 2.
* Summarise gene sets (GO slims).
* Enrichment: are genes from an experiment over-represented in a term?

Speaker Bullets:
* Enrichment tests need the correct background (all genes measured).
```

```
================================================================================
SLIDE 7: Pathway Databases: KEGG
================================================================================
* KEGG PATHWAY: reference maps; organism codes eco (K-12), ecs (Sakai).
* KEGG Orthology (KO) links genes to map nodes.
* K-12 glycolysis/gluconeogenesis (eco00010): 46 genes; gapA in 7 maps.

Speaker Bullets:
* Also MetaCyc/EcoCyc and Reactome (human).
* Practical S08 colours maps with KEGG Mapper.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* GO gives computable function terms in three aspects, linked as a DAG.
* Every annotation has an evidence code; IEA is unreviewed.
* KEGG places genes in pathways.

Speaker Bullets:
* Notebook U03_C4 explores the K-12 annotations.
```

---

## Detailed Comprehensive Technical Notes

### 1. The ontology

The Gene Ontology (Ashburner et al. 2000) defines terms describing gene products in three independent aspects: **molecular function** (an activity at the molecular level), **biological process** (a larger programme accomplished by several activities) and **cellular component** (a location or complex). Terms are nodes of a directed acyclic graph connected by `is_a`, `part_of`, `regulates` and other relations. The file `go-basic.obo` lists all terms; our `go_term_names.tsv` extracts their names and namespaces.

### 2. Annotations

An annotation links a gene product to a term, with a **qualifier** (enables, involved_in, located_in, acts_upstream_of_or_within, NOT), a reference, an **evidence code** and the group that made it. The course table was derived from the EcoCyc GAF file (generated 2026-05-21) and mapped to b-numbers; 41,122 of 42,822 rows had a b-number mapping.

### 3. Evidence codes

| Group | Codes | Meaning |
|---|---|---|
| Experimental | EXP, IDA, IPI, IMP, IGI, IEP | from a published experiment (direct assay, physical interaction, mutant phenotype, genetic interaction, expression pattern) |
| Phylogenetic | IBA, IBD, IKR, IRD | inferred from an annotated ancestor in a gene tree |
| Computational, reviewed | ISS, ISO, ISA, ISM, IGC, RCA | similarity, orthology, alignment, model, genomic context, reviewed computational analysis |
| Author/curator | TAS, NAS, IC, ND | traceable or non-traceable author statement, curator inference, no data |
| Electronic | IEA | automatic, not reviewed by a curator |

In K-12 the most frequent code is IEA (14,435 rows), then IDA (9,829) and IBA (7,325).

### 4. Using GO

QuickGO and AmiGO 2 browse terms and annotations; both can include descendant terms. **Enrichment analysis** tests whether a gene list (for example genes up-regulated in Unit 4) contains more genes annotated to a term than expected from the background, usually with a hypergeometric or Fisher test and multiple-testing correction.

### 5. KEGG

KEGG PATHWAY draws reference maps; organism-specific maps colour the enzymes encoded in that genome. Genes are linked to maps through KEGG Orthology identifiers. The course table `ecoli_k12_kegg_pathways.tsv` came from the KEGG REST API (`/link/pathway/eco`, `/list/pathway/eco`); KEGG data are free for academic use.

---

## Worked Example: Evidence for DnaK Functions

From the K-12 GO table, *dnaK* has 32 annotation rows covering 24 distinct terms (10 F, 8 P, 6 C); one term can appear twice with different evidence. Restricting to biological process terms with experimental codes leaves 6 (Practice notebook U03_P2, Ex 3.10). Statement for an annotation report: "DnaK: protein folding chaperone (IDA); involved in protein folding and response to heat (experimental evidence, EcoCyc)."

---

## Formative In-Class Checks

### Question 1
Assign each to F, P or C: "cytosol", "ATP hydrolysis activity", "response to heat".  
**Answer:** C, F, P.

### Question 2
What does the evidence code IEA mean and how should you treat such annotations?  
**Answer:** Inferred from electronic annotation, assigned automatically without curator review; treat as a hypothesis.

### Question 3
Why is GO a graph rather than a tree?  
**Answer:** A term can have more than one parent (for example a process that is part of two larger processes).
