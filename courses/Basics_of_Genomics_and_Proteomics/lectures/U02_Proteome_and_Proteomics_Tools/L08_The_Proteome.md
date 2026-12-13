# Lecture 08 — The Proteome

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** The proteome  
**Primary Learning Outcome:** LO2 — Distinguish genome, transcriptome and proteome, and explain why the proteome cannot be read directly off the genome.  
**Teaching week:** 9 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: Defining the Proteome
================================================================================
Topic: PROTEin complement of a genOME

* Term coined by Marc Wilkins (1994-1995).
* The set of proteins expressed by a genome, cell or tissue at a given time
  under given conditions.

Speaker Bullets:
* Unlike the genome, the proteome is not one fixed list: it depends on cell
  type, developmental stage, environment and time.
```

```
================================================================================
SLIDE 2: One Gene, Many Proteins
================================================================================
Topic: Why the proteome is larger than the gene list

  ~20,000 human protein-coding genes
  -> alternative splicing and promoters  (TP53: 7 isoforms in RefSeq)
  -> post-translational modifications   (>400 PTM types)
  -> proteolytic processing              (signal peptides, pro-proteins)
  = many distinct "proteoforms"

Speaker Bullets:
* A proteoform is one specific molecular form of a protein: sequence plus
  all its modifications.
```

```
================================================================================
SLIDE 3: Post-Translational Modifications
================================================================================
Topic: Chemistry added after translation

  phosphorylation   (S, T, Y)          +79.966 Da
  acetylation       (K, N-terminus)    +42.011 Da
  glycosylation     (N, S/T)           variable
  ubiquitination    (K)                +114.043 Da (GG remnant after trypsin)
  disulfide bonds, lipidation, methylation, ...

Speaker Bullets:
* Mass shifts are how mass spectrometry detects PTMs (Lecture 13).
* Phosphorylation changes charge, so a spot moves along the pI axis on a 2D gel.
```

```
================================================================================
SLIDE 4: Processing and Localisation
================================================================================
Topic: The mature protein differs from the gene product

* E. coli OmpA: 346-aa precursor, 21-aa signal peptide removed on export.
* Insulin: preproinsulin -> proinsulin -> A and B chains.
* N-terminal methionine often removed in bacteria.

Speaker Bullets:
* Predicted mass from the gene is the precursor mass; the gel shows the
  mature protein (U02_C1 "common mistakes").
```

```
================================================================================
SLIDE 5: The Proteome Is Dynamic
================================================================================
Topic: Abundance changes with condition

* Synthesis and degradation set abundance; half-lives from minutes to days.
* E. coli heat shock: DnaK, GroEL rise within minutes.
* Dynamic range in human plasma: albumin ~40 mg/mL vs cytokines ~pg/mL
  (10 orders of magnitude).

Speaker Bullets:
* No current method sees the whole range at once; abundant proteins mask
  rare ones.
```

```
================================================================================
SLIDE 6: Sizes of Proteomes
================================================================================
Topic: Predicted proteomes from genome annotation

  M. genitalium      504 proteins (RefSeq CDS in course data)
  E. coli K-12       4,290 protein-coding genes
  yeast              6,021
  human              20,054 genes, >100,000 isoforms

Speaker Bullets:
* A "reference proteome" in UniProt is the predicted set of proteins from
  one genome, one isoform per gene in its canonical set.
```

```
================================================================================
SLIDE 7: Measuring the Proteome
================================================================================
Topic: The rest of Unit 2

  separate   -> 2D-PAGE (L10), liquid chromatography (L11)
  measure    -> mass spectrometry (L12)
  identify   -> peptide mass fingerprinting, MS/MS (L13)
  interpret  -> database search, repositories (L14)

Speaker Bullets:
* No amplification method exists for proteins (no protein PCR), so detection
  depends on abundance.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* Proteome: all proteins of a cell or organism in a given state.
