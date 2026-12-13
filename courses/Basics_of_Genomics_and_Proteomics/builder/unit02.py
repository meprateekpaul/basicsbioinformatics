"""
unit02.py - Unit 2, The Proteome and Tools of Proteomics.

Notebooks
  U02_C1_Virtual_2D_Gel
  U02_C2_Peptide_Mass_Fingerprinting
  U02_P_Proteomics (+ solutions)
  U02_Q_Proteomics (+ key)

The peak lists in data/proteomics/ are SYNTHETIC (in-silico digests of real E. coli
proteins, see data/README.md); the notebooks say so wherever they are used.
"""

import hashlib

import nbformat as nbf
import pandas as pd
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

from .common import (DATA_DIR, NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice,
                     build_quiz, code, header_cell, md, save, setup_cell)

UNIT_DIR = NOTEBOOKS_DIR / UNITS[2][0]
SOL = UNIT_DIR / "solutions"

MASS_CODE = '''
# Monoisotopic residue masses (Da); a peptide mass = sum of residues + one water.
# U is selenocysteine, present in a few E. coli formate dehydrogenases.
MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768,
        "C": 103.00919, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
        "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
        "Y": 163.06333, "W": 186.07931, "U": 150.95364}
WATER, PROTON = 18.01056, 1.00728

def tryptic_digest(seq, missed=0):
    """Cut after K or R unless the next residue is P. missed = allowed missed cleavages."""
    pieces, cur = [], ""
    for i, aa in enumerate(seq):
        cur += aa
        nxt = seq[i + 1] if i + 1 < len(seq) else ""
        if aa in "KR" and nxt != "P":
            pieces.append(cur); cur = ""
    if cur:
        pieces.append(cur)
    peptides = []
    for i in range(len(pieces)):
        for j in range(i, min(i + missed + 1, len(pieces))):
            peptides.append("".join(pieces[i:j + 1]))
    return peptides

def mh_plus(peptide):
    """[M+H]+ monoisotopic mass of a peptide."""
    return sum(MONO[a] for a in peptide) + WATER + PROTON
'''


