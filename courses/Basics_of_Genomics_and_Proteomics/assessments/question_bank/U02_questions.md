# Question Bank — Unit 2: The Proteome and Tools of Proteomics

**Course:** CBBI-504 · **Lectures:** L08–L14 · **Learning outcomes:** LO2, LO3  
20 multiple-choice, 8 short-answer and 3 long-answer questions, with answers. Peak lists referred to are the synthetic teaching lists in `data/proteomics/`.

---

## A. Multiple-choice questions (1 mark each)

1. [LO2] The term "proteome" was introduced by A) Wilkins B) Sanger C) Fenn D) O'Farrell — **A**
2. [LO2] A proteoform is A) a gene family B) one specific molecular form of a protein including its modifications C) a peptide D) a 2D-gel stain — **B**
3. [LO2] Phosphorylation adds A) 42.011 Da B) 15.995 Da C) 79.966 Da D) 57.021 Da — **C**
4. [LO2] mRNA levels explain protein levels A) completely B) not at all C) only in bacteria D) only partly — **D**
5. [LO3] In IEF a protein stops moving where A) pH equals its pI B) the gel ends C) its mass is reached D) SDS binds — **A**
6. [LO3] SDS gives proteins A) a positive charge B) a charge roughly proportional to length C) a neutral charge D) their native fold — **B**
7. [LO3] Which proteins are under-represented on standard 2D gels? A) acidic cytoplasmic enzymes B) 40-kDa soluble proteins C) hydrophobic membrane proteins D) chaperones — **C**
8. [LO3] DIGE labels samples with A) radioactive phosphate B) silver C) Coomassie D) CyDyes — **D**
9. [LO3] In reversed-phase LC, peptides elute in order of increasing A) hydrophobicity B) charge C) mass D) pI — **A**
10. [LO3] MudPIT combines A) two SDS gels B) SCX and RP chromatography online with MS/MS C) MALDI and Edman D) size exclusion and Western blot — **B**
11. [LO3] Which analyser measures flight time? A) quadrupole B) Orbitrap C) TOF D) ion trap — **C**
12. [LO3] ESI typically produces A) only singly charged ions B) neutral molecules C) radicals only D) multiply charged ions — **D**
13. [LO3] Isotope peaks spaced 0.5 m/z apart indicate charge A) 2 B) 1 C) 3 D) 4 — **A**
14. [LO3] The Nobel Prize for soft ionisation (2002) went to A) Sanger and Gilbert B) Fenn and Tanaka C) Mullis and Smith D) Kendrew and Perutz — **B**
15. [LO3] Trypsin does not cleave after K or R when the next residue is A) G B) D C) P D) S — **C**
16. [LO3] In MS/MS, b-ions contain the A) C-terminus B) whole peptide C) side chains only D) N-terminus — **D**
17. [LO3] Two residues that MS cannot distinguish by mass are A) L and I B) K and R C) D and E D) F and Y — **A**
18. [LO3] In a target-decoy search, decoy hits estimate A) sensitivity B) the false discovery rate C) protein abundance D) the pI — **B**
19. [LO3] PRIDE is A) a search engine B) a gel stain C) a proteomics data repository D) a mass analyser — **C**
20. [LO3] For gel-spot identification by PMF the usual instrument is A) triple quadrupole B) FT-ICR with ETD C) GC-MS D) MALDI-TOF — **D**

## B. Short-answer questions (3 marks each)

1. [LO2] Give three reasons the proteome is more complex than the genome.  
   *Answer:* Alternative splicing; post-translational modifications; proteolytic processing (also turnover and localisation, dynamic expression).
2. [LO3] **Numerical.** Compute [M+H]⁺ of GK (G 57.02146, K 128.09496, water 18.01056, proton 1.00728).  
   *Answer:* 204.1343.
3. [LO3] **Numerical.** A neutral peptide of 1,498.75 Da is seen as [M+2H]²⁺. Give its m/z.  
   *Answer:* (1,498.75 + 2.01456)/2 = 750.38.
4. [LO3] **Numerical (pI/mass placement).** Place GroEL (pI 4.85, 57.3 kDa), CRP (8.38, 23.6 kDa) and RplL (4.60, 12.3 kDa) on a pH 4–7, 10–200 kDa gel.  
   *Answer:* GroEL and RplL on the gel (GroEL mid-height, acidic; RplL near the bottom, acidic); CRP off the basic end.
5. [LO3] **Numerical.** b5 = 441.246 and b6 = 588.314. Identify residue 6.  
   *Answer:* 147.068 Da = Phe.
6. [LO3] Explain why accurate mass measurement improves PMF.  
   *Answer:* A narrow tolerance lets fewer random database peptides match, so the gap between the correct protein and others widens.
7. [LO3] Compare gel-based and gel-free proteomics in three points.  
   *Answer:* Separates proteins vs peptides; PMF of spots vs MS/MS of each peptide; low vs high throughput and coverage of membrane proteins (gels show proteoforms better).
8. [LO3] **Numerical.** 98 decoy and 9,800 target PSMs pass a threshold. Estimate FDR.  
   *Answer:* 1 %.

## C. Long-answer questions (10 marks each)

1. [LO3] Describe 2D-PAGE from sample to identified spot. Include the principles of each dimension, detection, and the classes of proteins it misses, using the virtual-gel result for 200 *E. coli* proteins (110 of 200 on a pH 4–7, 10–200 kDa gel).  
   *Marking:* IEF (2); SDS-PAGE (2); stains/DIGE (2); spot excision and MS (2); blind spots with numbers (2).
2. [LO3] Explain the main ionisation methods and mass analysers, with resolution and typical use of each.  
   *Marking:* MALDI (2); ESI (2); TOF, quadrupole, ion trap, Orbitrap, FT-ICR (5); resolution/accuracy (1).
3. [LO3] Take a peak list through a PMF identification: digestion rules, mass calculation (VGINGFGR = 819.447), database matching, scoring, contaminants and limits; then explain how MS/MS overcomes the limits.  
   *Marking:* trypsin rules (1); mass calculation (2); matching and score gap (3); contaminants (1); limits (1); MS/MS b/y ions (2).
