"""unit05.py - Unit 5 notebooks: RNA secondary structure."""

import nbformat as nbf

from .common import (NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice, build_quiz, code, header, md,
                     save, setup, src)

UNIT = 5
UDIR = NOTEBOOKS_DIR / UNITS[UNIT][0]

LOAD = '''
import json
import math
import numpy as np
import pandas as pd

lines = open(DATA_DIR / "sequences" / "trna_phe_yeast.fasta").read().splitlines()
trna = "".join(l.strip() for l in lines if not l.startswith(">"))
ref_lines = open(DATA_DIR / "structures" / "trna_phe_reference.dbn").read().splitlines()
ref = ref_lines[2]
print("yeast tRNA-Phe (PDB 1EHZ):", len(trna), "nt")
print(trna)
print(ref, "  <- reference cloverleaf from the 1EHZ crystal structure")
'''

TURNER = '''
d = json.load(open(DATA_DIR / "structures" / "turner2004_simplified.json"))
stack = {tuple(k.split("|")): v for k, v in d["stack"].items()}
fix = lambda t: [99.0 if v is None else v for v in t]      # None = loop length not allowed
hairpin, bulge, interior = fix(d["hairpin"]), fix(d["bulge"]), fix(d["interior"])
ml = d["multiloop"]
print("source:", d["source"])
print("hairpin loop of 3, 4, 5, 6 nt:", hairpin[3:7], "| multiloop a, b, c:", ml)
'''