def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U02_C1", "A Virtual 2D Gel", 2, "Course", 35, "★☆☆",
                    "Lectures L08–L10, Practical S12 (proteomics in silico)"),
        md("""
        ## 1. What you will learn
        - **Compute** the isoelectric point (pI) and molecular weight of proteins from their sequences [LO3].
        - **Plot** a set of *E. coli* proteins as a virtual two-dimensional gel [LO3].
        - **Identify** which proteins a standard 2D gel would miss, and why [LO2, LO3].
        """),
        md("""
        ## 2. Biological question
        Two-dimensional PAGE separates proteins first by isoelectric point (isoelectric focusing) and then by mass (SDS-PAGE).
        If we know a protein's sequence, we can predict where its spot should appear. Which *E. coli* proteins would land on
        a typical gel, and which would run off its edges?
        """),
        setup_cell("U02_C1", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\n"
                   "from Bio import SeqIO\nfrom Bio.SeqUtils.ProtParam import ProteinAnalysis"),
        md("""
        ## 3. Concept 1 — pI and mass from sequence
        The **pI** is the pH at which the protein's net charge is zero; it depends on the numbers of acidic (D, E, C-terminus)
        and basic (K, R, H, N-terminus) groups. Mass is the sum of residue masses. Biopython's `ProteinAnalysis` computes both
        (average mass, in daltons). Its pK values are close to those used by Expasy Compute pI/Mw, so results usually agree
        to about 0.05 pH units.
        """),
        code("""
        land = list(SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta"))
        rows = []
        for r in land:
            gene = r.description.split("gene=")[1].split()[0]
            pa = ProteinAnalysis(str(r.seq))
            rows.append({"locus_tag": r.id, "gene": gene, "length": len(r.seq),
                         "pI": round(pa.isoelectric_point(), 2), "MW_kDa": round(pa.molecular_weight() / 1000, 1)})
        landmarks = pd.DataFrame(rows)
        landmarks
        """),
        md("""
        **Try it.** Ribosomal protein L12 (*rplL*) and H-NS bind nucleic acid or sit in the ribosome. Before running the next
        line, predict whether their pI is above or below 7. Then compare with OmpA (outer membrane) and EF-Tu (cytoplasm).

        **Common mistakes**
        - Forgetting that a precursor sequence includes the signal peptide: OmpA and OmpF lose 21 and 22 residues on export, so the
          mature proteins on a real gel are about 2 kDa lighter than the values here.
        - Reading average mass (used for gels) as monoisotopic mass (used for peptide masses in Lecture L12).
        """),
        code("""
        landmarks.sort_values("pI")
        """),
        md("""
        L7/L12 (*rplL*) is a surprise: it is one of the very few **acidic** ribosomal proteins; most ribosomal proteins have
        pI above 10. Of the 12 landmarks only CRP is basic.

        ## 4. Concept 2 — 200 proteins on a virtual gel
        `ecoli_k12_200_proteins.fasta` holds 200 proteins drawn at random (seed 504) from the 4,300 annotated in NC_000913.3.
        We plot pI on the x-axis and mass on a log y-axis, the way a 2D gel is drawn.
        """),
        code("""
        rows = []
        for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_200_proteins.fasta", "fasta"):
            # ProtParam does not know selenocysteine (U); count it as cysteine for pI and mass
            seq = str(r.seq).replace("*", "").replace("U", "C")
            pa = ProteinAnalysis(seq)
            rows.append({"locus_tag": r.id, "pI": pa.isoelectric_point(), "MW_kDa": pa.molecular_weight() / 1000,
                         "gravy": pa.gravy()})
        gel = pd.DataFrame(rows)
        print(gel.describe().round(2))

        fig, ax = plt.subplots(figsize=(7, 6))
        ax.scatter(gel["pI"], gel["MW_kDa"], s=14, color="tab:blue", alpha=0.6, label="200 random proteins")
        ax.scatter(landmarks["pI"], landmarks["MW_kDa"], s=40, color="tab:red", label="landmarks")
        for _, r in landmarks.iterrows():
            ax.annotate(r["gene"], (r["pI"], r["MW_kDa"]), fontsize=8, xytext=(3, 3), textcoords="offset points")
        ax.add_patch(plt.Rectangle((4, 10), 3, 190, fill=False, ls="--", color="grey"))
        ax.text(4.05, 205, "pH 4–7 strip, 10–200 kDa", fontsize=8, color="grey")
        ax.set_yscale("log"); ax.set_xlim(3, 12.5)
        ax.set_xlabel("isoelectric point (pI)"); ax.set_ylabel("molecular weight (kDa, log scale)")
        ax.set_title("Virtual 2D gel of E. coli K-12 proteins"); ax.legend(fontsize=8)
        plt.tight_layout(); plt.savefig(OUT_DIR / "virtual_2d_gel.png", dpi=120); plt.show()
        """),
        md("""
        The pI values form two clouds, one acidic (around pH 5–6) and one basic (around pH 9–10), with few proteins near pH 7.5.
        This bimodal pattern is seen in every proteome studied; it arises because proteins carry a net charge in the cell and are
        rarely stable near their pI at the cytoplasmic pH.

        ## 5. Concept 3 — what the gel misses
        A common analytical gel uses a pH 4–7 strip and separates roughly 10–200 kDa. Count what falls outside.
        """),
        code("""
        inside = gel[(gel.pI.between(4, 7)) & (gel.MW_kDa.between(10, 200))]
        too_basic = gel[gel.pI > 7]
        too_small = gel[gel.MW_kDa < 10]
        print(f"on a pH 4-7, 10-200 kDa gel: {len(inside)} of {len(gel)} ({100 * len(inside) / len(gel):.0f} %)")
        print(f"pI above 7                  : {len(too_basic)}")
        print(f"smaller than 10 kDa         : {len(too_small)}")
        # hydrophobic (membrane) proteins: positive GRAVY score
        print(f"GRAVY > 0.3 (likely membrane): {(gel.gravy > 0.3).sum()}")
        """),
        md("""
        Basic proteins (ribosomal proteins, DNA-binding proteins), very small proteins and hydrophobic membrane proteins are the
        classic blind spots of 2D-PAGE. Membrane proteins are poorly soluble in the IEF buffer and often do not enter the first
        dimension at all. These gaps are one reason gel-free LC-MS/MS ("shotgun") proteomics replaced 2D gels for discovery work (Lecture L11).

        **Try it.** Widen the strip to pH 3–10. How many proteins are now on the gel? Which group is still missing?

        **Common mistakes**
        - Assuming one gene gives one spot: post-translational modifications (phosphorylation, processing) give spot trains with shifted pI.
        - Ignoring abundance: a protein inside the window may still be invisible if it is present at a few copies per cell.

        ## 6. Compare with the tool
        In Practical S12 you paste the same landmark sequences into **Expasy Compute pI/Mw**
        (https://web.expasy.org/compute_pi/). Record its values next to `landmarks` above. Differences larger than 0.1 pH unit
        usually mean a different sequence (for example a mature chain instead of the precursor) was pasted.

        ## 7. Summary
        1. pI and mass can be predicted from sequence; 2D-PAGE separates by both.
        2. *E. coli* protein pIs are bimodal (acidic and basic groups).
        3. A pH 4–7 gel shows only part of the proteome; basic, small and membrane proteins are under-represented.
        4. Signal peptides and modifications move real spots away from the predicted position.

        | Function | What it did |
        |---|---|
        | `ProteinAnalysis(seq).isoelectric_point()` | predicted pI |
        | `ProteinAnalysis(seq).molecular_weight()` | average mass (Da) |
        | `ProteinAnalysis(seq).gravy()` | mean hydropathy |
        | `series.between(a, b)` | True where a ≤ value ≤ b |

        ## 8. Next
        `U02_C2_Peptide_Mass_Fingerprinting`.
        """),
    ]
    return nb


