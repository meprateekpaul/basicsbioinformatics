# Practical Examination Pool (10 %)

Each student draws one **tool task** (T) and one **algorithm task** (A); 60 minutes; then a 10-minute viva. All tasks can be done offline with the saved outputs in `data/expected/` if a server is down.

## Tool tasks
- **T1** Retrieve NM_018947 from NCBI; report CDS coordinates and translate it; compare with UniProt P99999.
- **T2** Run ORFfinder (min 150 nt) on NM_018947; identify the annotated CDS among the ORFs and explain why length alone does not identify it.
- **T3** Read the UniProt text entry of P69905; list the line codes and extract the sequence and the haem-binding features.
- **T4** Run EMBOSS Needle on HBA vs HBB (defaults); explain score 292.5, identity and gaps; reproduce the score in Biopython.
- **T5** Read `blastp_hba_human_swissprot.xml`; recompute the bit score of any hit from λ = 0.267, K = 0.041.
- **T6** Compare FASTA36 and SSEARCH36 hit lists for LGB2 on the course library at E < 0.001.
- **T7** Align the nine human globins with Clustal Omega; compute the SP score; list invariant columns.
- **T8** Read the HMMER tblout files; report E-values of the six Durbin globins and explain EFFN.
- **T9** Read the PhyML output; report the model, log-likelihood and the support of the HUMAN–MACMU clade.
- **T10** Fold tRNA-Phe with RNAfold; report MFE, ensemble free energy and MFE frequency; score against the reference.

## Algorithm tasks
- **A1** Complete a Needleman–Wunsch recurrence and check it on HEAGAWGHEE/PAWHEAE (BLOSUM50, –8 → 1).
- **A2** Complete Smith–Waterman and check the local score 28 on the same pair.
- **A3** Complete the X and Y updates of Gotoh; check ACCCTG/ATG (open –4, extend –1, +2/–1 → 0).
- **A4** Solve λ by bisection for +1/–1 DNA (→ ln 3).
- **A5** Compute an SP score function and check 4689 on the Clustal Omega globin MSA.
- **A6** Complete the forward algorithm and check P("3166626") = 2.767 × 10⁻⁵.
- **A7** Implement p- and Kimura distances; check human–yeast 0.375 / 0.516.
- **A8** Implement Fitch for one site; check the 5-site example (length 5).
- **A9** Complete Nussinov; check GGGAAAUCC → 3 pairs.
- **A10** Compute sensitivity/PPV of a predicted dot-bracket against the tRNA reference.

## Viva (sample questions)
What does each number in your output mean? Which algorithm produced it? What would change if the gap penalty / database / model changed?

## Marking (20 → 10 %)
Tool task 8 · algorithm task 8 · viva 4.
