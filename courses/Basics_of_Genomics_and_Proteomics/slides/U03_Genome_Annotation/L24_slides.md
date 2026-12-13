---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 24: Protein Structural Genomics"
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
# Lecture 24 — Protein Structural Genomics
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 3:** Genome Annotation and Gene Function
**Learning outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.


---

## Slide 1: Aim of Structural Genomics

```text
* Determine 3D structures for (representatives of) all protein families.
* Then predict the rest by homology modelling.
```

**Speaker notes:**
* Contrast: classical structural biology picks proteins by biological interest;
  structural genomics picks them to cover fold space.

<!--
* Contrast: classical structural biology picks proteins by biological interest;
  structural genomics picks them to cover fold space.
-->


---

## Slide 2: The Initiatives

```text
  NIH Protein Structure Initiative (PSI), 2000-2015
  RIKEN Structural Genomics (Japan), SGC (Structural Genomics Consortium)
  -> >10,000 structures deposited in the PDB
```

**Speaker notes:**
* Many targets were proteins of unknown function, chosen as new families.

<!--
* Many targets were proteins of unknown function, chosen as new families.
-->


---

## Slide 3: The Pipeline

```text
  target selection -> cloning -> expression -> purification ->
  crystallisation -> X-ray data -> structure -> deposition
```

**Speaker notes:**
* Automated at every step; success rates fell at each stage
  (only a minority of targets gave structures).
* NMR for small proteins; later cryo-EM for complexes.

<!--
* Automated at every step; success rates fell at each stage
  (only a minority of targets gave structures).
* NMR for small proteins; later cryo-EM for complexes.
-->


---

## Slide 4: Fold Space

```text
* Number of distinct folds is limited (~1,000-1,400 in SCOP/CATH).
* New PDB entries rarely show a new fold today.
* Classification: SCOP (class, fold, superfamily, family), CATH.
```

**Speaker notes:**
* Many sequence families share a few "superfolds" (TIM barrel, Rossmann).

<!--
* Many sequence families share a few "superfolds" (TIM barrel, Rossmann).
-->


---

## Slide 5: Structure-Based Function Assignment

```text
* Fold or superfamily match -> family-level function.
* Bound ligand in the crystal, pocket shape, active-site residues.
* Example: unknown proteins with a Rossmann fold and NAD-binding motif
  -> dehydrogenases.
```

**Speaker notes:**
* Structural genomics found that many "hypothetical" proteins belong
  to known enzyme superfamilies.

<!--
* Structural genomics found that many "hypothetical" proteins belong
  to known enzyme superfamilies.
-->


---

## Slide 6: AlphaFold and AlphaFold DB

```text
* AlphaFold2 (2020-21): accurate prediction from sequence for most domains.
* AlphaFold DB (EBI/DeepMind): >200 million predicted structures.
* pLDDT (0-100) measures per-residue confidence; PAE for domain placement.
```

**Speaker notes:**
* AlphaFold DB is today's coverage of fold space for almost all sequences.
* Predictions are models, not measurements: check confidence.

<!--
* AlphaFold DB is today's coverage of fold space for almost all sequences.
* Predictions are models, not measurements: check confidence.
-->


---

## Slide 7: Using Predictions in Annotation

```text
* Download predicted structure for a UniProt accession (e.g. DnaK P0A6Y8).
* Foldseek search against PDB / AFDB -> structural homologs.
* Combine with domain and context evidence (Lecture 21).
```

**Speaker notes:**
* Low pLDDT regions are often intrinsically disordered, not errors.

<!--
* Low pLDDT regions are often intrinsically disordered, not errors.
-->


---

## Slide 8: Summary

```text
* Structural genomics systematically sampled protein fold space.
* Fold space is finite; structure reveals distant relationships.
* AlphaFold DB now provides structures for nearly every protein.
```

**Speaker notes:**
* End of Unit 3. Next: the proteome (Unit 2).

<!--
* End of Unit 3. Next: the proteome (Unit 2).
-->
