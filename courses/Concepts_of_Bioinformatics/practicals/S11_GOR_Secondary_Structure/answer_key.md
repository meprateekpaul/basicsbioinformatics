# Instructor Answer Key & Evaluation Manual: Practical 11 (GOR Secondary Structure)

**Course Code:** CBBI-501 / CBBI-502  
**Session:** S11 (Syllabus Practical P13)  
**Curriculum Topic:** Secondary Structure Prediction Using GOR Algorithm and PSIPRED  

---

## 1. Expected Outputs & Reference Solutions

### 1.1 Complete 147-Residue Aligned Sequence Strings
*(DSSP: real `mkdssp` 4.6.1 output for 1A3N chain B, reduced to 3 states with H, G → H; E, B → E; everything else → C, the mapping used in the U09 notebook. Residues 1–2 (the initiator Met and mature Val1) have no coordinates in 1A3N chain B and are counted as coil. PSIPRED: real PSIPRED 4.0 output from the UCL server. GOR: ILLUSTRATIVE string, not GOR IV server output, because the server was down for maintenance when the data were rebuilt. Source files are in `../../data/expected/`.)*

```
Residue No:  1         11        21        31        41        51        61        
Sequence:    MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLG
DSSP 1A3N:   CCCCCHHHHHHHHHHHCCCCHHHHHHHHHHHHHHHCHHHHHHCCCCCCCCCHHHHHHCHHHHHHHHHHHH
GOR (illus.):CCHHHHHHHHHHHHHHHCCCCCCCCCHHHHHHHHHHCCCCEEEEEECCCCCCCCCCCHHHHHHHHHHHHH
PSIPRED:     CCCCCHHHHHHHHHHHHHCCHHHHHHHHHHHHHHHCHHHHHHCCCCCCCCCHHHHHCCHHHHHHHHHHHH

Residue No:  71        81        91        101       111       121       131       
Sequence:    AFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVAN
DSSP 1A3N:   HHHHHHHHCCCHHHHHHHHHHCCCCCCCCCCHHHHHHHHHHHHHHHHHHHHHCCHHHHHHHHHHHHHHHH
GOR (illus.):HCCCCCHHHHHHHHHHHHHHHHHHCCCCCCCCCHHHHHHHHHHHHHHHHHCCCCCCCHHHHHHHHHHHHH
PSIPRED:     HHHHHHHCCCCHHHHHHHHHHHHHHHCCCCHHHHHHHHHHHHHHHHHHHCHHCCHHHHHHHHHHHHHHHH

Residue No:  141    
Sequence:    ALAHKYH
DSSP 1A3N:   HHHCCCC
GOR (illus.):HHHHHHC
PSIPRED:     HHHHHCC
```

### Table 11.1: Secondary Structure Composition Comparison for Human HBB (Completed)
| Structural State | Crystallographic Truth (DSSP 1A3N Chain B) | GOR Prediction (illustrative) | PSIPRED V4.0 Prediction |
|---|:---:|:---:|:---:|
| **$\alpha$-Helix ($H$)** | 108 residues (73.5%) | 93 residues (63.3%) | 115 residues (78.2%) |
| **$\beta$-Strand ($E$)** | **0 residues (0.0%)** | **6 residues (4.1%)** | **0 residues (0.0%)** |
| **Coil / Loop ($C$)** | 39 residues (26.5%) | 48 residues (32.7%) | 32 residues (21.8%) |
| Total Residues | 147 / 100.0% | 147 / 100.0% | 147 / 100.0% |

### Table 11.2: Three-State Prediction Accuracy ($Q_3$) Calculation (Completed)
| Method | Total Residues ($N_{\text{total}}$) | Correctly Predicted Residues ($N_{\text{correct}}$) | Number of Mismatches | Calculated $Q_3$ Accuracy (%) |
|---|:---:|:---:|:---:|:---:|
| **GOR (illustrative string)** | 147 | **98** | 49 | **66.67%** |
| **PSIPRED V4.0** | 147 | **134** | 13 | **91.16%** |

*(Note: the U09 notebook computes the same values: `q3_psipred` = 91.2 and `q3_gor4` = 66.7. A GOR IV run on the live server will give its own string; across benchmark sets GOR IV averages about 64–65%, close to the illustrative value here, while PSIPRED reaches about 80% or more.)*

---

## 2. Model Answers to Discussion Questions

### Q1. Why GOR IV Predicts Spurious $\beta$-Strands
- **Model Answer:** In residues 41–46 (`FFESFG`), the illustrative GOR string (like typical GOR IV output for this region) predicts an extended $\beta$-strand (`EEEEEE`), whereas DSSP finds no strand anywhere in 1A3N chain B and PSIPRED predicts none. This occurs because the segment contains bulky aromatic phenylalanine residues (`Phe-41`, `Phe-42`, `Phe-45`) flanking a hydrophobic valine/leucine core. In Chou-Fasman and GOR statistical propensity tables, aromatic and beta-branched amino acids (Phe, Tyr, Trp, Ile, Val) possess very high conformational propensity parameters for beta-sheets ($P_\beta > 1.3$). Because GOR IV relies purely on local sequence information within a 17-residue window and lacks knowledge of the global hydrophobic tertiary packing against the heme porphyrin ring, it misidentifies this local hydrophobic segment as an extended strand.

