# Lecture 21 — Identifying Function II: Conserved Domains and Structure

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 3:** Genome Annotation and Gene Function  
**Syllabus Topic:** Determining gene function through conserved protein structure  
**Primary Learning Outcome:** LO5 — Assign a putative function to a new gene using sequence similarity, conserved domains, Gene Ontology and pathway databases, and state how confident the assignment is.  
**Teaching week:** 7 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Proteins Are Built from Domains
================================================================================
* Domain: an independently folding, evolutionarily reusable unit (~50-250 aa).
* E. coli ThrA = aspartokinase domain + ACT domains + homoserine dehydrogenase domain.

Speaker Bullets:
* Domains recombine; a protein's function often follows from its domains.
* This explains partial BLAST hits (Lecture 20).
```

```
================================================================================
SLIDE 2: Profiles Detect Distant Homologs
================================================================================
* A profile (position-specific scoring matrix) or profile HMM summarises
  a whole family alignment.
* Conserved positions weigh more than variable ones.
* Finds homologs below 25 % pairwise identity.

Speaker Bullets:
* PSI-BLAST builds profiles iteratively; HMMER searches profile HMMs.
```

```
================================================================================
SLIDE 3: Domain Databases
================================================================================
  Pfam         profile HMMs of families (now within InterPro)
  CDD (NCBI)   conserved domains; run automatically with BLAST
  SMART, PROSITE, PANTHER, TIGRFAMs ...
  InterPro     integrates member databases; InterProScan runs them all

Speaker Bullets:
* InterPro entries map to GO terms (InterPro2GO): source of many IEA terms.
```

```
================================================================================
SLIDE 4: Motifs and Active Sites
================================================================================
* PROSITE patterns: e.g. P-loop (Walker A) G-x(4)-G-K-[ST] for ATP/GTP binding.
* Catalytic residues conserved in an MSA support function (Practical S09).

Speaker Bullets:
* A motif match alone is weak evidence (short patterns match by chance);
  combine with domain and context.
```

```
================================================================================
SLIDE 5: Structure Is More Conserved than Sequence
================================================================================
* Proteins with < 20 % identity can share the same fold.
* Structural similarity search: DALI, Foldseek.
* Fold classification: SCOP, CATH.

Speaker Bullets:
* Chothia and Lesk (1986): structural deviation grows slowly as sequence
  identity falls.
```

```
================================================================================
SLIDE 6: Function from Predicted Structure
================================================================================
* AlphaFold DB: predicted structures for >200 million UniProt proteins.
* Search a predicted structure against PDB/AFDB with Foldseek.
* A fold match to an enzyme family + conserved active-site geometry
  suggests function.

Speaker Bullets:
* Many "hypothetical proteins" now have structure-based family assignments.
```

```
================================================================================
SLIDE 7: Context Methods
================================================================================
* Gene neighbourhood: conserved operons (Lecture 23).
* Gene fusion ("Rosetta stone"): fused in one species -> interacting in another.
* Phylogenetic profiles: genes gained and lost together.
* Co-expression (Unit 4), interaction data (Lecture 9).

Speaker Bullets:
* STRING combines these signals.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Domain databases (Pfam, CDD, InterPro) give function for partial or weak hits.
* Structure is conserved beyond detectable sequence similarity.
* Context methods add evidence without any similarity.

Speaker Bullets:
* Practical S07: InterProScan and QuickGO on the course genes.
```

---

## Detailed Comprehensive Technical Notes

### 1. Domains

A protein domain is a compact unit of structure that can fold on its own and appears in different proteins in different combinations. Function frequently maps to domains: the P-loop NTPase domain binds nucleotides; the ACT domain binds amino acids and regulates enzymes. *E. coli* ThrA (820 aa) combines aspartokinase, ACT and homoserine dehydrogenase domains, which is why a *B. subtilis* aspartokinase covers only part of it.

### 2. Profiles and HMMs

A profile summarises a multiple alignment of a family: at each position it records which residues are allowed and how often. A profile hidden Markov model also models insertions and deletions. Searching with a profile detects family members whose pairwise identity to any single member is below the twilight zone. Pfam (about 20,000 families in recent releases) is built from profile HMMs with curated seed alignments and gathering thresholds.

### 3. InterPro

InterPro integrates Pfam, PROSITE, SMART, PANTHER, CDD, CATH-Gene3D, SUPERFAMILY and others into single entries with descriptions and GO mappings. InterProScan runs all member methods on a protein. GO terms obtained through InterPro2GO carry the evidence code IEA; in our K-12 GO table rows with `assigned_by` = InterPro are of this type (U03_C4).

### 4. Structure-based function

Protein structure diverges more slowly than sequence. Fold-level similarity can be found by structural alignment (DALI, TM-align) or fast 3D-alphabet search (Foldseek). With AlphaFold predictions available for almost all UniProt sequences, a protein of unknown function can be assigned to a family by its predicted fold. Fold similarity alone does not fix function: the TIM barrel fold, for instance, hosts dozens of enzyme activities, so active-site residues must be checked.

### 5. Confidence levels

| Evidence | Typical confidence |
|---|---|
| Ortholog of a characterised protein, > 50 % identity, full length | high (name and function) |
| Pfam/InterPro family match, full length | medium (family-level function) |
| Single domain or motif | low (partial function) |
| Fold similarity only | low; hypothesis to test |
| Context (operon, fusion) only | suggestive |

---

## Worked Example: Annotating a Weak Hit

A predicted protein of 195 aa has its best BLAST hit to *B. subtilis* MoaB at 32.7 % identity over 49 % of its length (orf00011 in U03_C3; RefSeq *mog*).

**Step 1.** BLAST evidence is weak for transfer.  
**Step 2.** Run InterProScan (Practical S07). For this protein you should see the MoaB/MogA molybdopterin-binding domain (InterPro IPR001453), which the UniProt entry for *E. coli* Mog also lists. A domain covering most of the protein is stronger evidence than the partial BLAST hit.  
**Step 3.** Gene context: in other bacteria *mog* sits near molybdenum cofactor genes.  
**Step 4.** Annotation: "molybdopterin adenylyltransferase (MogA family)", evidence: domain + similarity; RefSeq agrees ("molybdopterin adenylyltransferase").

---

## Formative In-Class Checks

### Question 1
Why can a profile HMM detect homologs that pairwise BLAST misses?  
**Answer:** It weights conserved positions using information from the whole family, so a distant member that keeps the key residues still scores well.

### Question 2
What does InterProScan do?  
**Answer:** It runs the member databases of InterPro (Pfam, PROSITE, SMART, PANTHER, etc.) on a protein and reports integrated domain/family entries with GO mappings.

### Question 3
Why is a matching fold not enough to assign a precise enzyme function?  
**Answer:** Common folds such as the TIM barrel support many different activities; the active-site residues and substrate-binding details decide the function.
