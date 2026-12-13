# Mini-Project — From Sequences to a Family Picture (10 %)

**Issued:** week 11 · **Work session:** S14 (week 14) · **Due:** week 15 · Groups of 2–3 · LO2–LO7

## Task
Choose one family from `families.md`. Then:
1. **Retrieve** 10–30 reviewed UniProtKB sequences (or Rfam seed members for an RNA family); record accessions and the date.
2. **Search**: run BLASTp (or BLASTn/Infernal for RNA) with one representative against Swiss-Prot; report the top hits with bit scores and E-values, and recompute the bit score of one hit from λ and K.
3. **Align** with Clustal Omega and MUSCLE; compare by SP score; mark conserved columns and explain one of them biologically.
4. **Profile**: build a profile HMM (`hmmbuild` or the HMMER web server) and search Swiss-Prot or the course library; report sensitivity against a negative control set.
5. **Tree** (protein families): NJ with bootstrap (your own code or Biopython) and PhyML with LG and 100 bootstraps; compare by RF distance. **Structure** (RNA families): RNAfold MFE and ensemble for two members, and the Rfam consensus; sensitivity/PPV of the predictions.
6. **Report**: 5 pages maximum (figures included) + the notebook that produced every number.

Every tool must be named with version and parameters. Numbers that you did not produce yourself must be cited.