### Q2. The Power of Evolutionary Profiles
- **Model Answer:** A single raw amino acid sequence provides only one realization of a biological protein family. However, during evolutionary divergence, natural selection strictly constrains mutations to preserve the 3D secondary structural architecture while allowing sequence identity to drift down to 20%. By constructing a **PSI-BLAST Position-Specific Scoring Matrix (PSSM)** across hundreds of homologous globin family sequences, **PSIPRED** captures evolutionary mutational tolerances at every single position. If a position tolerates only substitutions compatible with an amphipathic $\alpha$-helix (e.g., conserved hydrophobic periodicity every 3.6 residues across all vertebrate globins), the neural network readily recognizes the helical signal even when the single query sequence contains an unusual residue.

### Q3. The All-$\alpha$ Globin Fold
- **Model Answer:** The canonical globin fold (Kendrew and Perutz, 1958) consists of **eight $\alpha$-helices**, designated sequentially as **Helix A, B, C, D, E, F, G, and H**, connected by short non-helical loop segments (AB, BC, CD, etc.). 
  - The stability of the fold in the total absence of $\beta$-sheets is maintained by:
    1. **Dense Hydrophobic Core Packing:** The interior faces of the helices interlock tightly like fingers in a glove (orthogonal helical bundle), forming extensive non-polar van der Waals contacts that exclude solvent.
    2. **Heme Prosthetic Group Coordination:** The hydrophobic porphyrin ring wedges deeply between Helix E and Helix F, stabilized by the invariant proximal histidine (His-F8) and CD1 phenylalanine, acting as a structural anchor that stabilizes the entire globular tertiary fold.

### Q4. Limits of $Q_3$ Evaluation
- **Model Answer:** The simple percentage metric $Q_3$ merely calculates the ratio of correctly assigned residues over total residues. When a protein class exhibits extreme skewness (e.g., all-$\alpha$ proteins like hemoglobin where $72\%$ of residues are helix, or coiled-coil proteins where $95\%$ are helix), a naive baseline algorithm that simply predicts "Helix" for every single residue would trivially achieve a deceptively high $Q_3$ of $72\%$, despite having zero predictive discriminative ability! To overcome this, bioinformaticians evaluate:
  - **Matthew’s Correlation Coefficient (MCC):** Evaluates sensitivity and specificity per class ($H, E, C$), penalizing false positives and false negatives.
  - **Segment Overlap Score ($SOV$):** Evaluates whether entire continuous secondary structure segments (e.g., a 12-residue helix) are predicted intact, rather than assessing fragmented, noisy isolated residues.

### Q5. Modern Machine Learning in Secondary Structure
- **Model Answer:** Although tools like AlphaFold2, ESMFold, and RosettaFold predict full Cartesian 3D coordinates ($X, Y, Z$) directly from MSAs or protein language models, secondary structure prediction remains highly relevant:
  1. **Low-Resource & Ultra-Fast Annotation:** 3D deep-learning structures require immense GPU resources, whereas secondary structure prediction runs in seconds on standard CPUs for millions of metagenomic open reading frames.
  2. **De Novo Protein Design:** Designing synthetic peptides, coiled coils, and rigid structural linkers requires engineering secondary structural propensities.
  3. **Quality Validation:** Comparing predicted secondary structures against experimental circular dichroism (CD) spectroscopy spectra provides an immediate check of whether recombinant proteins are correctly folded in solution.

---

## 3. Solution to Extension / Challenge Task

1. **Segment Overlap ($SOV$) vs. $Q_3$ Concept:**
   - If an experimental 12-residue helix (`HHHHHHHHHHHH`) is predicted as `CHHHHHHHHHHH` (shifted by 1 residue), $Q_3 = 11/12 = 91.7\%$, and $SOV \approx 90\%$.
   - If the same 12-residue helix is predicted as `HHHHHCCCHHHH` (broken into two 5-residue fragments by a 2-residue coil interruption), $Q_3$ is still $10/12 = 83.3\%$. However, this broken prediction destroys the structural integrity of the helix, creating an unphysical steric clash in 3D modeling. The $SOV$ metric severely penalizes broken segments, dropping the score below $50\%$.
2. **PSIPRED Confidence Correlation:**
   - Residues with confidence $\text{Conf} \ge 7$ (accounting for ~80% of residues in HBB) achieve a $Q_3$ accuracy of **$>94\%$**. Mismatches are concentrated almost exclusively in low-confidence loop-helix boundary transitions ($\text{Conf} \le 3$).

---

## 4. Rubric & Marking Scheme

| Metric | Max Marks | Deduction Guidelines |
|---|:---:|---|
| **Pre-lab & Server Runs** | 2.0 | Deduct 0.5 if student failed to run either GOR IV or PSIPRED. |
| **Observation Tables (Table 11.1 & 11.2)** | 4.0 | Deduct 0.5 per missing metric or incorrect composition count. |
| **$Q_3$ Accuracy Calculation** | 2.0 | Full marks awarded for correct manual math ($N_{\text{correct}} / 147 \times 100$). |
| **Discussion Questions & Critical Viva** | 2.0 | Award 0.4 marks per question (must clearly explain why GOR predicts spurious beta strands). |
| **Total** | **10.0** | |