def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U02_C2", "Peptide Mass Fingerprinting", 2, "Course", 40, "★★☆",
                    "Lectures L12–L14, Practical S12 (PeptideMass, Mascot PMF)", "U02_C1"),
        md("""
        ## 1. What you will learn
        - **Digest** a protein with trypsin in silico and compute monoisotopic [M+H]⁺ peptide masses [LO3].
        - **Match** a peak list against a small protein database within a mass tolerance and rank the candidates [LO3].
        - **Compute** b- and y-ion masses for one peptide, the basis of tandem-MS sequencing [LO3].
        """),
        md("""
        ## 2. Biological question
        A spot is cut out of a 2D gel, digested with trypsin and measured by MALDI-TOF. The spectrum is a list of peptide masses.
        Which protein was in the spot? Peptide mass fingerprinting (PMF) answers this by comparing the measured masses with
        the masses expected from every protein in a database.

        > **The peak lists used here are synthetic.** They were generated by `data/build_data.py` from in-silico tryptic digests of
        > real *E. coli* K-12 proteins, with ±0.03 Da jitter, three trypsin autolysis peaks and three random noise peaks added.
        > They are teaching data, not measured spectra.
        """),
        setup_cell("U02_C2", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom Bio import SeqIO\n" + MASS_CODE),
        md("""
        ## 3. Concept 1 — tryptic digestion and peptide masses
        Trypsin cuts after lysine (K) or arginine (R), except when the next residue is proline (P). The setup cell defined
        `tryptic_digest()` and `mh_plus()`. MALDI usually gives singly protonated ions, so the observed m/z equals [M+H]⁺.
        """),
        code("""
        demo = "MTIKVGINGFGRIGRIVFRAAQK"   # first 23 residues of E. coli GapA
        for p in tryptic_digest(demo):
            print(f"{p:15s} {mh_plus(p):10.4f}")
        """),
        md("""
        **Try it.** Change `missed=0` to `missed=1` in `tryptic_digest(demo, missed=1)`. Why do longer peptides appear, and why do
        real search engines allow one or two missed cleavages?

        **Common mistakes**
        - Forgetting the water: a peptide's mass is the residue sum **plus** H₂O (18.011 Da).
        - Mixing monoisotopic and average masses: MALDI-TOF peptide peaks are monoisotopic.
        """),
        md("""
        ## 4. Concept 2 — the peak list and the database
        The database is the 212 *E. coli* proteins used in U02_C1 (200 random + 12 landmarks).
        """),
        code("""
        db = {}
        for f in ["ecoli_k12_200_proteins.fasta", "ecoli_k12_landmark_proteins.fasta"]:
            for r in SeqIO.parse(DATA_DIR / "proteins" / f, "fasta"):
                gene = r.description.split("gene=")[1].split()[0]
                db[r.id] = (gene, str(r.seq).replace("*", ""))
        print(len(db), "proteins in the search database")

        peaks = pd.read_csv(DATA_DIR / "proteomics" / "pmf_peaklist_demo.tsv", sep="\\t", comment="#")
        print(len(peaks), "peaks")
        fig, ax = plt.subplots(figsize=(9, 3))
        ax.vlines(peaks["mz"], 0, peaks["intensity"])
        ax.set_xlabel("m/z"); ax.set_ylabel("intensity"); ax.set_title("pmf_peaklist_demo (synthetic)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "demo_spectrum.png", dpi=110); plt.show()
        """),
        md("""
        ## 5. Concept 3 — matching and ranking
        For each protein: digest it, compute its peptide masses (700–3,500 Da, the usual MALDI range), and count how many
        observed peaks lie within the tolerance of any of them. The protein that explains the most peaks is the best candidate;
        the fraction of its sequence covered by matched peptides is a second check.
        """),
        code("""
        def pmf_search(peak_mz, db, tol=0.1, missed=0):
            rows = []
            for acc, (gene, seq) in db.items():
                peps = [p for p in tryptic_digest(seq, missed) if 700 <= mh_plus(p) <= 3500]
                masses = np.array([mh_plus(p) for p in peps])
                matched_peps = set()
                n_match = 0
                for mz in peak_mz:
                    hit = np.where(np.abs(masses - mz) <= tol)[0]
                    if len(hit):
                        n_match += 1
                        matched_peps.update(peps[i] for i in hit)
                coverage = sum(len(p) for p in matched_peps) / len(seq)
                rows.append({"locus_tag": acc, "gene": gene, "matched_peaks": n_match,
                             "coverage_%": round(100 * coverage, 1), "length": len(seq)})
            return pd.DataFrame(rows).sort_values(["matched_peaks", "coverage_%"], ascending=False).reset_index(drop=True)

        result = pmf_search(peaks["mz"].values, db, tol=0.1)
        result.head(8)
        """),
        md("""
        The top protein matches far more peaks than the runner-up. That **gap** is what makes an identification convincing;
        Mascot turns it into a probability-based score (MOWSE), and a score above its significance threshold (p < 0.05) is accepted.
        The unmatched peaks are the trypsin autolysis peaks (842.51, 1045.56, 2211.10) and noise.

        **Try it.** Set `tol=1.0`. Does the winner change? Does the gap to the second protein shrink? A wide tolerance lets
        random peptides match by chance, which is why accurate mass measurement matters.

        **Common mistakes**
        - Ranking by matched peaks only: long proteins have many peptides and match noise more often; use coverage and the gap as well.
        - Forgetting contaminant peaks (trypsin, keratin) before calling a protein.
        """),
        md("""
        ## 6. Concept 4 — tandem MS: b- and y-ions
        In MS/MS a single peptide ion is fragmented, mostly at peptide bonds. N-terminal fragments are **b-ions**
        (residue sum + proton) and C-terminal fragments are **y-ions** (residue sum + water + proton). The mass difference between
        consecutive b-ions (or y-ions) is one residue, so the spectrum can be read as a sequence.
        """),
        code("""
        def b_y_ions(peptide):
            rows = []
            for i in range(1, len(peptide)):
                b = sum(MONO[a] for a in peptide[:i]) + PROTON
                y = sum(MONO[a] for a in peptide[i:]) + WATER + PROTON
                rows.append({"cleavage after": peptide[:i], "ion pair": f"b{i} / y{len(peptide) - i}", "b": round(b, 3), "y": round(y, 3)})
            return pd.DataFrame(rows)

        top_gene = result.loc[0, "gene"]
        seq = db[result.loc[0, "locus_tag"]][1]
        pep = [p for p in tryptic_digest(seq) if 8 <= len(p) <= 12][0]
        print("peptide:", pep, "| [M+H]+ =", round(mh_plus(pep), 4))
        b_y_ions(pep)
        """),
        md("""
        Check: for every row, b + y = [M+H]⁺ + 1.007 (one extra proton). Leucine and isoleucine have identical masses, so MS/MS
        cannot tell them apart.

        ## 7. Compare with the tool
        In Practical S12 you (1) digest the same protein in **Expasy PeptideMass** (monoisotopic, [M+H]⁺, trypsin, 0 missed
        cleavages) and compare its list with `tryptic_digest()`; (2) paste `pmf_peaklist_demo.tsv` into the free
        **Mascot Peptide Mass Fingerprint** search (SwissProt, taxonomy *Escherichia coli*, ±0.1 Da, MH⁺, monoisotopic).
        Mascot searches all of Swiss-Prot instead of our 212 proteins, so its score is lower than a toy search would suggest,
        but its top hit should be the same protein as `result.loc[0]`.

        ## 8. Summary
        1. Trypsin gives predictable peptides; their monoisotopic [M+H]⁺ masses form a fingerprint.
        2. PMF ranks database proteins by how many observed peaks they explain within a tolerance.
        3. The gap between the first and second candidate, and sequence coverage, decide whether an identification is credible.
        4. MS/MS fragments one peptide into b- and y-ions, whose mass ladders give sequence.
        5. Narrow mass tolerance reduces chance matches.

        | Function | What it did |
        |---|---|
        | `tryptic_digest(seq, missed)` | in-silico trypsin digest |
        | `mh_plus(peptide)` | [M+H]⁺ monoisotopic mass |
        | `pmf_search(peaks, db, tol)` | rank proteins by matched peaks |
        | `b_y_ions(peptide)` | fragment ion ladder |

        ## 9. Next
        `U02_P_Proteomics` (two unknown peak lists) and `U02_Q_Proteomics`.
        """),
    ]
    return nb