* Splicing, PTMs and processing make many proteoforms per gene.
* The proteome is dynamic and spans a huge concentration range.

Speaker Bullets:
* Next: what genomics and proteomics each measure (Lecture 9).
```

---

## Detailed Comprehensive Technical Notes

### 1. Origin and definition

Marc Wilkins introduced "proteome" in 1994 for the protein complement of a genome. Proteomics is the large-scale study of proteins: their identity, abundance, modifications, interactions, localisation and structure. Because a cell's proteins depend on its type and state, a proteome is always the proteome of something specific, such as "the *E. coli* K-12 proteome in mid-log phase in LB at 37 °C".

### 2. Sources of protein diversity

1. **Alternative splicing and promoters** (Lecture 7): the *TP53* RefSeqGene record has 8 protein records encoding 7 distinct isoforms.
2. **Post-translational modifications (PTMs)**: phosphorylation (+79.966 Da), acetylation (+42.011 Da), methylation (+14.016 Da), glycosylation, ubiquitination, lipidation, disulfide bond formation. Modifications regulate activity, localisation and lifetime.
3. **Proteolytic processing**: removal of signal peptides, initiator methionine, pro-peptides; activation of zymogens. *E. coli* OmpA is made as a 346-aa precursor and loses a 21-aa signal peptide on export (our sequence file holds the precursor; pI 5.99, 37.2 kDa computed in U02_C1).
4. **Complex formation and localisation**: the same polypeptide can act differently in different complexes or compartments.

The term **proteoform** (Smith and Kelleher 2013) names each distinct molecular form. A single human gene can give dozens of proteoforms.

### 3. Dynamics

Protein abundance reflects synthesis rate and degradation rate. Bacterial proteins are mostly stable during growth and diluted by cell division; regulatory proteins can have half-lives of minutes (for example the heat-shock sigma factor σ32 is degraded rapidly by FtsH). In human plasma, protein concentrations span more than ten orders of magnitude, which is the central analytical problem of biomarker discovery.

### 4. Proteome and genome numbers

A predicted proteome is obtained by translating annotated CDS. For the course organisms: *M. genitalium* 504 proteins, *M. pneumoniae* 672, *E. coli* K-12 4,300 protein records (4,290 genes in the RefSeq summary), O157:H7 Sakai 5,067. UniProt reference proteomes list one canonical sequence per gene plus isoforms.

### 5. Why proteomics is technically harder than genomics

- No amplification: proteins cannot be copied like DNA.
- Diverse chemistry: hydrophobic membrane proteins, very basic or acidic proteins, very small or very large ones behave differently in every separation.
- Dynamic range and modifications multiply the number of species to measure.

---

## Worked Example: Mature Mass of OmpA

**Data:** OmpA precursor (b0957) 346 aa, 37.2 kDa (U02_C1); signal peptide 21 aa.

**Step 1.** Mature length = 346 − 21 = 325 aa.  
**Step 2.** Average residue mass ≈ 37,200 / 346 ≈ 107.5 Da per residue (≈ 110 Da is the usual rule of thumb).  
**Step 3.** Mature mass ≈ 37.2 − 21 × 0.1075 ≈ 34.9 kDa. On a 2D gel OmpA appears about 2 kDa lower than the precursor prediction. (Its pI also shifts slightly because the signal peptide carries basic residues.)

---

## Formative In-Class Checks

### Question 1
Give three reasons why the number of distinct human proteins is much larger than 20,000.  
**Answer:** Alternative splicing, post-translational modifications and proteolytic processing (also alternative promoters and translation starts).

### Question 2
A protein is phosphorylated on two serines. By how much does its mass change?  
**Answer:** 2 × 79.966 = +159.93 Da.

### Question 3
Why can a low-abundance cytokine be missed in a plasma proteomics experiment even if the instrument is sensitive?  
**Answer:** Abundant proteins such as albumin dominate the sample and the measurement; the dynamic range (about 10¹⁰) exceeds what one analysis can cover.
