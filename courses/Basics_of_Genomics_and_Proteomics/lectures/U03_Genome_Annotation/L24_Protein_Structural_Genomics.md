# Lecture 24 — Protein Structural Genomics

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Protein structural genomics — introduction  
**Primary Learning Outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.  
**Teaching week:** 9 (lecture 1 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Aim of Structural Genomics
================================================================================
* Determine 3D structures for (representatives of) all protein families.
* Then predict the rest by homology modelling.

Speaker Bullets:
* Contrast: classical structural biology picks proteins by biological interest;
  structural genomics picks them to cover fold space.
```

```
================================================================================
SLIDE 2: The Initiatives
================================================================================
  NIH Protein Structure Initiative (PSI), 2000-2015
  RIKEN Structural Genomics (Japan), SGC (Structural Genomics Consortium)
  -> >10,000 structures deposited in the PDB

Speaker Bullets:
* Many targets were proteins of unknown function, chosen as new families.
```

```
================================================================================
SLIDE 3: The Pipeline
================================================================================
  target selection -> cloning -> expression -> purification ->
  crystallisation -> X-ray data -> structure -> deposition

Speaker Bullets:
* Automated at every step; success rates fell at each stage
  (only a minority of targets gave structures).
* NMR for small proteins; later cryo-EM for complexes.
```

```
================================================================================
SLIDE 4: Fold Space
================================================================================
* Number of distinct folds is limited (~1,000-1,400 in SCOP/CATH).
* New PDB entries rarely show a new fold today.
* Classification: SCOP (class, fold, superfamily, family), CATH.

Speaker Bullets:
* Many sequence families share a few "superfolds" (TIM barrel, Rossmann).
```

```
================================================================================
SLIDE 5: Structure-Based Function Assignment
================================================================================
* Fold or superfamily match -> family-level function.
* Bound ligand in the crystal, pocket shape, active-site residues.
* Example: unknown proteins with a Rossmann fold and NAD-binding motif
  -> dehydrogenases.

Speaker Bullets:
* Structural genomics found that many "hypothetical" proteins belong
  to known enzyme superfamilies.
```

```
================================================================================
SLIDE 6: AlphaFold and AlphaFold DB
================================================================================
* AlphaFold2 (2020-21): accurate prediction from sequence for most domains.
* AlphaFold DB (EBI/DeepMind): >200 million predicted structures.
* pLDDT (0-100) measures per-residue confidence; PAE for domain placement.

Speaker Bullets:
* AlphaFold DB is today's coverage of fold space for almost all sequences.
* Predictions are models, not measurements: check confidence.
```

```
================================================================================
SLIDE 7: Using Predictions in Annotation
================================================================================
* Download predicted structure for a UniProt accession (e.g. DnaK P0A6Y8).
* Foldseek search against PDB / AFDB -> structural homologs.
* Combine with domain and context evidence (Lecture 21).

Speaker Bullets:
* Low pLDDT regions are often intrinsically disordered, not errors.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Structural genomics systematically sampled protein fold space.
* Fold space is finite; structure reveals distant relationships.
* AlphaFold DB now provides structures for nearly every protein.

Speaker Bullets:
* End of Unit 3. Next: the proteome (Unit 2).
```

---

## Detailed Comprehensive Technical Notes

### 1. Motivation

Sequence similarity becomes undetectable long before structural similarity disappears. If at least one structure is known for every family, the structure of any new protein can be modelled from a family member, and distant relationships invisible to BLAST can be recognised. Structural genomics programmes (from about 2000) aimed to solve structures for representatives of all large families.

### 2. Programmes and results

The NIH Protein Structure Initiative (PSI, 2000–2015) funded high-throughput centres in the USA; RIKEN in Japan and the Structural Genomics Consortium (human proteins of medical interest) worked in parallel. Together they deposited over 10,000 PDB structures and produced pipelines for parallel cloning, expression screening and crystallisation. Attrition was high: of many thousands of targets selected, only a fraction were purified, crystallised and solved.

### 3. Fold space

Classification databases group structures hierarchically. SCOP: class (all-α, all-β, α/β, α+β ...), fold, superfamily (probable common ancestry), family. CATH: class, architecture, topology, homologous superfamily. The number of folds grows slowly with new structures, which suggests that nature uses a limited set; a few "superfolds" (TIM barrel, Rossmann fold, ferredoxin-like) host many families.

### 4. Function from structure

A structure can suggest function by: superfamily membership; a bound ligand or cofactor in the crystal; conserved pocket residues; structural similarity of the active site to known enzymes. Limits: the same fold supports different functions, and a structure alone does not show the substrate.

### 5. AlphaFold DB

AlphaFold2 (Jumper et al. 2021) predicts structures with accuracy approaching experiment for many single domains. AlphaFold DB (Varadi et al.) contains predictions for UniProt (over 200 million entries). Each model carries pLDDT per residue (above 90 very high, 70–90 confident, below 50 often disordered) and a predicted aligned error matrix for relative domain positions. Foldseek searches millions of structures in seconds, so structure-based annotation of whole proteomes is now routine.

---

## Worked Example: Reading pLDDT

A predicted model of a 400-residue bacterial protein shows: residues 1–30 pLDDT 35; 31–250 pLDDT 92; 251–270 pLDDT 60; 271–400 pLDDT 88; PAE low within each domain, high between them.

**Step 1.** Residues 1–30: probably disordered or a signal peptide; do not interpret.  
**Step 2.** Two confident domains (31–250, 271–400) joined by a flexible linker.  
**Step 3.** High PAE between domains: their relative orientation is uncertain. Search each domain separately with Foldseek.

---

## Formative In-Class Checks

### Question 1
How did target selection in structural genomics differ from classical structural biology?  
**Answer:** Targets were chosen to cover unsolved protein families (fold space), not because of known biological interest.

### Question 2
What does a pLDDT below 50 usually indicate?  
**Answer:** Low confidence, often an intrinsically disordered region.

### Question 3
Why does a structure match not always give a precise function?  
**Answer:** One fold can carry many different activities; active-site residues and ligands determine the specific function.