def _locus_hash(lt):
    return hashlib.sha256(("U02_P" + lt).encode()).hexdigest()[:12]


def practice():
    intro = """
    ## How to use this notebook
    Replace every `...` in a `TODO` cell, run it, then run the **Check** cell. The setup cell defines the mass functions from
    U02_C2 (`tryptic_digest`, `mh_plus`, `MONO`, `WATER`, `PROTON`).
    The two unknown peak lists are **synthetic teaching data** made from real *E. coli* protein sequences (see `data/README.md`).
    """
    setup = "import pandas as pd\nimport numpy as np\nfrom Bio import SeqIO\nfrom Bio.SeqUtils.ProtParam import ProteinAnalysis\nimport hashlib\n" + MASS_CODE + '''
db = {}
for f in ["ecoli_k12_200_proteins.fasta", "ecoli_k12_landmark_proteins.fasta"]:
    for r in SeqIO.parse(DATA_DIR / "proteins" / f, "fasta"):
        db[r.id] = (r.description.split("gene=")[1].split()[0], str(r.seq).replace("*", ""))
print(len(db), "proteins loaded into db")
'''
    land = list(SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta"))
    pis = {r.description.split("gene=")[1].split()[0]: ProteinAnalysis(str(r.seq)).isoelectric_point() for r in land}
    basic = sorted(g for g, v in pis.items() if v > 7)
    basic_hash = hashlib.sha256(("U02_P" + ",".join(basic)).encode()).hexdigest()[:12]
    ompa = next(str(r.seq) for r in land if "ompA" in r.description)
    n_ompa_true = sum(1 for p in _digest_py(ompa) if 700 <= _mh(p) <= 3500)

    ex = [
        Exercise("Ex 2.1", "★", "pI and mass of the landmark proteins",
                 "Every spot on a 2D gel has two coordinates: pI and apparent mass.",
                 "Build a DataFrame `land` with columns `gene`, `pI`, `MW_kDa` for the 12 proteins in `ecoli_k12_landmark_proteins.fasta`.",
                 "12 rows; GroEL about 57 kDa.",
                 """
                 rows = []
                 for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta"):
                     gene = r.description.split("gene=")[1].split()[0]
                     pa = ProteinAnalysis(str(r.seq))
                     rows.append({"gene": gene, "pI": ..., "MW_kDa": ...})
                 land = pd.DataFrame(rows)
                 land
                 """,
                 """
                 rows = []
                 for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta"):
                     gene = r.description.split("gene=")[1].split()[0]
                     pa = ProteinAnalysis(str(r.seq))
                     rows.append({"gene": gene, "pI": pa.isoelectric_point(), "MW_kDa": pa.molecular_weight() / 1000})
                 land = pd.DataFrame(rows)
                 land
                 """,
                 """
                 assert len(land) == 12, "there are 12 landmark proteins"
                 g = land.set_index("gene")
                 assert 56 < g.loc["groL", "MW_kDa"] < 58, "MW_kDa should be in kilodaltons (divide by 1000)"
                 assert 4 < g.loc["groL", "pI"] < 5.5, "GroEL is an acidic protein"
                 print("Ex 2.1 passed")
                 """, section="## Warm-up ★"),
        Exercise("Ex 2.2", "★", "Which landmarks are basic?",
                 "On a pH 4–7 strip, proteins with pI above 7 never focus.",
                 "Store an alphabetically sorted list of the gene names with pI > 7 in `basic`.",
                 "a short list of names.",
                 """
                 basic = sorted(...)
                 basic
                 """,
                 """
                 basic = sorted(land.loc[land["pI"] > 7, "gene"])
                 basic
                 """,
                 f"""
                 assert isinstance(basic, list), "basic should be a list"
                 assert hashlib.sha256(("U02_P" + ",".join(basic)).encode()).hexdigest()[:12] == "{basic_hash}", \\
                     "not the right set of genes: compare each pI with 7"
                 print("Ex 2.2 passed")
                 """),
        Exercise("Ex 2.3", "★", "m/z of a doubly charged ion",
                 "Electrospray (ESI) gives multiply charged ions; m/z = (M + z × 1.00728) / z.",
                 "A peptide has neutral monoisotopic mass M = 1,498.75 Da. Compute the m/z of its [M+2H]²⁺ ion as `mz2` (4 decimals).",
                 "a number near 750.",
                 """
                 M = 1498.75
                 mz2 = ...
                 mz2
                 """,
                 """
                 M = 1498.75
                 mz2 = round((M + 2 * PROTON) / 2, 4)
                 mz2
                 """,
                 """
                 assert abs(mz2 - 750.3823) < 0.001, f"{mz2} is not right: add two protons, then divide by the charge"
                 print("Ex 2.3 passed")
                 """),
        Exercise("Ex 2.4", "★★", "Digest OmpA",
                 "OmpA is one of the most abundant outer-membrane proteins of *E. coli* and a frequent 2D-gel landmark.",
                 "Digest OmpA (`db['b0957']`) with trypsin (no missed cleavages). Store the number of peptides between 700 and 3,500 Da in `n_ompa`.",
                 "an integer between 10 and 30.",
                 """
                 ompa = db["b0957"][1]
                 peps = tryptic_digest(ompa)
                 n_ompa = ...
                 n_ompa
                 """,
                 """
                 ompa = db["b0957"][1]
                 peps = tryptic_digest(ompa)
                 n_ompa = sum(1 for p in peps if 700 <= mh_plus(p) <= 3500)
                 n_ompa
                 """,
                 f"""
                 assert n_ompa == {n_ompa_true}, \\
                     f"{{n_ompa}} is not right: keep peptides with 700 <= mh_plus(p) <= 3500"
                 print("Ex 2.4 passed")
                 """, section="## Core ★★"),
        Exercise("Ex 2.5", "★★", "Identify unknown 1",
                 "A spot from an *E. coli* membrane fraction gave the peak list `pmf_unknown_1.tsv` (synthetic).",
                 "Run `pmf_search` on it (tolerance 0.1 Da) and store the locus tag of the best protein in `unknown1`.",
                 "a locus tag such as `b1234`; the best protein should explain clearly more peaks than the second.",
                 """
                 def pmf_search(peak_mz, db, tol=0.1, missed=0):
                     rows = []
                     for acc, (gene, seq) in db.items():
                         masses = np.array([mh_plus(p) for p in tryptic_digest(seq, missed) if 700 <= mh_plus(p) <= 3500])
                         n = sum(1 for mz in peak_mz if np.any(np.abs(masses - mz) <= tol))
                         rows.append({"locus_tag": acc, "gene": gene, "matched_peaks": n})
                     return pd.DataFrame(rows).sort_values("matched_peaks", ascending=False).reset_index(drop=True)

                 peaks1 = pd.read_csv(DATA_DIR / "proteomics" / "pmf_unknown_1.tsv", sep="\\t", comment="#")
                 res1 = ...
                 unknown1 = ...
                 res1.head(3)
                 """,
                 """
                 def pmf_search(peak_mz, db, tol=0.1, missed=0):
                     rows = []
                     for acc, (gene, seq) in db.items():
                         masses = np.array([mh_plus(p) for p in tryptic_digest(seq, missed) if 700 <= mh_plus(p) <= 3500])
                         n = sum(1 for mz in peak_mz if np.any(np.abs(masses - mz) <= tol))
                         rows.append({"locus_tag": acc, "gene": gene, "matched_peaks": n})
                     return pd.DataFrame(rows).sort_values("matched_peaks", ascending=False).reset_index(drop=True)

                 peaks1 = pd.read_csv(DATA_DIR / "proteomics" / "pmf_unknown_1.tsv", sep="\\t", comment="#")
                 res1 = pmf_search(peaks1["mz"].values, db, tol=0.1)
                 unknown1 = res1.loc[0, "locus_tag"]
                 res1.head(3)
                 """,
                 f"""
                 assert hashlib.sha256(("U02_P" + unknown1).encode()).hexdigest()[:12] == "{_locus_hash('b0957')}", \\
                     "not the protein in the spot: did you take row 0 of the sorted result?"
                 print("Ex 2.5 passed —", db[unknown1][0])
                 """),
        Exercise("Ex 2.6", "★★", "Identify unknown 2 and judge the evidence",
                 "A large cytoplasmic spot gave `pmf_unknown_2.tsv` (synthetic).",
                 "Identify the protein as `unknown2` and compute `gap`, the difference in matched peaks between the first and second candidates.",
                 "a locus tag and a gap of several peaks.",
                 """
                 peaks2 = pd.read_csv(DATA_DIR / "proteomics" / "pmf_unknown_2.tsv", sep="\\t", comment="#")
                 res2 = pmf_search(peaks2["mz"].values, db, tol=0.1)
                 unknown2 = ...
                 gap = ...
                 print(unknown2, db[unknown2][0], gap)
                 """,
                 """
                 peaks2 = pd.read_csv(DATA_DIR / "proteomics" / "pmf_unknown_2.tsv", sep="\\t", comment="#")
                 res2 = pmf_search(peaks2["mz"].values, db, tol=0.1)
                 unknown2 = res2.loc[0, "locus_tag"]
                 gap = int(res2.loc[0, "matched_peaks"] - res2.loc[1, "matched_peaks"])
                 print(unknown2, db[unknown2][0], gap)
                 """,
                 f"""
                 assert hashlib.sha256(("U02_P" + unknown2).encode()).hexdigest()[:12] == "{_locus_hash('b0014')}", "not the right protein"
                 assert gap >= 5, "the gap should be at least 5 peaks"
                 print("Ex 2.6 passed")
                 """),
        Exercise("Ex 2.7", "★★★", "How tolerant can a search be?",
                 "Mass accuracy decides how many random peptides match by chance.",
                 "For tolerances 0.05, 0.1, 0.5, 1.0 and 2.0 Da, run `pmf_search` on unknown 2 and record the gap between first and second candidates in the dictionary `gaps`.",
                 "the gap shrinks as the tolerance widens.",
                 """
                 gaps = {}
                 for tol in [0.05, 0.1, 0.5, 1.0, 2.0]:
                     r = ...
                     gaps[tol] = ...
                 gaps
                 """,
                 """
                 gaps = {}
                 for tol in [0.05, 0.1, 0.5, 1.0, 2.0]:
                     r = pmf_search(peaks2["mz"].values, db, tol=tol)
                     gaps[tol] = int(r.loc[0, "matched_peaks"] - r.loc[1, "matched_peaks"])
                 gaps
                 """,
                 """
                 assert set(gaps) == {0.05, 0.1, 0.5, 1.0, 2.0}
                 assert gaps[2.0] < gaps[0.1], "a wide tolerance should reduce the gap"
                 print("Ex 2.7 passed")
                 """, section="## Challenge ★★★ (optional)"),
    ]
    reflection = """
    ## Reflection
    1. OmpA would run on a real gel about 2 kDa lighter than the mass you computed in Ex 2.1. Why?
    2. Why can PMF identify a protein from a pure spot but fail on a complex mixture, where LC-MS/MS succeeds?
    3. Which of the 12 landmark proteins would you not expect to see on a pH 4–7 gel, and how would you look for them instead?
    """
    answers = """
    1. The sequence in the file is the precursor. OmpA's 21-residue N-terminal signal peptide is removed when the protein is
       exported, so the mature protein is shorter and lighter.
    2. PMF assumes all peaks come from one protein; with many proteins the peaks mix and no single protein explains a large
       share of them. LC-MS/MS identifies each peptide separately from its fragment ions, so it does not need a pure sample.
    3. CRP (pI about 8.4), the only basic landmark, would not focus on a pH 4–7 strip; neither would most ribosomal proteins
       (L7/L12 is an exception, being acidic). Use a basic IEF strip (for example pH 6–11) or gel-free LC-MS/MS.
    """
    return build_practice("U02_P", "Proteomics", 2, 50, "Lectures L08–L14, Practical S12", "U02_C1, U02_C2",
                          intro, ex, reflection, extra_setup=setup, reflection_answers=answers)


def _digest_py(seq):
    out, cur = [], ""
    for i, aa in enumerate(seq):
        cur += aa
        nxt = seq[i + 1] if i + 1 < len(seq) else ""
        if aa in "KR" and nxt != "P":
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


_MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768,
         "C": 103.00919, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
         "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
         "Y": 163.06333, "W": 186.07931, "U": 150.95364}


