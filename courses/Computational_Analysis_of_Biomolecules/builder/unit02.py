"""unit02.py - Unit 2 notebooks: pairwise alignment."""

import nbformat as nbf

from .common import (NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice, build_quiz, code, header, md,
                     save, setup, src)

UNIT = 2
UDIR = NOTEBOOKS_DIR / UNITS[UNIT][0]

LOAD = '''
from Bio.Align import PairwiseAligner, substitution_matrices
import math
import random
from itertools import product
import numpy as np
import pandas as pd

NEG = float("-inf")
B62 = substitution_matrices.load("BLOSUM62")
B50 = substitution_matrices.load("BLOSUM50")

def read_fasta(path):
    """Return a dict {name: sequence} from a FASTA file."""
    seqs, name = {}, None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:].split()[0]; seqs[name] = []
            elif name is not None and line:
                seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}

globins = read_fasta(DATA_DIR / "sequences" / "globins_durbin6.fasta")
names = list(globins)
hba, hbb, lgb2 = globins[names[0]], globins[names[1]], globins[names[4]]
print("HBA", len(hba), "| HBB", len(hbb), "| LGB2", len(lgb2))
'''


def aligner_cell():
    return code('''
    def biopython_score(x, y, matrix, mode, open_gap, extend_gap):
        """Score from Biopython's PairwiseAligner, used to check our own implementations."""
        al = PairwiseAligner()
        al.substitution_matrix = matrix
        al.mode = mode
        al.open_gap_score = open_gap
        al.extend_gap_score = extend_gap
        return al.score(x, y)
    ''')