# --------------------------------------------------------------------------------------------- C1
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U05_C1", "RNA Secondary Structure and the Nussinov Algorithm", 5, "Course", 40, "★★☆",
               "Lecture L26, Practical S13 (Part B)", "U02_C2"),
        md("""
        ## 1. What you will learn
        - **Represent** an RNA secondary structure as base pairs and in dot-bracket notation [LO6].
        - **Implement** Nussinov's base-pair maximisation and trace back a structure [LO6].
        - **Measure** prediction accuracy against a reference structure (sensitivity, PPV) [LO6].
        """),
        md("""
        ## 2. Biological question
        Yeast tRNA-Phe was the first tRNA whose 3-D structure was solved. Its four helices form the cloverleaf: acceptor stem, D arm, anticodon arm and T arm. The reference structure here was derived from the 1EHZ crystal coordinates (base pairs by distance and pairing rules) and agrees with the Rfam tRNA consensus. How close does the simplest folding algorithm get?
        """),
        setup("U05_C1", LOAD),
        md("""
        ## 3. Concept 1 — Dot-bracket and base pairs
        Each "(" pairs with its matching ")"; dots are unpaired. Secondary structures exclude pseudoknots (no crossing pairs i < k < j < l), which is what makes DP possible.
        """),
        code(src("dotbracket_pairs") + '''


pairs = sorted(dotbracket_pairs(ref))
print(len(pairs), "base pairs in the reference")
print([(i + 1, j + 1, trna[i] + trna[j]) for i, j in pairs[:7]], "... (acceptor stem, 1-based)")
from collections import Counter
print("pair types:", Counter(trna[i] + trna[j] for i, j in pairs))
'''),
        md("""
        **Python note.** `Counter` counts items in any iterable and returns a dict-like object.

        ## 4. Concept 2 — Nussinov's algorithm
        $N(i,j)$ = maximum pairs in $x_i..x_j$ (Durbin §10.2):
        $$N(i,j) = \\max\\{N(i+1,j),\\; N(i,j-1),\\; N(i+1,j-1) + \\delta(i,j),\\; \\max_{i<k<j} N(i,k) + N(k+1,j)\\}$$
        with δ = 1 if $x_i, x_j$ can pair (WC or GU) and a minimum hairpin loop of 3.
        """),
        code(src("can_pair", "nussinov") + '''


for s in ("GGGAAAUCC", "GGGAAAUCCCAAAGGG"):
    n, db, _ = nussinov(s)
    print(s); print(db, n, "pairs\\n")
'''),
        code('''
        n_pairs, nus_db, N = nussinov(trna)
        print(trna); print(nus_db, n_pairs, "pairs"); print(ref, "reference")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(4.5, 4))
        ax.imshow(N, cmap="viridis"); ax.set_title("Nussinov N(i, j) for tRNA-Phe")
        ax.set_xlabel("j"); ax.set_ylabel("i"); plt.tight_layout()
        plt.savefig(OUT_DIR / "nussinov_matrix.png", dpi=100); plt.show()
        '''),
        md("""
        ## 5. Concept 3 — How good is the prediction?
        Sensitivity = fraction of reference pairs predicted; PPV (positive predictive value) = fraction of predicted pairs that are in the reference.
        """),
        code(src("compare_structures") + '''


sens, ppv = compare_structures(nus_db, ref)
print(f"Nussinov: {n_pairs} pairs, sensitivity {sens:.2f}, PPV {ppv:.2f}")
'''),
        md("""
        Maximising the number of pairs packs in as many pairs as possible, including isolated pairs and GU pairs that buy no stability. The result is a poor tRNA. Real stability comes mostly from *stacking* of adjacent pairs, and loops cost free energy — the energy model of the next notebook.

        **Try it.** Run `nussinov(trna, wobble=False)`. Does forbidding GU pairs help?

        **Common mistakes**
        - Forgetting the minimum hairpin length (a pair i, j with j – i < 4 is sterically impossible).
        - Counting a 1-based vs 0-based index mismatch as a wrong prediction when comparing structures.

        ## 6. Summary
        - Secondary structure = set of non-crossing pairs; dot-bracket encodes it.
        - Nussinov: O(n³) time, O(n²) memory; maximises pairs, not stability.
        - Sensitivity and PPV measure accuracy against a reference.

        ## 7. Next
        `U05_C2_Energy_Models_and_ViennaRNA`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C2
def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U05_C2", "Energy Models, Zuker Folding and ViennaRNA", 5, "Course", 50, "★★★",
               "Lectures L27–L29, Practical S13", "U05_C1"),
        md("""
        ## 1. What you will learn
        - **Compute** the free energy of a small hairpin from nearest-neighbour parameters by hand [LO6].
        - **Fold** an RNA by free-energy minimisation with a reduced Zuker model, using Turner 2004 parameters taken from ViennaRNA [LO6].
        - **Compare** with RNAfold (ViennaRNA 2.8.0) — MFE, partition function and ensemble diversity — and with the Rfam covariance-model consensus [LO6, LO7].
        """),
        md("""
        ## 2. Biological question
        A helix of four G·C pairs closing a 3-nt loop: is it stable? Free-energy minimisation (Zuker & Stiegler 1981) answers with measured thermodynamic parameters. For tRNA-Phe the question is whether energy alone recovers the cloverleaf that Nussinov missed.
        """),
        setup("U05_C2", LOAD + "\n" + TURNER),
        md("""
        ## 3. Concept 1 — Loop decomposition and a hand calculation
        The free energy of a structure is a sum over its loops: each stacked pair of pairs contributes a stacking energy (negative), each hairpin, bulge, interior or multiloop a penalty (positive). For GGGGAAACCCC folding into `((((...))))`:
        """),
        code(src("dotbracket_pairs", "compare_structures", "simple_energy_eval") + '''


s, db = "GGGGAAACCCC", "((((...))))"
stacks = [stack[("GC", "GC")]] * 3
print("three GC/GC stacks:", stacks, "+ hairpin of 3:", hairpin[3])
print("by hand:", sum(stacks) + hairpin[3], "kcal/mol")
print("simple_energy_eval:", round(simple_energy_eval(s, db, stack, hairpin, bulge, interior,
                                                     ml["closing"], ml["per_branch"], ml["per_unpaired"]), 2))
'''),
        md("""
        The stack key ("GC", "GC") means 5'-GG-3' paired with 3'-CC-5' (outer pair G·C, inner pair G·C).

        **Try it.** Replace the inner G·C pair by A·U (`GGGAAAAUCCC`, structure `((((...))))`). How much less stable is it?

        ## 4. Concept 2 — Minimum free energy by DP
        Zuker's recursions keep V(i, j) (i·j paired) and WM(i, j) (inside a multiloop), and an exterior W. Our reduced model has stacking, loop lengths and a linear multiloop penalty, but no dangles, terminal mismatches or special hairpins, so it is deliberately simpler than RNAfold.
        """),
        code(src("simple_energy_fold") + '''


kw = dict(ml_closing=ml["closing"], ml_branch=ml["per_branch"], ml_unpaired=ml["per_unpaired"])
e, sdb = simple_energy_fold(trna, stack, hairpin, bulge, interior, **kw)
e_ref = simple_energy_eval(trna, ref, stack, hairpin, bulge, interior, **kw)
print(trna); print(sdb, f"{e:.1f} (our reduced model)"); print(ref, f"{e_ref:.1f} (reference evaluated in the same model)")
print("sensitivity %.2f, PPV %.2f" % compare_structures(sdb, ref))
'''),
        md("""
        Our reduced model finds a structure 10 kcal/mol below the cloverleaf by its own reckoning: without the terms it leaves out, long irregular helices win. This is a lesson about models, not about DP — the algorithm returns the optimum of whatever energy function it is given.

        ## 5. Compare with the tool: RNAfold
        RNAfold (ViennaRNA 2.8.0, full Turner 2004 model, `RNAfold -p --MEA`) was run on the same sequence in the data build; the RNAfold WebServer in Practical S13 runs the same program. If the `RNA` Python module is installed, the cell below runs it live; otherwise it reads the saved output.
        """),
        code('''
        try:
            import RNA
            fc = RNA.fold_compound(trna)
            mfe_db, mfe = fc.mfe()
            fc.exp_params_rescale(mfe)
            fc.pf()
            print("ViennaRNA", RNA.__version__, "(live)")
        except ImportError:
            out = open(DATA_DIR / "expected" / "rnafold_trna_phe.txt").read().splitlines()
            mfe_db, e_txt = out[2].split(" ", 1)
            mfe = float(e_txt.strip("() "))
            print("ViennaRNA not installed: using the saved RNAfold 2.8.0 output")
            print("\\n".join(out[2:]))
        print()
        print(mfe_db, f"{mfe:.2f}  RNAfold MFE")
        print(ref, "        reference")
        print("sensitivity %.2f, PPV %.2f" % compare_structures(mfe_db, ref))
        '''),
        md("""
        With the full Turner 2004 model the MFE structure is exactly the cloverleaf. The extra lines in the saved output are the partition-function results (L28): the ensemble free energy (in square brackets) is lower than the MFE, the MFE structure has only about 6 % of the Boltzmann ensemble, and the ensemble diversity (average base-pair distance between sampled structures) is about 23. A single MFE structure is one sample from a broad ensemble.

        ## 6. Comparative structure: the Rfam covariance model
        A covariance model (an SCFG, L29) for the tRNA family RF00005 was built from an alignment of many tRNAs, where compensatory mutations reveal the pairs. Infernal 1.1.5 `cmalign` aligned our sequence to it:
        """),
        code('''
        sto = open(DATA_DIR / "expected" / "cmalign_trna_phe_rf00005.sto").read().splitlines()
        row = next(l.split()[1] for l in sto if l.startswith("tRNA-Phe_yeast"))
        ss = next(l.split()[2] for l in sto if l.startswith("#=GC SS_cons"))
        print(row); print(ss)
        # WUSS notation: <> () [] {} are pairs; map alignment columns to sequence positions
        opening, closing = "<([{", ">)]}"
        st, cm_pairs, pos = {c: [] for c in opening}, set(), {}
        k = 0
        for col, ch in enumerate(row):
            if ch not in "-.":
                pos[col] = k; k += 1
        for col, ch in enumerate(ss):
            if ch in opening:
                st[ch].append(col)
            elif ch in closing:
                o = st[opening[closing.index(ch)]].pop()
                if o in pos and col in pos:
                    cm_pairs.add((pos[o], pos[col]))
        R = dotbracket_pairs(ref)
        print(f"covariance-model consensus: {len(cm_pairs)} pairs; {len(cm_pairs & R)} of the {len(R)} reference pairs")
        '''),
        md("""
        **Common mistakes**
        - Reading the MFE structure as "the" structure; check base-pair probabilities (RNAfold `-p` dot plot).
        - Comparing energies computed with different parameter sets.
        - Expecting single-sequence folding to find pseudoknots or tertiary contacts (such as G19–C56 in tRNA): the DP excludes them.

        ## 7. Summary
        | Method | tRNA-Phe result |
        |---|---|
        | Nussinov (max pairs) | poor |
        | Reduced energy model | better, not the cloverleaf |
        | RNAfold, Turner 2004 | cloverleaf (sensitivity and PPV 1.0) |
        | Rfam CM (comparative) | cloverleaf |

        ## 8. Next
        `U05_P_RNA_Secondary_Structure`, then `U05_Q_RNA_Secondary_Structure`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- P
def practice():
    intro = [code(r'''
def can_pair(a, b):
    return a + b in {"AU", "UA", "GC", "CG", "GU", "UG"}

def pairs_of(db):
    st, out = [], set()
    for k, c in enumerate(db):
        if c == "(":
            st.append(k)
        elif c == ")":
            out.add((st.pop(), k))
    return out
''')]
    ex = [
        Exercise("Ex 5.1", "★☆☆", "Read a dot-bracket string",
                 "The tRNA anticodon arm is a 5-bp stem with a 7-nt loop.",
                 "For `db = '(((((.......)))))'`, store the 0-based pairs in `p` (a set of tuples) and the number of unpaired bases in `u`.",
                 "5 pairs, 7 unpaired.",
                 "db = '(((((.......)))))'\np = ...\nu = ...",
                 "db = '(((((.......)))))'\np = pairs_of(db)\nu = db.count('.')",
                 """assert p == {(0, 16), (1, 15), (2, 14), (3, 13), (4, 12)} and u == 7, "match each ( with its )"
                 print("Ex 5.1 passed")"""),
        Exercise("Ex 5.2", "★☆☆", "Pseudoknot or not?",
                 "Secondary-structure DP excludes crossing pairs.",
                 "Write `crossing(p1, p2)` returning True if pairs (i, j) and (k, l) cross (i < k < j < l or k < i < l < j).",
                 "True for (1, 10) and (5, 15).",
                 "def crossing(p1, p2):\n    ...",
                 "def crossing(p1, p2):\n    (i, j), (k, l) = sorted([p1, p2])\n    return i < k < j < l",
                 """assert crossing((1, 10), (5, 15)) and crossing((5, 15), (1, 10))
                 assert not crossing((1, 10), (2, 9)) and not crossing((1, 4), (6, 9))
                 print("Ex 5.2 passed")"""),
        Exercise("Ex 5.3", "★★☆", "Complete the Nussinov recurrence",
                 "Base-pair maximisation is the simplest folding model.",
                 "Fill the line computing `best` from the pairing case and the bifurcation in `my_nussinov` (minimum hairpin 3).",
                 "GGGAAAUCC gives 3 pairs; GGGAAAUCCCAAAGGG gives 4.",
                 """import numpy as np
                 def my_nussinov(s):
                     n = len(s)
                     N = np.zeros((n, n), dtype=int)
                     for length in range(4, n):
                         for i in range(n - length):
                             j = i + length
                             best = max(N[i + 1, j], N[i, j - 1])
                             if can_pair(s[i], s[j]):
                                 best = ...
                             for k in range(i + 1, j):
                                 best = ...
                             N[i, j] = best
                     return int(N[0, n - 1])""",
                 """import numpy as np
                 def my_nussinov(s):
                     n = len(s)
                     N = np.zeros((n, n), dtype=int)
                     for length in range(4, n):
                         for i in range(n - length):
                             j = i + length
                             best = max(N[i + 1, j], N[i, j - 1])
                             if can_pair(s[i], s[j]):
                                 best = max(best, N[i + 1, j - 1] + 1)
                             for k in range(i + 1, j):
                                 best = max(best, N[i, k] + N[k + 1, j])
                             N[i, j] = best
                     return int(N[0, n - 1])""",
                 """assert my_nussinov("GGGAAAUCC") == 3 and my_nussinov("GGGAAAUCCCAAAGGG") == 4
                 print("Ex 5.3 passed")"""),
        Exercise("Ex 5.4", "★★☆", "Hairpin energy by hand",
                 "Turner 2004 (ViennaRNA): stack 5'GC3'/3'CG5' = –3.4, 5'CG3'/3'GC5' = –2.4, 5'GG3'/3'CC5' = –3.3; hairpin of 4 nt = +5.6.",
                 "Compute `E` for `GCGCAAAAGCGC` folding as `((((....))))`: stacks G1C12/C2G11, C2G11/G3C10, G3C10/C4G9, plus the hairpin closed by C4·G9.",
                 "a negative number in kcal/mol.",
                 "E = ...",
                 "E = -3.4 + -2.4 + -3.4 + 5.6",
                 """assert abs(E - (-3.4 - 2.4 - 3.4 + 5.6)) < 1e-9, "stacks: GC/CG, CG/GC, GC/CG"
                 print(f"E = {E:.1f} kcal/mol")
                 print("Ex 5.4 passed")"""),
        Exercise("Ex 5.5", "★★☆", "Sensitivity and PPV",
                 "Prediction accuracy has two sides.",
                 "Compute `sens` and `ppv` of `pred` against `ref`.",
                 "two fractions.",
                 "ref = '((((....))))..((...))'\npred = '(((......)))..((...))'\nsens = ...\nppv = ...",
                 "ref = '((((....))))..((...))'\npred = '(((......)))..((...))'\nR, P = pairs_of(ref), pairs_of(pred)\nsens = len(R & P) / len(R)\nppv = len(R & P) / len(P)",
                 """assert abs(sens - 5 / 6) < 1e-12 and abs(ppv - 1.0) < 1e-12, "true positives / reference pairs and / predicted pairs"
                 print("Ex 5.5 passed")"""),
        Exercise("Ex 5.6", "★★★", "Boltzmann probability",
                 "RNAfold reports the frequency of the MFE structure in the ensemble.",
                 "With RT = 0.61632 kcal/mol at 37 °C, MFE = –22.40 and ensemble free energy G = –24.13 kcal/mol, compute `p_mfe` = exp(–(MFE – G)/RT).",
                 "close to RNAfold's 0.0607.",
                 "RT, mfe, G = 0.61632, -22.40, -24.13\nimport math\np_mfe = ...",
                 "RT, mfe, G = 0.61632, -22.40, -24.13\nimport math\np_mfe = math.exp(-(mfe - G) / RT)",
                 """assert abs(p_mfe - 0.0607) < 0.002, "p = exp(-(E_mfe - G_ensemble)/RT)"
                 print(f"p_mfe = {p_mfe:.4f}")
                 print("Ex 5.6 passed")"""),
    ]
    refl = """
    1. Nussinov predicted 28 pairs for tRNA-Phe, more than the 21 in the reference. Why is "more pairs" not "more stable"?
    2. Our reduced energy model missed the cloverleaf; RNAfold found it. Which missing energy terms might matter most for tRNA?
    3. What can a covariance model built from many tRNAs see that single-sequence folding cannot?
    """
    return build_practice("U05_P", "RNA Secondary Structure", 5, "Lectures L26–L29, Practical S13",
                          "U05_C1, U05_C2", intro, ex, refl)


# --------------------------------------------------------------------------------------------- Q
def quiz():
    Q = [
        Question("q1", "Nussinov's algorithm maximises<br>(a) free energy (b) the number of base pairs (c) the number of stacked pairs (d) the partition function",
                 "b", "U05_C1 §4", "LO6"),
        Question("q2", "Pairs (2, 20) and (10, 30) in one structure form<br>(a) a multiloop (b) a bulge (c) a hairpin (d) a pseudoknot, which standard secondary-structure DP cannot represent",
                 "d", "U05_C1 §3", "LO6"),
        Question("q3", "Most of the stabilising free energy of an RNA helix comes from<br>(a) stacking between adjacent base pairs (b) hairpin loops (c) unpaired bases (d) the 3' CCA tail",
                 "a", "U05_C2 §3", "LO6"),
        Question("q4", "The time complexity of Nussinov and of Zuker folding (with bounded interior loops) is<br>(a) O(n) (b) O(n²) (c) O(n³) (d) O(2ⁿ)",
                 "c", "U05_C1 §6", "LO6"),
        Question("q5", "A covariance model (SCFG) for an RNA family uses<br>(a) only one sequence (b) compensatory base changes across an alignment of family members (c) BLOSUM62 (d) a phylogenetic tree only",
                 "b", "U05_C2 §6", "LO6"),
        Question("q6", "RNAfold reports 'frequency of mfe structure in ensemble 0.06'. This means<br>(a) the MFE structure is wrong (b) 6 % of bases are paired (c) the MFE has 6 % of the Boltzmann probability; many other structures together carry the rest (d) the energy is 6 kcal/mol",
                 "c", "U05_C2 §5", "LO6"),
        Question("q7", "RNAfold printed the line below for yeast tRNA-Phe. How many base pairs does the MFE structure have?",
                 21, "U05_C1 §3", "LO7", section="B",
                 shown_code='print("(((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))).... (-22.40)")',
                 student_answer='n_pairs = ...\ncheck("q7", n_pairs if n_pairs is not ... else "")     # LO7',
                 key_answer='n_pairs = "(((((((..((((........)))).(((((.......))))).....(((((.......)))))))))))).... ".count("(")\ncheck("q7", n_pairs)     # LO7'),
        Question("q8", "Same output. What is the minimum free energy in kcal/mol?",
                 -22.4, "U05_C2 §5", "LO7", section="B",
                 student_answer='mfe = ...\ncheck("q8", float(mfe) if mfe is not ... else "")     # LO7',
                 key_answer='mfe = -22.40\ncheck("q8", float(mfe))     # LO7'),
        Question("q9", "Compute the energy of `GGGGAAACCCC` as `((((...))))` with stack GC/GC = –3.3 (three stacks) and a 3-nt hairpin = +5.4. One decimal.",
                 -4.5, "U05_C2 §3", "LO6", section="C",
                 student_answer='E = ...\ncheck("q9", round(E, 1) if E is not ... else "")     # LO6',
                 key_answer='E = 3 * -3.3 + 5.4\ncheck("q9", round(E, 1))     # LO6'),
        Question("q10", "A prediction has 12 pairs, of which 9 are in a 21-pair reference. Compute the sensitivity to 3 decimals.",
                 0.429, "U05_C1 §5", "LO6", section="C",
                 student_answer='sens = ...\ncheck("q10", round(sens, 3) if sens is not ... else "")     # LO6',
                 key_answer='sens = 9 / 21\ncheck("q10", round(sens, 3))     # LO6'),
    ]
    return build_quiz("U05_Q", "RNA Secondary Structure", 5, "Lectures L26–L29", "U05_C1–C2, U05_P", Q)


def generate():
    UDIR.mkdir(parents=True, exist_ok=True)
    for name, fn in (("U05_C1_Nussinov_Algorithm", c1), ("U05_C2_Energy_Models_and_ViennaRNA", c2)):
        save(fn(), UDIR / f"{name}.ipynb", clear=True)
    s, k = practice()
    save(s, UDIR / "U05_P_RNA_Secondary_Structure.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U05_P_RNA_Secondary_Structure_Solutions.ipynb", clear=True)
    s, k = quiz()
    save(s, UDIR / "U05_Q_RNA_Secondary_Structure.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U05_Q_RNA_Secondary_Structure_Key.ipynb", clear=True)