def _mh(p):
    return sum(_MONO[a] for a in p) + 18.01056 + 1.00728


def quiz():
    pep = "VGINGFGR"
    q9 = round(_mh(pep), 2)
    mz3 = round((2000.00 + 3 * 1.00728) / 3, 2)
    intro = """
    ## How to use this quiz
    Ten questions, about 15 minutes. Type your answer between the quotes and run the cell. This is a self-test.
    """
    qs = [
        Question("q1", "A", "In 2D-PAGE, the first dimension separates proteins by …", "b", "U02_C1 §2", "LO3",
                 ["(a) molecular weight", "(b) isoelectric point", "(c) hydrophobicity", "(d) abundance"]),
        Question("q2", "A", "Which group of proteins is most often **missing** from 2D gels?", "d", "U02_C1 §5", "LO3",
                 ["(a) abundant acidic cytoplasmic enzymes", "(b) chaperones of 50–70 kDa", "(c) glycolytic enzymes",
                  "(d) hydrophobic membrane proteins"]),
        Question("q3", "A", "MALDI and ESI are both …", "a", "Lecture L12", "LO3",
                 ["(a) ionisation methods", "(b) mass analysers", "(c) detectors", "(d) protein separation gels"]),
        Question("q4", "A", "Which mass analyser measures m/z from the time an ion takes to fly down a field-free tube?", "c", "Lecture L12", "LO3",
                 ["(a) quadrupole", "(b) ion trap", "(c) time-of-flight (TOF)", "(d) Orbitrap"]),
        Question("q5", "A", "Trypsin cleaves a polypeptide …", "c", "U02_C2 §3", "LO3",
                 ["(a) before every K and R", "(b) after F, W and Y", "(c) after K or R unless the next residue is P", "(d) at random peptide bonds"]),
        Question("q6", "A", "Why is the proteome of a cell **not** simply a translation of its genome?", "d", "Lecture L08", "LO2",
                 ["(a) the genetic code differs between cells", "(b) proteins are made from RNA viruses",
                  "(c) the genome changes in every cell division",
                  "(d) alternative splicing, post-translational modification and regulated expression and turnover"]),
        Question("q7", "B", """
                 A PMF search printed this ranking (tolerance 0.1 Da):

                 | rank | gene | matched peaks | coverage % |
                 |---|---|---|---|
                 | 1 | gapA | 12 | 41.2 |
                 | 2 | rpoB | 3 | 2.0 |
                 | 3 | lacZ | 3 | 2.6 |

                 Which statement is best supported?
                 """, "b", "U02_C2 §5", "LO3",
                 ["(a) the spot contains RNA polymerase", "(b) gapA is identified; the large gap to rank 2 makes it credible",
                  "(c) no identification is possible because coverage is below 50 %", "(d) all three proteins are present in equal amounts"]),
        Question("q8", "B", """
                 In the b/y-ion table of a peptide, consecutive b-ions differ by 113.084 Da. Which residue(s) could that be?
                 """, "a", "U02_C2 §6", "LO3",
                 ["(a) leucine or isoleucine", "(b) lysine or glutamine", "(c) asparagine", "(d) methionine"]),
        Question("q9", "C", f"""
                 Compute the monoisotopic [M+H]⁺ mass of the tryptic peptide `{pep}` (from GapA). Round to two decimal places.
                 """, q9, "U02_C2 §3", "LO3",
                 code_before="""
                 MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768,
                         "C": 103.00919, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
                         "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
                         "Y": 163.06333, "W": 186.07931, "U": 150.95364}
                 WATER, PROTON = 18.01056, 1.00728
                 """,
                 student_line='mh = None   # replace None: residue masses + WATER + PROTON\ncheck("q9", round(mh, 2) if mh is not None else "")',
                 key_line=f'mh = sum(MONO[a] for a in "{pep}") + WATER + PROTON\ncheck("q9", round(mh, 2))'),
        Question("q10", "C", """
                 A peptide of neutral monoisotopic mass 2,000.00 Da is seen by ESI as a triply charged ion [M+3H]³⁺.
                 At what m/z does it appear? Round to two decimal places.
                 """, mz3, "U02_P Ex 2.3", "LO3",
                 student_line='mz = None   # (M + 3 x PROTON) / 3\ncheck("q10", round(mz, 2) if mz is not None else "")',
                 key_line='mz = (2000.00 + 3 * PROTON) / 3\ncheck("q10", round(mz, 2))'),
    ]
    return build_quiz("U02_Q", "Proteomics", 2, 15, "Lectures L08–L14, Practical S12", "U02_C1, U02_C2, U02_P", intro, qs)


def generate():
    paths = []
    for nb, name in [(c1(), "U02_C1_Virtual_2D_Gel.ipynb"), (c2(), "U02_C2_Peptide_Mass_Fingerprinting.ipynb")]:
        save(nb, UNIT_DIR / name)
        paths.append(UNIT_DIR / name)
    stu, sol = practice()
    save(stu, UNIT_DIR / "U02_P_Proteomics.ipynb")
    save(sol, SOL / "U02_P_Proteomics_Solutions.ipynb")
    q, k = quiz()
    save(q, UNIT_DIR / "U02_Q_Proteomics.ipynb")
    save(k, SOL / "U02_Q_Proteomics_Key.ipynb")
    return paths + [UNIT_DIR / "U02_P_Proteomics.ipynb", SOL / "U02_P_Proteomics_Solutions.ipynb",
                    UNIT_DIR / "U02_Q_Proteomics.ipynb", SOL / "U02_Q_Proteomics_Key.ipynb"]