# --------------------------------------------------------------------------------------------- C1
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C1", "The Scoring Model and Log-Odds Scores", 2, "Course", 35, "★★☆",
               "Lecture L4, Practical S4 (Part B)", "U01_C2"),
        md("""
        ## 1. What you will learn
        - **Read** BLOSUM62 as a table of log-odds scores in half-bits [LO3].
        - **Recover** the target pair frequencies a substitution matrix implies [LO3].
        - **Show** that the expected score of random pairs is negative, and why local alignment needs this [LO3].
        - **Score** a given alignment column by column, including affine gaps [LO2].
        """),
        md("""
        ## 2. Biological question
        Why does BLOSUM62 give W–W +11 but L–L only +4, and I–L +2 but E–V –2? Each entry answers "how much more often do these two residues sit opposite each other in true alignments than by chance?" Here we read the matrix that way and use it to score the HBA–HBB alignment that EMBOSS Needle produced.
        """),
        setup("U02_C1", LOAD),
        md("""
        ## 3. Concept 1 — A substitution score is a log-odds ratio
        Durbin et al. §2.2: with match-model pair probability $p_{ab}$ and background frequencies $q_a$,
        $$s(a,b) = \\frac{1}{\\lambda}\\log\\frac{p_{ab}}{q_a q_b}.$$
        BLOSUM matrices are scaled in half-bits ($s = 2\\log_2$ ratio, rounded), so a score of +4 means the pair is about $2^{4/2} = 4$ times more frequent in alignments than by chance.
        """),
        code('''
        aa = "ARNDCQEGHILKMFPSTWYV"
        table = pd.DataFrame([[int(B62[a][b]) for b in aa] for a in aa], index=list(aa), columns=list(aa))
        print(table)
        for a, b in [("W", "W"), ("L", "L"), ("I", "L"), ("E", "V"), ("E", "D")]:
            s = B62[a][b]
            print(f"s({a},{b}) = {s:+.0f}  ->  pair is {2 ** (s / 2):.2f} x as frequent as by chance")
        '''),
        md("""
        **Try it.** Find the most negative entry in the table. Predict which residue pair it involves before printing `table.min().min()`.

        **Common mistakes**
        - Treating BLOSUM scores as identities or similarities on a 0–1 scale; they are log ratios.
        - Forgetting the scale: half-bits for BLOSUM62, third-bits for BLOSUM50 and the PAM family.
        """),
        md("""
        ## 4. Concept 2 — Target frequencies and the expected score
        Inverting the formula gives the target frequencies the matrix assumes: $p_{ab} = q_a q_b\\, e^{\\lambda s(a,b)}$. They should sum to 1 for the right λ (Unit 2, L10). With $\\lambda = \\ln 2 / 2$ (half-bits) and the residue frequencies of our course library, the sum comes close to 1 but not exactly, because BLOSUM62 was built from different background frequencies and rounded to integers.

        The **expected score** of two random residues, $\\sum_{ab} q_a q_b s(a,b)$, must be negative; otherwise long random alignments would get high local scores.
        """),
        code(src("background_frequencies", "expected_score") + '''


library = read_fasta(DATA_DIR / "sequences" / "course_search_library.fasta")
q = background_frequencies(list(library.values()))
lam_half_bit = np.log(2) / 2
total = sum(q[a] * q[b] * np.exp(lam_half_bit * B62[a][b]) for a in q for b in q)
print("sum of implied target frequencies:", round(total, 3))
print("expected score of a random pair:", round(expected_score(B62, q), 3))
print("expected identity under the match model:",
      round(sum(q[a] * q[a] * np.exp(lam_half_bit * B62[a][a]) for a in q) / total, 3))
'''),
        md("""
        **Python note.** `sum(... for a in q for b in q)` is a *generator expression* with two nested loops — the same as two `for` loops adding into an accumulator.

        **Try it.** Replace B62 with B50 and `lam_half_bit` with `np.log(2) / 3` (third-bits). Does the expected identity go up or down? BLOSUM50 is meant for more distant sequences.
        """),
        md("""
        ## 5. Concept 3 — Scoring an alignment column by column
        The score of an alignment is the sum of substitution scores plus gap scores. With affine gaps (EMBOSS default: open 10, extend 0.5) a gap of length $g$ costs $10 + 0.5(g-1)$. EMBOSS Needle also leaves end gaps unpenalised by default. We recompute Needle's reported score of 292.5 for HBA vs HBB.
        """),
        code('''
        from Bio import AlignIO
        aln = AlignIO.read(DATA_DIR / "expected" / "needle_hba_hbb.txt", "emboss")
        a, b = str(aln[0].seq), str(aln[1].seq)

        def score_alignment(a, b, matrix, gap_open, gap_extend, free_end_gaps=True):
            """Sum of substitution scores; each gap run costs gap_open + (length - 1) * gap_extend."""
            total, k, n = 0.0, 0, len(a)
            columns = []
            while k < n:
                if a[k] != "-" and b[k] != "-":
                    total += matrix[a[k]][b[k]]; columns.append(matrix[a[k]][b[k]]); k += 1
                    continue
                row = 0 if a[k] == "-" else 1           # which row has the gap
                start = k
                while k < n and (a[k] if row == 0 else b[k]) == "-":
                    k += 1
                g = k - start
                at_end = start == 0 or k == n
                cost = 0.0 if (free_end_gaps and at_end) else -(gap_open + (g - 1) * gap_extend)
                total += cost; columns.extend([cost / g] * g)
            return total, columns

        s, cols = score_alignment(a, b, B62, 10, 0.5)
        print("recomputed score:", s, "| EMBOSS Needle reports 292.5")
        '''),
        code('''
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(10, 2.5))
        ax.bar(range(len(cols)), cols, width=1.0, color=["tab:blue" if c >= 0 else "tab:red" for c in cols])
        ax.set_xlabel("alignment column"); ax.set_ylabel("score")
        ax.set_title("Per-column contribution to the HBA–HBB Needle score (gap cost spread over the gap)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "column_scores.png", dpi=100); plt.show()
        '''),
        md("""
        **Try it.** The sickle-cell mutation changes HBB Glu6 to Val. Without re-aligning, how much does the HBA–HBB score change if position 6 of HBB becomes V? (Look up s(·,E) and s(·,V) for the HBA residue opposite it.)

        **Common mistakes**
        - Charging the gap-open cost for every gap position, not once per gap.
        - Comparing scores computed with and without end-gap penalties.

        ## 6. Compare with the tool
        The recomputed 292.5 equals the score in `needle_hba_hbb.txt` (EMBOSS 6.6.0). Biopython's aligner with the same settings finds the same optimum:
        """),
        code('''
        al = PairwiseAligner(); al.substitution_matrix = B62; al.mode = "global"
        al.open_gap_score = -10; al.extend_gap_score = -0.5; al.end_gap_score = 0
        print("Biopython optimal score:", al.score(hba, hbb))
        '''),
        md("""
        ## 7. Summary
        - s(a,b) = (1/λ) log(p_ab / q_a q_b); BLOSUM62 uses half-bits.
        - The implied target frequencies sum to about 1 for the matrix's own λ.
        - Expected random score must be negative (about –0.93 here).
        - Alignment score = substitution scores + gap costs; affine gaps charge an opening once.

        | Function | Does |
        |---|---|
        | `background_frequencies(seqs)` | residue frequencies q_a |
        | `expected_score(matrix, q)` | Σ q_a q_b s(a,b) |
        | `score_alignment(a, b, ...)` | total score of a given alignment |

        ## 8. Next
        `U02_C2_Global_Local_and_Overlap_DP`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C2
def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C2", "Global, Local and Overlap Alignment by Dynamic Programming", 2, "Course", 45, "★★☆",
               "Lecture L5, Practical S5 (Part B)", "U02_C1"),
        md("""
        ## 1. What you will learn
        - **Implement** Needleman–Wunsch (global) and Smith–Waterman (local) with a linear gap score, including traceback [LO2].
        - **Change** the boundary conditions to get overlap (ends-free) alignment and repeated matches [LO2].
        - **Verify** each implementation against Biopython on Durbin's example and on globins [LO2].
        """),
        md("""
        ## 2. Biological question
        HBA and HBB are homologous along their whole length; leghaemoglobin (LGB2) shares only a diverged globin fold with them. Which alignment mode answers which question — "are these the same protein family end to end?" versus "is there a shared region?" Durbin's example (HEAGAWGHEE vs PAWHEAE, BLOSUM50, gap –8) lets us check every cell by hand first.
        """),
        setup("U02_C2", LOAD),
        aligner_cell(),
        md("""
        ## 3. Concept 1 — Global alignment (Needleman–Wunsch)
        $$F(i,j) = \\max\\{F(i-1,j-1) + s(x_i,y_j),\\; F(i-1,j) + d,\\; F(i,j-1) + d\\}$$
        with $F(i,0) = i\\,d$, $F(0,j) = j\\,d$ and $d$ a negative gap score. Traceback starts at $F(n,m)$.
        """),
        code(src("needleman_wunsch") + '''


x, y = "HEAGAWGHEE", "PAWHEAE"
score, F, ax, ay = needleman_wunsch(x, y, B50, -8)
print(pd.DataFrame(F.astype(int), index=["-"] + list(x), columns=["-"] + list(y)))
print("\\nscore", score)
print(ax); print(ay)
print("Biopython:", biopython_score(x, y, B50, "global", -8, -8))
'''),
        md("""
        This reproduces Durbin's Figure 2.5: score 1, alignment `HEAGAWGHE-E` / `--P-AW-HEAE` (or an equal-scoring variant).

        **Python note.** `F.astype(int)` converts the float table for printing; `pd.DataFrame(..., index=, columns=)` labels rows and columns with the residues.

        **Try it.** Change the gap score to –4 and predict whether the alignment gets more or fewer gaps.
        """),
        md("""
        ## 4. Concept 2 — Local alignment (Smith–Waterman)
        Add 0 as a fourth option, so a local alignment can start anywhere; take the maximum over the whole matrix and stop the traceback at a 0.
        """),
        code(src("smith_waterman") + '''


score, F, lx, ly, start = smith_waterman(x, y, B50, -8)
print(pd.DataFrame(F.astype(int), index=["-"] + list(x), columns=["-"] + list(y)))
print("\\nlocal score", score, "| starts at", start)
print(lx); print(ly)
print("Biopython:", biopython_score(x, y, B50, "local", -8, -8))
'''),
        md("""
        Durbin Figure 2.6: score 28, `AWGHE` / `AW-HE`.

        **Common mistakes**
        - Starting the local traceback at the bottom-right cell.
        - Forgetting that the expected score must be negative; with a positive expected score SW returns near-global alignments.
        """),
        md("""
        ## 5. Concept 3 — Repeated matches and overlap alignment
        Two more boundary changes (Durbin §2.3):
        - **Repeated matches**: collect several non-overlapping local matches, each scoring above a threshold T; an extra row 0 state records "between matches".
        - **Overlap (ends-free)**: start with zeros in the first row and column and finish at the best cell of the last row or column, so overhanging ends are free. Used for fragment assembly and for proteins of different lengths.
        """),
        code(src("repeated_matches", "overlap_alignment") + '''


print("repeated matches (T = 20):", repeated_matches(x, y, B50, -8, 20))
print("overlap:", overlap_alignment(x, y, B50, -8))
al = PairwiseAligner(); al.substitution_matrix = B50; al.mode = "global"
al.open_gap_score = al.extend_gap_score = -8; al.end_gap_score = 0
print("Biopython overlap (free end gaps):", al.score(x, y))
'''),
        md("""
        The repeated-match total is 9, the value in Durbin's Figure 2.7 (each match contributes its score minus T = 20). The overlap score of 25 is the global alignment with free end gaps, and Biopython agrees.

        ## 6. Globins: global vs local
        """),
        code('''
        rows = []
        for tag, other in [("HBB", hbb), ("LGB2", lgb2)]:
            g = needleman_wunsch(hba, other, B62, -8)[0]
            l = smith_waterman(hba, other, B62, -8)[0]
            rows.append({"pair": "HBA vs " + tag, "global (ours)": g,
                         "global (Biopython)": biopython_score(hba, other, B62, "global", -8, -8),
                         "local (ours)": l, "local (Biopython)": biopython_score(hba, other, B62, "local", -8, -8)})
        print(pd.DataFrame(rows).to_string(index=False))
        '''),
        md("""
        For HBA vs HBB global and local scores are equal (264): the best local alignment already spans almost everything. For HBA vs LGB2 the global score is negative (–15) while the local score is 32: only part of the proteins aligns well. Whether 32 is meaningful is the question of significance (U02_C5).

        **Try it.** Align HBA against GLB1_GLYDI (`globins[names[5]]`) both ways and place it between HBB and LGB2.

        ## 7. Compare with the tool
        In Practical S5 you run EMBOSS Needle (global) and Water (local) at EBI on the same pairs. They use affine gaps, so their scores are in U02_C3; the matching of our numbers to Biopython above is the check for this notebook.

        ## 8. Summary
        - One recurrence; the boundary conditions decide global, local, overlap or repeated matches.
        - Local alignment needs the 0 option, the matrix maximum, and a negative expected score.
        - Time and memory are O(nm).

        | Function | Mode |
        |---|---|
        | `needleman_wunsch` | global |
        | `smith_waterman` | local |
        | `overlap_alignment` | ends-free |
        | `repeated_matches` | several local matches above T |

        ## 9. Next
        `U02_C3_Affine_Gaps_Gotoh`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C3
def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C3", "Affine Gaps: Gotoh's Algorithm", 2, "Course", 40, "★★★",
               "Lectures L6–L7, Practical S5 (Part B)", "U02_C2"),
        md("""
        ## 1. What you will learn
        - **Explain** why one long indel should cost less than several short ones, and write the affine gap cost γ(g) = d + (g–1)e [LO2].
        - **Implement** Gotoh's three-matrix recurrence and check it against Biopython [LO2].
        - **Reproduce** the EMBOSS Needle score for HBA vs HBB and see how gap parameters change a twilight-zone alignment [LO2, LO7].
        """),
        md("""
        ## 2. Biological question
        Insertions and deletions in proteins usually happen as single events of several residues, often in loops between helices. In globins, the D helix present in HBB is missing in HBA, a single multi-residue deletion. A linear gap score charges each missing residue separately; an affine score charges the event once plus a smaller extension cost.
        """),
        setup("U02_C3", LOAD),
        aligner_cell(),
        md("""
        ## 3. Concept 1 — Three states
        Keep three matrices (Durbin §2.4; Biopython sign convention, both gap scores negative):
        - $M(i,j)$: best score ending with $x_i$ aligned to $y_j$;
        - $X(i,j)$: ending with $x_i$ opposite a gap; $Y(i,j)$: ending with $y_j$ opposite a gap.

        $$M(i,j) = s(x_i,y_j) + \\max\\{M, X, Y\\}(i-1,j-1)$$
        $$X(i,j) = \\max\\{M(i-1,j) + o,\\; X(i-1,j) + e,\\; Y(i-1,j) + o\\}$$
        $$Y(i,j) = \\max\\{M(i,j-1) + o,\\; Y(i,j-1) + e,\\; X(i,j-1) + o\\}$$
        A gap of length g scores $o + (g-1)e$.
        """),
        code(src("gotoh")),
        md("""
        ### Worked example by hand
        DNA, match +2, mismatch –1, open –4, extend –1: `ACCCTG` vs `ATG`. The best alignment is `ACCCTG` / `A---TG`: three matches (+6) and one gap of length 3 (–4 –1 –1 = –6), total 0. With a linear gap of –4 per residue the same gap would cost –12.
        """),
        code('''
        dna = {a: {b: (2 if a == b else -1) for b in "ACGT"} for a in "ACGT"}
        print("Gotoh (open -4, extend -1):", gotoh("ACCCTG", "ATG", dna, -4, -1))
        al = PairwiseAligner(); al.mode = "global"; al.match_score = 2; al.mismatch_score = -1
        al.open_gap_score = -4; al.extend_gap_score = -1
        print("Biopython:", al.score("ACCCTG", "ATG"))
        print(al.align("ACCCTG", "ATG")[0])
        '''),
        md("""
        **Try it.** Set extend = open = –4 (a linear score). Predict the new optimum before running.

        **Common mistakes**
        - Allowing X → Y directly without paying a new opening (we allow it but charge `o`; some implementations forbid it).
        - Using EMBOSS's positive penalties (10, 0.5) with Biopython's negative scores without changing the sign.
        """),
        md("""
        ## 4. Concept 2 — Globins with affine gaps
        We use open –11, extend –1 in Biopython's convention: a gap of g residues scores –11 – (g–1). Careful: NCBI BLAST's "existence 11, extension 1" charges 11 + g, which is open –12, extend –1 in Biopython terms.
        """),
        code('''
        rows = []
        for tag, other in [("HBB", hbb), ("LGB2", lgb2)]:
            for mode in ("global", "local"):
                ours = gotoh(hba, other, B62, -11, -1, local=(mode == "local"))
                rows.append({"pair": "HBA vs " + tag, "mode": mode, "Gotoh (ours)": ours,
                             "Biopython": biopython_score(hba, other, B62, mode, -11, -1)})
        print(pd.DataFrame(rows).to_string(index=False))
        '''),
        md("""
        ## 5. Concept 3 — Reproducing EMBOSS Needle
        EMBOSS Needle (6.6.0, EBLOSUM62, gap open 10, extend 0.5) reported **292.5** for HBA vs HBB and **40.5** for HBA vs LGB2. Needle does not penalise end gaps by default. Our `gotoh` penalises them, so we use Biopython for the free-end-gap version and compare.
        """),
        code(r'''
        import re
        def emboss_score(path):
            return float(re.search(r"# Score: ([\d.]+)", open(path).read()).group(1))

        al = PairwiseAligner(); al.substitution_matrix = B62; al.mode = "global"
        al.open_gap_score = -10; al.extend_gap_score = -0.5; al.end_gap_score = 0
        for tag, other in [("hbb", hbb), ("lgb2", lgb2)]:
            print(f"HBA vs {tag.upper():4s} EMBOSS {emboss_score(DATA_DIR / 'expected' / f'needle_hba_{tag}.txt'):6.1f}"
                  f" | Biopython (free end gaps) {al.score(hba, other):6.1f}"
                  f" | our Gotoh (end gaps charged) {gotoh(hba, other, B62, -10, -0.5):6.1f}")
        '''),
        md("""
        ## 6. How much do gap parameters matter?
        For a close pair the alignment barely changes with the gap scheme; for a twilight-zone pair it can change a lot. Local scores of HBA vs LGB2 across a grid of open/extend values:
        """),
        code('''
        import matplotlib.pyplot as plt
        opens, exts = [-6, -8, -10, -12, -14], [-0.5, -1, -2, -3]
        grid = np.array([[gotoh(hba, lgb2, B62, o, e, local=True) for e in exts] for o in opens])
        fig, ax = plt.subplots(figsize=(5, 3.5))
        im = ax.imshow(grid, cmap="viridis")
        ax.set_xticks(range(len(exts)), [str(e) for e in exts]); ax.set_yticks(range(len(opens)), [str(o) for o in opens])
        ax.set_xlabel("extend"); ax.set_ylabel("open")
        for i in range(len(opens)):
            for j in range(len(exts)):
                ax.text(j, i, f"{grid[i, j]:.0f}", ha="center", va="center", color="w")
        ax.set_title("HBA vs LGB2 local score")
        plt.colorbar(im); plt.tight_layout(); plt.savefig(OUT_DIR / "gap_grid.png", dpi=100); plt.show()
        '''),
        md("""
        Cheaper gaps always give higher raw scores — which is why raw scores from different gap schemes cannot be compared, and why significance (λ, K) must be estimated for each scoring system.

        ## 7. Summary
        - Affine gaps: γ(g) = o + (g–1)e, three DP states, still O(nm).
        - Our Gotoh equals Biopython for global and local modes; Biopython with free end gaps equals EMBOSS Needle.
        - A finite-state machine with states M, X, Y is the same recurrence; giving it probabilities makes it a pair HMM (Lecture 7).

        ## 8. Next
        `U02_C4_Heuristics_and_Linear_Space`, and `U02_P1_Alignment_Algorithms` for practice.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C4
def c4():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C4", "Heuristics and Linear-Space Alignment", 2, "Course", 45, "★★★",
               "Lectures L8–L9, Practical S6 (Part B)", "U02_C2, U02_C3"),
        md("""
        ## 1. What you will learn
        - **Find** FASTA-style k-tuple diagonals and BLAST neighbourhood words, and see how T controls their number [LO2].
        - **Extend** a seed without gaps with an X-drop rule [LO2].
        - **Restrict** DP to a band and see when it fails [LO2].
        - **Align** in linear memory with Hirschberg's algorithm and get exactly the NW score [LO2].
        """),
        md("""
        ## 2. Biological question
        Swiss-Prot holds about 488 000 proteins (186 million residues in the NCBI copy searched in Practical S6). Filling a full DP matrix of HBA (142 aa) against all of it is about 2.6 × 10¹⁰ cells. BLAST and FASTA skip most of that work by looking only near short exact or high-scoring word matches. And a full matrix for two 30 000-residue titins would need 9 × 10⁸ cells of memory; Hirschberg needs two rows.
        """),
        setup("U02_C4", LOAD),
        md("""
        ## 3. Concept 1 — FASTA: k-tuple diagonals
        Index every k-tuple of y; for each k-tuple of x, look up matches and count them per diagonal (j – i). Homologous regions show up as diagonals with many hits.
        """),
        code(src("kmer_diagonals") + '''


import matplotlib.pyplot as plt
for k in (1, 2, 3):
    d = kmer_diagonals(hba, hbb, k)
    best = max(d, key=d.get)
    print(f"ktup = {k}: {sum(d.values()):4d} hits on {len(d):3d} diagonals; best diagonal {best:+d} with {d[best]} hits")
d = kmer_diagonals(hba, hbb, 2)
xs = sorted(d)
plt.figure(figsize=(8, 2.5)); plt.bar(xs, [d[v] for v in xs], width=1.0)
plt.xlabel("diagonal j - i"); plt.ylabel("2-tuple hits"); plt.title("HBA vs HBB, ktup = 2")
plt.tight_layout(); plt.savefig(OUT_DIR / "diagonals.png", dpi=100); plt.show()
'''),
        md("""
        The best diagonal is +5. HBB is five residues longer than HBA, and the extra residues sit near the N-terminus and around the D helix, so over the C-terminal half of the proteins residue i of HBA lies opposite residue i + 5 of HBB. Larger k means fewer random hits but more missed homologies.

        ## 4. Concept 2 — BLAST: neighbourhood words and X-drop
        BLAST lists every word of length 3 that scores at least T against a query word (BLOSUM62). Lower T → more words → more sensitive and slower.
        """),
        code(src("neighbourhood_words") + '''


for T in (11, 13, 15):
    w = neighbourhood_words("PQG", B62, T)
    print(f"T = {T}: {len(w):2d} words, e.g. {w[:6]}")
print("self score of PQG:", sum(B62[c][c] for c in "PQG"))
'''),
        code(src("xdrop_extend") + '''


# Seed: the first exact 3-tuple hit on diagonal +5; extend it to the right
i0 = next(i for i in range(len(hba) - 2) if hba[i:i + 3] == hbb[i + 5:i + 8])
print("seed", hba[i0:i0 + 3], "at HBA", i0 + 1, "/ HBB", i0 + 6)
for X in (2, 5, 10, 20):
    best, length = xdrop_extend(hba, hbb, i0, i0 + 5, B62, X)
    print(f"X = {X:2d}: best ungapped score {best:.0f} over {length} residues")
'''),
        md("""
        **Try it.** Use the word "WGK" (in both HBA and HBB). How many neighbours at T = 11? Tryptophan's large self-score matters.

        **Common mistakes**
        - Thinking BLAST finds only exact word matches (that is blastn's behaviour; blastp uses neighbourhoods).
        - Forgetting that a too-small X-drop stops extension inside a real but noisy region.
        """),
        md("""
        ## 5. Concept 3 — Banded DP
        Compute only cells with |i – j| ≤ w. Time and memory fall to O(w·n). The band must contain the optimal path: it must be at least the length difference |n – m| (5 for HBA/HBB) plus room for internal gaps.
        """),
        code(src("needleman_wunsch", "banded_global") + '''


full = needleman_wunsch(hba, hbb, B62, -8)[0]
for w in (2, 5, 10, 20):
    print(f"band {w:2d}: score {banded_global(hba, hbb, B62, -8, w)}  (full DP {full})")
'''),
        md("""
        With w = 2 the end cell (142, 147) lies outside the band, so no alignment exists (–inf). From w = 5 the band already contains the optimal path here.

        ## 6. Concept 4 — Linear space: Hirschberg
        The score alone needs only two rows (`nw_last_row`). To recover the alignment, split x in the middle, run the forward DP on the first half and the backward DP on the reversed second half, find the column where their sum is maximal (the optimal path crosses the middle row there), and recurse on the two pieces.
        """),
        code(src("nw_last_row", "hirschberg", "alignment_score") + '''


ax, ay = hirschberg(hba, hbb, B62, -8)
print(ax[:70]); print(ay[:70])
print("Hirschberg alignment score:", alignment_score(ax, ay, B62, -8), "| full NW score:", full)
n, m = len(hba), len(hbb)
print(f"cells stored: full DP {(n + 1) * (m + 1)}, two rows {2 * (m + 1)}")
'''),
        md("""
        **Python note.** `x[::-1]` reverses a string; a function that calls itself (`hirschberg` inside `hirschberg`) is recursion, as in C.

        ## 7. Compare with the tool
        In Practical S6 open the BLAST report for HBA (`data/expected/blastp_hba_human_swissprot.xml`, BLASTP 2.18.0+ at NCBI). Its search parameters are word size 3 (default), BLOSUM62, gaps 11/1 and the two-hit method.
        """),
        code('''
        import re
        from Bio.Blast import NCBIXML
        xml_path = DATA_DIR / "expected" / "blastp_hba_human_swissprot.xml"
        with open(xml_path) as fh:
            rec = NCBIXML.read(fh)
        db_letters = int(re.search(r"<Statistics_db-len>(\d+)<", open(xml_path).read()).group(1))
        print(rec.application, rec.version, "| matrix", rec.matrix, "| gaps", rec.gap_penalties)
        print("database:", rec.database, "|", rec.database_sequences, "sequences,", db_letters, "letters")
        print("hits reported:", len(rec.alignments))
        print("DP cells a full Smith-Waterman search would fill:", f"{len(hba) * db_letters:.2e}")
        '''),
        md("""
        ## 8. Summary
        - FASTA: k-tuple hits per diagonal, then rescoring and banded DP on the best diagonals.
        - BLAST: neighbourhood words (T), two hits on one diagonal, X-drop ungapped then gapped extension.
        - Banded DP is exact only if the band contains the optimal path.
        - Hirschberg: same score, O(nm) time, O(n + m) memory.

        ## 9. Next
        `U02_C5_Significance_of_Scores`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C5
def c5():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C5", "Significance of Alignment Scores", 2, "Course", 45, "★★★",
               "Lectures L10–L11, Practicals S6–S7 (Part B)", "U02_C3"),
        md("""
        ## 1. What you will learn
        - **Solve** for the Karlin–Altschul λ of a scoring system and compute bit scores and E-values [LO3].
        - **Recompute** BLAST's bit score and E-value from its own λ, K and database size [LO3, LO7].
        - **Estimate** significance empirically by shuffling and fitting an extreme-value distribution [LO3].
        - **Compare** the result with SSEARCH36's shuffle statistics [LO3, LO7].
        """),
        md("""
        ## 2. Biological question
        HBA vs LGB2 gives a local score of 39 (BLOSUM62, open –11, extend –1); SSEARCH reports 17.4 % identity over 132 residues. Is that evidence of common ancestry or what any two unrelated 150-residue proteins would score? Leghaemoglobin is known to be a globin from its structure, so this is a test of the statistics, not of the biology.
        """),
        setup("U02_C5", LOAD),
        md("""
        ## 3. Concept 1 — λ from the scoring system
        For ungapped local alignment of random sequences, Karlin & Altschul (1990) showed the number of alignments scoring ≥ S is Poisson with mean
        $$E = K\\,m\\,n\\,e^{-\\lambda S},$$
        where λ is the unique positive root of $\\sum_{a,b} q_a q_b e^{\\lambda s(a,b)} = 1$. The bit score is $S' = (\\lambda S - \\ln K)/\\ln 2$, so $E = m n 2^{-S'}$.
        """),
        code(src("background_frequencies", "expected_score", "karlin_lambda", "relative_entropy") + '''


library = read_fasta(DATA_DIR / "sequences" / "course_search_library.fasta")
q = background_frequencies(list(library.values()))
lam = karlin_lambda(B62, q)
print(f"lambda = {lam:.4f} nats per score unit (= {lam / np.log(2):.3f} bits; half-bit scaling would be 0.5)")
print(f"expected score {expected_score(B62, q):.3f} | relative entropy H = {relative_entropy(B62, q, lam):.3f} bits per pair")
'''),
        md("""
        **Python note.** `karlin_lambda` finds a root by **bisection**: halve an interval until the function changes sign inside a tiny width — the same method you may have coded in C.

        **Try it.** Compute λ for BLOSUM50. Is it larger or smaller, and why (think about the scale of the matrix)?
        """),
        md("""
        ## 4. Concept 2 — Reading BLAST's statistics
        Gapped alignments have no exact theory; BLAST uses λ and K estimated by simulation for each matrix and gap pair. The XML report from Practical S6 contains them.
        """),
        code('''
        from Bio.Blast import NCBIXML
        import math
        with open(DATA_DIR / "expected" / "blastp_hba_human_swissprot.xml") as fh:
            rec = NCBIXML.read(fh)
        lam_b, K = rec.ka_params[0], rec.ka_params[1]     # (lambda, K, H) of the gapped search
        print(f"BLAST gapped lambda = {lam_b}, K = {K}, database sequences = {rec.database_sequences}")
        rows = []
        for al in rec.alignments[:3] + rec.alignments[-3:]:
            h = al.hsps[0]
            bits = (lam_b * h.score - math.log(K)) / math.log(2)
            rows.append({"hit": al.accession, "raw S": h.score, "bits (BLAST)": h.bits, "bits (ours)": round(bits, 1),
                         "E (BLAST)": h.expect})
        print(pd.DataFrame(rows).to_string(index=False))
        '''),
        md("""
        Our bit scores match BLAST's to the reported precision. The E-values are another matter: for these hits $m n 2^{-S'}$ with m = 142 and n = 1.86 × 10⁸ gives numbers about 10²⁰ times larger than BLAST's printed E. For weak hits the formula works: in the LGB2 report of Practical S6 (bit scores 30–37) $m n 2^{-S'}$ is within a factor of 3–10 of BLAST's E, the difference being BLAST's shorter *effective* lengths. For very strong hits like these, BLAST's printed E-values come from its own calculation (effective lengths and, by default, composition-based statistics) and we could not reproduce them from the bit scores. Recompute bit scores yourself; take E-values from the program.

        ## 5. Concept 3 — Empirical significance by shuffling
        Shuffle one sequence (same composition, order destroyed), re-align, repeat. The distribution of maximum local scores is approximately Gumbel (extreme value):
        $$P(S \\ge x) = 1 - \\exp(-e^{-\\lambda (x - \\mu)}).$$
        We fit λ and μ by the method of moments. (200 shuffles, about 30 s.)
        """),
        code(src("gotoh", "shuffle_scores", "gumbel_fit_moments", "gumbel_pvalue") + '''


obs = gotoh(hba, lgb2, B62, -11, -1, local=True)
shuf = shuffle_scores(hba, lgb2, lambda a, b: gotoh(a, b, B62, -11, -1, local=True), 200, seed=7)
mean, sd = np.mean(shuf), np.std(shuf, ddof=1)
g_lam, g_mu = gumbel_fit_moments(shuf)
print(f"observed {obs} | shuffled mean {mean:.1f}, sd {sd:.2f} | Z = {(obs - mean) / sd:.2f}")
print(f"Gumbel fit lambda {g_lam:.3f}, mu {g_mu:.2f} -> P(S >= {obs}) = {gumbel_pvalue(obs, g_lam, g_mu):.3f}")
print("shuffles scoring >= observed:", sum(s >= obs for s in shuf), "of", len(shuf))
'''),
        code('''
        import matplotlib.pyplot as plt
        xs = np.linspace(min(shuf) - 2, max(max(shuf), obs) + 5, 200)
        pdf = g_lam * np.exp(-g_lam * (xs - g_mu) - np.exp(-g_lam * (xs - g_mu)))
        plt.figure(figsize=(6, 3))
        plt.hist(shuf, bins=20, density=True, alpha=0.6, label="shuffled LGB2")
        plt.plot(xs, pdf, label="Gumbel fit"); plt.axvline(obs, color="r", label="HBA vs LGB2")
        plt.xlabel("local alignment score"); plt.legend(); plt.tight_layout()
        plt.savefig(OUT_DIR / "shuffle_evd.png", dpi=100); plt.show()
        '''),
        md("""
        P ≈ 0.05 for one comparison: weak evidence. A database search makes hundreds of thousands of comparisons, so a score with P = 0.05 in one comparison would be expected thousands of times by chance. Structure, and the profile methods of Unit 3, are what place leghaemoglobin among the globins.

        **Common mistakes**
        - Using a normal-distribution Z-score for maximum scores: the extreme-value tail is heavier, so Z overstates significance.
        - Shuffling both sequences and both residues and gaps of an alignment; shuffle sequences, then re-align.

        ## 6. Compare with the tool
        SSEARCH36 (FASTA package 36) does the same with 1000 shuffles (`ssearch36 -k 1000`), using its defaults BLOSUM50 and gaps –10/–2, so its scores are on a different scale.
        """),
        code(r'''
        txt = open(DATA_DIR / "expected" / "ssearch36_shuffle_hba_lgb2.txt").read()
        for line in txt.splitlines():
            if "Statistics:" in line or "s-w opt" in line or "Smith-Waterman score" in line:
                print(line.strip())
        '''),
        md("""
        SSEARCH reports E(1) = 0.032 for this single comparison: the same verdict as our 0.049 — suggestive, not convincing.

        ## 7. Summary
        - λ solves Σ q_a q_b e^{λ s_ab} = 1; bit score S' = (λS – ln K)/ln 2; E = K m n e^{–λS} = m n 2^{–S'}.
        - BLAST's bit scores can be recomputed from its λ and K.
        - Shuffling gives an empirical null; fit a Gumbel, not a normal.

        ## 8. Next
        `U02_C6_Deriving_Score_Parameters`; practice in `U02_P2_Scores_and_Significance`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C6
def c6():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U02_C6", "Deriving Score Parameters from Alignment Data", 2, "Course", 40, "★★★",
               "Lecture L12, Practical S8 (Part B)", "U02_C1, U02_C5"),
        md("""
        ## 1. What you will learn
        - **Carry out** the BLOSUM procedure (cluster, count weighted pairs, log-odds) on a real alignment [LO3].
        - **Compare** a family-specific matrix with BLOSUM62 and explain the differences [LO3].
        - **Explain** PAM extrapolation as a matrix power [LO3].
        """),
        md("""
        ## 2. Biological question
        BLOSUM62 was built from ~2000 blocks across many families. What would a matrix built only from globins look like? Globins are mostly α-helical and bind haem through histidines, so we might expect different scores for some pairs. The Pfam PF00042 seed alignment (73 globin domains) is our "blocks" database.
        """),
        setup("U02_C6", LOAD),
        md("""
        ## 3. Concept 1 — The BLOSUM recipe
        Henikoff & Henikoff (1992):
        1. Within each block, cluster sequences that are ≥ L % identical (L = 62 for BLOSUM62); each cluster counts as one sequence.
        2. In every column, count residue pairs between sequences of different clusters, weighted by 1/cluster size.
        3. $q_{ab}$ = pair frequency; $p_a = q_{aa} + \\sum_{b \\ne a} q_{ab}/2$; expected $e_{aa} = p_a^2$, $e_{ab} = 2 p_a p_b$.
        4. $s(a,b) = \\mathrm{round}(2 \\log_2 q_{ab}/e_{ab})$.
        """),
        code(src("blosum_from_alignment") + '''


from Bio import AlignIO
seed = AlignIO.read(DATA_DIR / "alignments" / "pf00042_globin_seed.sto", "stockholm")
rows = [str(r.seq).upper().replace(".", "-") for r in seed]
print(len(rows), "sequences,", len(rows[0]), "columns")
glob62, q_pairs, p_single = blosum_from_alignment(rows, cluster_identity=0.62)
aa = "ARNDCQEGHILKMFPSTWYV"
G = pd.DataFrame([[glob62[a][b] for b in aa] for a in aa], index=list(aa), columns=list(aa))
print(G.fillna("."))
'''),
        md("""
        **Python note.** `None` marks pairs never observed in the seed (no score can be estimated); `fillna(".")` prints them as dots.

        ## 4. Concept 2 — Compare with BLOSUM62
        """),
        code('''
        import matplotlib.pyplot as plt
        xs, ys, labels = [], [], []
        for i, a in enumerate(aa):
            for b in aa[i:]:
                if glob62[a][b] is not None:
                    xs.append(B62[a][b]); ys.append(glob62[a][b]); labels.append(a + b)
        r = np.corrcoef(xs, ys)[0, 1]
        print(f"{len(xs)} pairs scored; correlation with BLOSUM62 = {r:.2f}")
        diff = sorted(zip(labels, xs, ys), key=lambda t: abs(t[2] - t[1]), reverse=True)[:8]
        print("largest differences (pair, BLOSUM62, globin):", diff)
        jit = np.random.default_rng(0).uniform(-0.2, 0.2, len(xs))
        plt.figure(figsize=(4.5, 4)); plt.scatter(np.array(xs) + jit, ys, s=10)
        plt.plot([-5, 12], [-5, 12], "k--", lw=0.6)
        plt.xlabel("BLOSUM62"); plt.ylabel("globin-only matrix"); plt.tight_layout()
        plt.savefig(OUT_DIR / "globin_vs_blosum62.png", dpi=100); plt.show()
        '''),
        md("""
        The globin matrix agrees broadly with BLOSUM62 (r ≈ 0.84) but is noisy: 73 sequences of ~140 columns are far fewer pairs than Henikoff's 2000 blocks, and rare residues (W, C) are estimated from a handful of pairs. This is the case for general matrices, and for profile methods (Unit 3) that use family-specific information *per column* rather than per matrix.

        **Try it.** Rebuild with `cluster_identity=0.80` and `0.45`. Which threshold gives a matrix for closer relatives, and how do the diagonal scores change?

        ## 5. Concept 3 — PAM as a matrix power
        Dayhoff's PAM1 is a mutation-probability matrix for 1 % expected change. Longer distances are matrix powers: PAM-n = (PAM1)ⁿ. With a 4-letter toy PAM1 (each base stays with probability 0.99), the expected identity after n steps:
        """),
        code(src("pam_power") + '''


P1 = np.full((4, 4), 0.01 / 3); np.fill_diagonal(P1, 0.99)
for n in (1, 50, 100, 250, 1000):
    print(f"PAM{n:<5d} expected identity {np.trace(pam_power(P1, n)) / 4:.3f}")
'''),
        md("""
        At PAM250 only about 28 % of positions are expected to be identical in this toy (about 20 % for proteins with Dayhoff's matrix) although 250 changes per 100 sites have occurred — multiple hits at the same site. The same effect motivates distance corrections in Unit 4.

        ## 6. Compare with the tool
        In Practical S8 you load the same Pfam seed into Jalview and look at the columns behind the largest differences.

        ## 7. Summary
        - BLOSUM: cluster at L %, weighted pair counts, s = round(2 log₂ q/e).
        - Family-specific matrices are noisy unless there is a lot of data.
        - PAM-n is the n-th power of PAM1; identity decays toward the background.

        ## 8. Next
        `U02_P2_Scores_and_Significance`, `U02_Q2_Scores_and_Significance`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- P1
def practice1():
    intro = [code(r'''
from Bio.Align import PairwiseAligner, substitution_matrices
import numpy as np
B62 = substitution_matrices.load("BLOSUM62")
B50 = substitution_matrices.load("BLOSUM50")

def read_fasta(path):
    seqs, name = {}, None
    for line in open(path):
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split()[0]; seqs[name] = []
        elif name:
            seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}

globins = read_fasta(DATA_DIR / "sequences" / "globins_durbin6.fasta")
names = list(globins)
hba, hbb, lgb2 = globins[names[0]], globins[names[1]], globins[names[4]]

def bp(x, y, matrix, mode, o, e, end_gap=None):
    """Biopython reference score used by the checks."""
    al = PairwiseAligner(); al.substitution_matrix = matrix; al.mode = mode
    al.open_gap_score = o; al.extend_gap_score = e
    if end_gap is not None:
        al.end_gap_score = end_gap
    return al.score(x, y)
''')]
    ex = [
        Exercise("Ex 2.1", "★☆☆", "Fill one cell by hand",
                 "Every DP algorithm is built from one cell update.",
                 "Durbin's example, BLOSUM50, gap –8. Given F(0,0)=0, F(0,1)=–8, F(1,0)=–8, compute `f11` = F(1,1) for x₁ = H, y₁ = P.",
                 "a number; s(H,P) = –2 in BLOSUM50.",
                 "s = B50['H']['P']\nf11 = ...",
                 "s = B50['H']['P']\nf11 = max(0 + s, -8 - 8, -8 - 8)",
                 """assert f11 == max(B50["H"]["P"], -16), "F(1,1) = max(F(0,0)+s, F(0,1)+d, F(1,0)+d)"
                 print("Ex 2.1 passed")"""),
        Exercise("Ex 2.2", "★★☆", "Complete Needleman–Wunsch",
                 "Global alignment asks whether HBA and HBB are related end to end.",
                 "Complete the recurrence line in `my_nw` (score only).",
                 "my_nw(hba, hbb, B62, -8) equals Biopython's global score (264).",
                 """def my_nw(x, y, matrix, gap):
                     n, m = len(x), len(y)
                     F = np.zeros((n + 1, m + 1))
                     for i in range(1, n + 1):
                         F[i, 0] = i * gap
                     for j in range(1, m + 1):
                         F[0, j] = j * gap
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             F[i, j] = ...   # max of diagonal + s(x_i, y_j), up + gap, left + gap
                     return F[n, m]""",
                 """def my_nw(x, y, matrix, gap):
                     n, m = len(x), len(y)
                     F = np.zeros((n + 1, m + 1))
                     for i in range(1, n + 1):
                         F[i, 0] = i * gap
                     for j in range(1, m + 1):
                         F[0, j] = j * gap
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             F[i, j] = max(F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                                           F[i - 1, j] + gap, F[i, j - 1] + gap)
                     return F[n, m]""",
                 """for a, b in [("HEAGAWGHEE", "PAWHEAE"), (hba, hbb), (hba, lgb2)]:
                     assert my_nw(a, b, B62, -8) == bp(a, b, B62, "global", -8, -8), f"wrong global score for {a[:8]}..."
                 print("Ex 2.2 passed")"""),
        Exercise("Ex 2.3", "★★☆", "From global to local",
                 "Local alignment finds a shared region between HBA and leghaemoglobin.",
                 "Copy your NW into `my_sw`: set the first row/column to 0, add 0 to the max, and return the largest cell.",
                 "my_sw(hba, lgb2, B62, -8) equals Biopython's local score (32).",
                 """def my_sw(x, y, matrix, gap):
                     n, m = len(x), len(y)
                     F = np.zeros((n + 1, m + 1))
                     best = 0.0
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             F[i, j] = ...
                             best = ...
                     return best""",
                 """def my_sw(x, y, matrix, gap):
                     n, m = len(x), len(y)
                     F = np.zeros((n + 1, m + 1))
                     best = 0.0
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             F[i, j] = max(0.0, F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                                           F[i - 1, j] + gap, F[i, j - 1] + gap)
                             best = max(best, F[i, j])
                     return best""",
                 """for a, b in [("HEAGAWGHEE", "PAWHEAE"), (hba, lgb2)]:
                     assert my_sw(a, b, B62, -8) == bp(a, b, B62, "local", -8, -8), "wrong local score"
                 print("Ex 2.3 passed")"""),
        Exercise("Ex 2.4", "★★★", "The gap-in-x state of Gotoh",
                 "One long deletion (HBA lacks the D helix of HBB) should cost one opening.",
                 "Complete the two lines for X (gap in y, x_i consumed) and Y (gap in x) in `my_gotoh` (global).",
                 "equals Biopython for open –11, extend –1.",
                 """NEG = float("-inf")
                 def my_gotoh(x, y, matrix, o, e):
                     n, m = len(x), len(y)
                     M = np.full((n + 1, m + 1), NEG); X = np.full((n + 1, m + 1), NEG); Y = np.full((n + 1, m + 1), NEG)
                     M[0, 0] = 0.0
                     for i in range(1, n + 1):
                         X[i, 0] = o + (i - 1) * e
                     for j in range(1, m + 1):
                         Y[0, j] = o + (j - 1) * e
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             M[i, j] = matrix[x[i - 1]][y[j - 1]] + max(M[i - 1, j - 1], X[i - 1, j - 1], Y[i - 1, j - 1])
                             X[i, j] = ...   # from M, X or Y in row i-1, same column: open costs o, extend costs e
                             Y[i, j] = ...   # from M, Y or X in column j-1, same row
                     return max(M[n, m], X[n, m], Y[n, m])""",
                 """NEG = float("-inf")
                 def my_gotoh(x, y, matrix, o, e):
                     n, m = len(x), len(y)
                     M = np.full((n + 1, m + 1), NEG); X = np.full((n + 1, m + 1), NEG); Y = np.full((n + 1, m + 1), NEG)
                     M[0, 0] = 0.0
                     for i in range(1, n + 1):
                         X[i, 0] = o + (i - 1) * e
                     for j in range(1, m + 1):
                         Y[0, j] = o + (j - 1) * e
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             M[i, j] = matrix[x[i - 1]][y[j - 1]] + max(M[i - 1, j - 1], X[i - 1, j - 1], Y[i - 1, j - 1])
                             X[i, j] = max(M[i - 1, j] + o, X[i - 1, j] + e, Y[i - 1, j] + o)
                             Y[i, j] = max(M[i, j - 1] + o, Y[i, j - 1] + e, X[i, j - 1] + o)
                     return max(M[n, m], X[n, m], Y[n, m])""",
                 """for a, b in [("ACCCTGA", "ATGA"), (hba, hbb)]:
                     mat = B62
                     if set(a) <= set("ACGT"):
                         mat = {p: {q: (2 if p == q else -1) for q in "ACGT"} for p in "ACGT"}
                         al = PairwiseAligner(); al.mode = "global"; al.match_score = 2; al.mismatch_score = -1
                         al.open_gap_score = -4; al.extend_gap_score = -1
                         assert my_gotoh(a, b, mat, -4, -1) == al.score(a, b), "wrong affine score on the DNA example"
                     else:
                         assert my_gotoh(a, b, mat, -11, -1) == bp(a, b, mat, "global", -11, -1), "wrong affine score on HBA/HBB"
                 print("Ex 2.4 passed")"""),
        Exercise("Ex 2.5", "★★☆", "How wide must the band be?",
                 "Banded DP is used by FASTA around its best diagonal.",
                 "HBA has 142 and HBB 147 residues. Store in `w_min` the smallest band width w for which a banded global alignment can reach the end cell at all.",
                 "an integer.",
                 "w_min = ...",
                 "w_min = abs(len(hba) - len(hbb))",
                 """assert w_min == abs(len(hba) - len(hbb)), "the end cell (n, m) lies on diagonal m - n"
                 print("Ex 2.5 passed")"""),
        Exercise("Ex 2.6", "★★★", "Hirschberg's split column",
                 "Linear-space alignment recurses after finding where the optimal path crosses the middle row.",
                 "Using the provided `last_row`, compute `split`, the column j (0..len(y)) where the optimal NW path of x = hba[:40], y = hbb[:45] crosses row mid = 20: maximise forward[j] + backward[len(y) - j].",
                 "an integer; forward[split] + backward[len(y)-split] equals the full NW score.",
                 """def last_row(x, y, matrix, gap):
                     prev = [j * gap for j in range(len(y) + 1)]
                     for i in range(1, len(x) + 1):
                         cur = [i * gap] + [0.0] * len(y)
                         for j in range(1, len(y) + 1):
                             cur[j] = max(prev[j - 1] + matrix[x[i - 1]][y[j - 1]], prev[j] + gap, cur[j - 1] + gap)
                         prev = cur
                     return prev
                 x, y = hba[:40], hbb[:45]
                 mid = len(x) // 2
                 forward = last_row(x[:mid], y, B62, -8)
                 backward = last_row(x[mid:][::-1], y[::-1], B62, -8)
                 totals = ...
                 split = ...""",
                 """def last_row(x, y, matrix, gap):
                     prev = [j * gap for j in range(len(y) + 1)]
                     for i in range(1, len(x) + 1):
                         cur = [i * gap] + [0.0] * len(y)
                         for j in range(1, len(y) + 1):
                             cur[j] = max(prev[j - 1] + matrix[x[i - 1]][y[j - 1]], prev[j] + gap, cur[j - 1] + gap)
                         prev = cur
                     return prev
                 x, y = hba[:40], hbb[:45]
                 mid = len(x) // 2
                 forward = last_row(x[:mid], y, B62, -8)
                 backward = last_row(x[mid:][::-1], y[::-1], B62, -8)
                 totals = [forward[j] + backward[len(y) - j] for j in range(len(y) + 1)]
                 split = totals.index(max(totals))""",
                 """assert 0 <= split <= len(y), "split is a column index"
                 assert forward[split] + backward[len(y) - split] == bp(x, y, B62, "global", -8, -8), "the sum at the split must equal the NW score"
                 print("Ex 2.6 passed")"""),
    ]
    refl = """
    1. HBA vs HBB gives the same global and local score with a linear gap of –8, but HBA vs LGB2 does not. What does that tell you about where the two alignments differ?
    2. Why can a banded alignment never score higher than the full DP?
    3. Hirschberg does about twice the arithmetic of the full DP. When is that a good trade?
    """
    return build_practice("U02_P1", "Alignment Algorithms", 2, "Lectures L5–L9, Practicals S5–S6",
                          "U02_C2, U02_C3, U02_C4", intro, ex, refl)


# --------------------------------------------------------------------------------------------- P2
def practice2():
    intro = [code(r'''
from Bio.Align import substitution_matrices
import numpy as np, math, random
B62 = substitution_matrices.load("BLOSUM62")
''')]
    ex = [
        Exercise("Ex 2.7", "★☆☆", "λ for a simple DNA scoring system",
                 "blastn-like scoring: match +1, mismatch –1, uniform base frequencies.",
                 "Solve Σ q_a q_b e^{λ s} = 1 by hand: 1/4·e^{λ} + 3/4·e^{–λ} = 1. Store λ in `lam`.",
                 "λ = ln 3 ≈ 1.0986.",
                 "lam = ...",
                 "lam = math.log(3)",
                 """assert abs(0.25 * math.exp(lam) + 0.75 * math.exp(-lam) - 1) < 1e-9 and lam > 0, "lam must solve the equation and be positive"
                 print("Ex 2.7 passed")"""),
        Exercise("Ex 2.8", "★★☆", "Bit score from a raw score",
                 "BLAST's HBA self-hit in S6 has raw score 733 with gapped λ = 0.267, K = 0.041.",
                 "Compute the bit score `bits` = (λS – ln K)/ln 2.",
                 "about 287 (BLAST printed 287.0).",
                 "S, lam, K = 733, 0.267, 0.041\nbits = ...",
                 "S, lam, K = 733, 0.267, 0.041\nbits = (lam * S - math.log(K)) / math.log(2)",
                 """assert abs(bits - 287.0) < 0.5, "use (lambda*S - ln K) / ln 2"
                 print("Ex 2.8 passed")"""),
        Exercise("Ex 2.9", "★★☆", "E-value and database growth",
                 "Swiss-Prot grows every release; the same alignment becomes less significant.",
                 "For a 142-residue query, a database of 1.86e8 residues and a bit score of 40, compute `E1` = m n 2^{–S'}. Then `E2` for a database twice as large.",
                 "E2 = 2 × E1.",
                 "m, n, bits = 142, 1.86e8, 40\nE1 = ...\nE2 = ...",
                 "m, n, bits = 142, 1.86e8, 40\nE1 = m * n * 2 ** (-bits)\nE2 = m * 2 * n * 2 ** (-bits)",
                 """assert abs(E1 - 142 * 1.86e8 * 2 ** -40) < 1e-12 and abs(E2 / E1 - 2) < 1e-9, "E = m n 2^-S'"
                 print(f"E1 = {E1:.3g}, E2 = {E2:.3g}")
                 print("Ex 2.9 passed")"""),
        Exercise("Ex 2.10", "★★☆", "P-value from an E-value",
                 "BLAST reports E; for small E the P-value is almost the same number.",
                 "Compute `P` = 1 – e^{–E} for E = 0.5 and `P_small` for E = 0.001.",
                 "P ≈ 0.39; P_small ≈ 0.001.",
                 "P = ...\nP_small = ...",
                 "P = 1 - math.exp(-0.5)\nP_small = 1 - math.exp(-0.001)",
                 """assert abs(P - (1 - math.exp(-0.5))) < 1e-12 and abs(P_small - 0.001) < 1e-6, "P = 1 - exp(-E)"
                 print("Ex 2.10 passed")"""),
        Exercise("Ex 2.11", "★★☆", "A BLOSUM entry by hand",
                 "Henikoff's log-odds: s = round(2 log₂ (q_ab / e_ab)).",
                 "In a block, the I–L pair frequency is q_IL = 0.0120; p_I = 0.068, p_L = 0.099. Compute `s_IL` (remember e_ab = 2 p_a p_b for a ≠ b).",
                 "an integer.",
                 "q_IL, pI, pL = 0.0120, 0.068, 0.099\ns_IL = ...",
                 "q_IL, pI, pL = 0.0120, 0.068, 0.099\ns_IL = round(2 * math.log2(q_IL / (2 * pI * pL)))",
                 """assert s_IL == round(2 * math.log2(0.0120 / (2 * 0.068 * 0.099))), "use 2 p_I p_L as the expected frequency"
                 print("Ex 2.11 passed")"""),
        Exercise("Ex 2.12", "★★★", "Shuffle test for HBA vs HBB",
                 "HBA and HBB are obviously related; the shuffle test should say so loudly.",
                 "Using the provided ungapped scorer (faster than DP), score HBA's first 60 residues against HBB's first 60 at offset 0, then against 300 shuffles of the HBB fragment. Store the Z-score in `z`.",
                 "z far above 3.",
                 """def ungapped_best(x, y, matrix):
                     best = 0
                     for d in range(-len(x) + 1, len(y)):
                         s = 0
                         for i in range(len(x)):
                             j = i + d
                             if 0 <= j < len(y):
                                 s = max(0, s + matrix[x[i]][y[j]]); best = max(best, s)
                     return best
                 from Bio import SeqIO
                 recs = list(SeqIO.parse(DATA_DIR / "sequences" / "globins_durbin6.fasta", "fasta"))
                 a, b = str(recs[0].seq)[:60], str(recs[1].seq)[:60]
                 obs = ungapped_best(a, b, B62)
                 rng = random.Random(1)
                 null = []
                 for _ in range(300):
                     letters = list(b); rng.shuffle(letters)
                     null.append(...)
                 z = ...""",
                 """def ungapped_best(x, y, matrix):
                     best = 0
                     for d in range(-len(x) + 1, len(y)):
                         s = 0
                         for i in range(len(x)):
                             j = i + d
                             if 0 <= j < len(y):
                                 s = max(0, s + matrix[x[i]][y[j]]); best = max(best, s)
                     return best
                 from Bio import SeqIO
                 recs = list(SeqIO.parse(DATA_DIR / "sequences" / "globins_durbin6.fasta", "fasta"))
                 a, b = str(recs[0].seq)[:60], str(recs[1].seq)[:60]
                 obs = ungapped_best(a, b, B62)
                 rng = random.Random(1)
                 null = []
                 for _ in range(300):
                     letters = list(b); rng.shuffle(letters)
                     null.append(ungapped_best(a, "".join(letters), B62))
                 z = (obs - np.mean(null)) / np.std(null, ddof=1)""",
                 """assert len(null) == 300, "300 shuffled scores expected"
                 assert z > 3, "HBA and HBB fragments should be far above the shuffled scores"
                 print(f"observed {obs}, Z = {z:.1f}")
                 print("Ex 2.12 passed")"""),
    ]
    refl = """
    1. Why is the Gumbel (extreme-value) distribution, not the normal, the right null model for maximum local scores?
    2. Your E-value doubled when the database doubled (Ex 2.9). What happens to the bit score?
    3. A family-specific matrix built from 73 globins was noisy. Name two ways BLOSUM avoided that noise.
    """
    return build_practice("U02_P2", "Scores and Significance", 2, "Lectures L4, L10–L12, Practicals S6–S8",
                          "U02_C1, U02_C5, U02_C6", intro, ex, refl)


# --------------------------------------------------------------------------------------------- Q1, Q2
def quiz1():
    Q = [
        Question("q1", "In Smith–Waterman, where does the traceback start?<br>(a) at cell (n, m) (b) at cell (0, 0) (c) at the highest-scoring cell anywhere in the matrix (d) at the highest cell of the last row",
                 "c", "U02_C2 §4", "LO2"),
        Question("q2", "Which change turns global alignment into overlap (ends-free) alignment?<br>(a) first row/column set to 0 and the answer taken as the best cell of the last row or column (b) adding 0 to the max (c) using affine gaps (d) restricting to a band",
                 "a", "U02_C2 §5", "LO2"),
        Question("q3", "With affine gaps, a gap of length 4 with open –11 and extend –1 (Biopython convention) scores<br>(a) –44 (b) –15 (c) –12 (d) –14",
                 "d", "U02_C3 §3", "LO2"),
        Question("q4", "Hirschberg's algorithm reduces<br>(a) time from O(nm) to O(n+m) (b) memory from O(nm) to O(n+m) at about twice the arithmetic (c) both time and memory (d) neither; it only speeds up traceback",
                 "b", "U02_C4 §6", "LO2"),
        Question("q5", "Lowering BLAST's neighbourhood threshold T<br>(a) produces more seed words, more sensitivity and slower searches (b) produces fewer words (c) changes the E-value formula (d) has no effect for proteins",
                 "a", "U02_C4 §4", "LO2"),
        Question("q6", "A banded global alignment of sequences of length 142 and 147 with band width 3 returns<br>(a) the same score as full DP (b) a lower score (c) –infinity: the end cell lies outside the band (d) an error in Biopython",
                 "c", "U02_C4 §5", "LO2"),
        Question("q7", "The table below is the start of a Needleman–Wunsch matrix (BLOSUM50, gap –8) for x = HEAGAWGHEE (rows) and y = PAWHEAE (columns). What is the value of cell F(1,1)?",
                 -2, "U02_C2 §3", "LO2", section="B",
                 shown_code='print("      -    P    A\\n -    0   -8  -16\\n H   -8    ?   ..")\nprint("s(H,P) = -2 in BLOSUM50")',
                 student_answer='f11 = ...\ncheck("q7", f11 if f11 is not ... else "")     # LO2',
                 key_answer='f11 = max(0 - 2, -8 - 8, -8 - 8)\ncheck("q7", f11)     # LO2'),
        Question("q8", "EMBOSS Needle printed the line below. With gap open 10 and extend 0.5 and free end gaps, which tool setting must you change in Biopython to get the same 292.5? Answer `end_gap_score` or `mode`.",
                 "end_gap_score", "U02_C3 §5", "LO7", section="B",
                 shown_code='print("# Score: 292.5   (needle, EBLOSUM62, -gapopen 10 -gapextend 0.5)")'),
        Question("q9", "Compute the Needleman–Wunsch score of x = 'ACGT' and y = 'AGT' with match +1, mismatch –1, linear gap –2.",
                 1.0, "U02_C2 §3", "LO2", section="C",
                 student_answer='score = ...\ncheck("q9", float(score) if score is not ... else "")     # LO2',
                 key_answer='from Bio.Align import PairwiseAligner\nal = PairwiseAligner(); al.mode = "global"; al.match_score = 1; al.mismatch_score = -1; al.gap_score = -2\nscore = al.score("ACGT", "AGT")\ncheck("q9", float(score))     # LO2'),
        Question("q10", "How many DP cells (including row 0 and column 0) does a full NW matrix of HBA (142) vs HBB (147) have?",
                 21164, "U02_C4 §6", "LO2", section="C",
                 student_answer='cells = ...\ncheck("q10", cells if cells is not ... else "")     # LO2',
                 key_answer='cells = (142 + 1) * (147 + 1)\ncheck("q10", cells)     # LO2'),
    ]
    return build_quiz("U02_Q1", "Alignment Algorithms", 2, "Lectures L5–L9", "U02_C2–C4, U02_P1", Q)


def quiz2():
    Q = [
        Question("q1", "BLOSUM62 scores are expressed in<br>(a) bits (b) half-bits (c) third-bits (d) percent identity",
                 "b", "U02_C1 §3", "LO3"),
        Question("q2", "Why must the expected score Σ q_a q_b s(a,b) be negative for local alignment?<br>(a) otherwise λ is negative (b) otherwise BLAST cannot build words (c) otherwise the matrix is not symmetric (d) otherwise random sequences give long high-scoring local alignments that behave like global ones",
                 "d", "U02_C1 §4", "LO3"),
        Question("q3", "If the database doubles in size, a hit's bit score<br>(a) stays the same while its E-value doubles (b) halves (c) doubles (d) stays the same and so does its E-value",
                 "a", "U02_C5 §3", "LO3"),
        Question("q4", "Which matrix is designed for the most distant relationships?<br>(a) BLOSUM80 (b) PAM30 (c) BLOSUM45 (d) BLOSUM62",
                 "c", "U02_C6 §3", "LO3"),
        Question("q5", "In the BLOSUM procedure, sequences above the clustering threshold are<br>(a) removed (b) counted as one sequence by weighting (c) aligned again (d) used to compute gap penalties",
                 "b", "U02_C6 §3", "LO3"),
        Question("q6", "PAM250 is obtained from PAM1 by<br>(a) multiplying scores by 250 (b) clustering at 250 % (c) raising the PAM1 probability matrix to the 250th power (d) counting 250 alignments",
                 "c", "U02_C6 §5", "LO3"),
        Question("q7", "A BLAST report shows the line below. Using BLAST's λ and K, what bit score corresponds to raw score 100? One decimal place.",
                 43.1, "U02_C5 §4", "LO3", section="B",
                 shown_code='print("Gapped  Lambda 0.267   K 0.041   (BLOSUM62, gaps 11/1)")',
                 student_answer='import math\nbits = ...\ncheck("q7", round(bits, 1) if bits is not ... else "")     # LO3',
                 key_answer='import math\nbits = (0.267 * 100 - math.log(0.041)) / math.log(2)\ncheck("q7", round(bits, 1))     # LO3'),
        Question("q8", "SSEARCH36 printed the line below for HBA vs LGB2. Is this alignment significant at E < 0.01? Answer yes or no.",
                 "no", "U02_C5 §6", "LO3", section="B",
                 shown_code='print(" s-w opt:  56  Z-score: 72.3  bits: 19.4 E(1): 0.032")'),
        Question("q9", "For match +1 / mismatch –1 and uniform DNA, λ = ln 3. Give λ to 3 decimals.",
                 1.099, "U02_P2 Ex 2.7", "LO3", section="C",
                 student_answer='lam = ...\ncheck("q9", round(lam, 3) if lam is not ... else "")     # LO3',
                 key_answer='import math\nlam = math.log(3)\ncheck("q9", round(lam, 3))     # LO3'),
        Question("q10", "E-value for bit score 50, query length 150, database 2e8 residues (E = m n 2^–S'). Give it in scientific notation with 2 significant figures, as a string like '1.2e-05'.",
                 "2.7e-05", "U02_C5 §3", "LO3", section="C",
                 student_answer='E = ...\ncheck("q10", f"{E:.1e}" if E is not ... else "")     # LO3',
                 key_answer='E = 150 * 2e8 * 2 ** -50\ncheck("q10", f"{E:.1e}")     # LO3'),
    ]
    return build_quiz("U02_Q2", "Scores and Significance", 2, "Lectures L4, L10–L12", "U02_C1, U02_C5, U02_C6, U02_P2", Q)


def generate():
    UDIR.mkdir(parents=True, exist_ok=True)
    for name, fn in (("U02_C1_Scoring_Model_and_Log_Odds", c1), ("U02_C2_Global_Local_and_Overlap_DP", c2),
                     ("U02_C3_Affine_Gaps_Gotoh", c3), ("U02_C4_Heuristics_and_Linear_Space", c4),
                     ("U02_C5_Significance_of_Scores", c5), ("U02_C6_Deriving_Score_Parameters", c6)):
        save(fn(), UDIR / f"{name}.ipynb", clear=True)
    for stem, fn in (("U02_P1_Alignment_Algorithms", practice1), ("U02_P2_Scores_and_Significance", practice2)):
        s, k = fn()
        save(s, UDIR / f"{stem}.ipynb", clear=True)
        save(k, UDIR / "solutions" / f"{stem}_Solutions.ipynb", clear=True)
    for stem, fn in (("U02_Q1_Alignment_Algorithms", quiz1), ("U02_Q2_Scores_and_Significance", quiz2)):
        s, k = fn()
        save(s, UDIR / f"{stem}.ipynb", clear=True)
        save(k, UDIR / "solutions" / f"{stem}_Key.ipynb", clear=True)
