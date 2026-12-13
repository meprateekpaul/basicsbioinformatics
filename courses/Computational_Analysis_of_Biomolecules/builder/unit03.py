"""unit03.py - Unit 3 notebooks: multiple alignment, hidden Markov models, profile HMMs."""

import nbformat as nbf

from .common import (NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice, build_quiz, code, header, md,
                     save, setup, src)

UNIT = 3
UDIR = NOTEBOOKS_DIR / UNITS[UNIT][0]

LOAD = '''
import math
import random
from itertools import product
import numpy as np
import pandas as pd
from Bio import AlignIO
from Bio.Align import substitution_matrices

NEG = float("-inf")
B62 = substitution_matrices.load("BLOSUM62")

def read_fasta(path):
    """Return a dict {name: sequence} from a FASTA file (name = last part of the UniProt ID)."""
    seqs, name = {}, None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:].split()[0].split("|")[-1]; seqs[name] = []
            elif name is not None and line:
                seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}
'''

CASINO = '''
# Durbin's occasionally dishonest casino (section 3.2)
states = ("F", "L")
fair = {str(i): 1 / 6 for i in range(1, 7)}
loaded = {**{str(i): 0.1 for i in range(1, 6)}, "6": 0.5}
start = {"F": 0.5, "L": 0.5}
trans = {"F": {"F": 0.95, "L": 0.05}, "L": {"F": 0.1, "L": 0.9}}
emit = {"F": fair, "L": loaded}

def simulate(n, seed):
    """Generate n rolls and the true die used for each."""
    rng = random.Random(seed)
    st, rolls, path = "F", [], []
    for _ in range(n):
        rolls.append(rng.choices(list(emit[st]), weights=list(emit[st].values()))[0]); path.append(st)
        st = rng.choices(["F", "L"], weights=[trans[st]["F"], trans[st]["L"]])[0]
    return "".join(rolls), "".join(path)
'''


# --------------------------------------------------------------------------------------------- C1
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U03_C1", "Scoring Multiple Alignments and Multidimensional DP", 3, "Course", 40, "★★☆",
               "Lectures L13–L14, Practical S9 (Part B)", "U02_C2"),
        md("""
        ## 1. What you will learn
        - **Score** a multiple alignment by sum of pairs (SP) and by column entropy [LO4].
        - **Compare** the alignments that Clustal Omega, ClustalW2 and MUSCLE produced for the nine human globins [LO4, LO7].
        - **Align** three sequences exactly with three-dimensional DP and see why this does not scale [LO4].
        """),
        md("""
        ## 2. Biological question
        Humans have nine globin genes: α, β, δ, γ, ε, ζ (haemoglobins), myoglobin, neuroglobin and cytoglobin. A multiple alignment puts the residues that descend from the same ancestral position in one column. Which columns are conserved, and do different programs agree on the rest?
        """),
        setup("U03_C1", LOAD),
        md("""
        ## 3. Concept 1 — Sum-of-pairs score
        SP adds the pairwise score of every pair of rows in every column (Durbin §6.3). With N rows, each column contributes N(N–1)/2 pair scores. We use BLOSUM62, gap –8 per residue–gap pair, and 0 for gap–gap.
        """),
        code(src("sum_of_pairs") + '''


aln_files = {"Clustal Omega 1.2.4": ("clustalo_human_globins.aln", "clustal"),
             "ClustalW 2.1": ("clustalw2_human_globins.aln", "clustal"),
             "MUSCLE 5": ("muscle_human_globins.afa", "fasta")}
alignments = {}
for tool, (fn, fmt) in aln_files.items():
    aln = AlignIO.read(DATA_DIR / "expected" / fn, fmt)
    rows = {r.id.split("|")[-1]: str(r.seq) for r in aln}
    alignments[tool] = rows
    print(f"{tool:20s} {aln.get_alignment_length():4d} columns  SP = {sum_of_pairs(list(rows.values()), B62, -8):7.0f}")
'''),
        md("""
        The three programs produce different alignments with different SP scores. None of them maximises this SP score directly: Clustal Omega aligns profile HMMs, MUSCLE uses its own objective, and ClustalW uses position-specific gap penalties. SP is one yardstick, not the truth.

        **Try it.** Print the first 60 columns of each alignment (`for n, r in rows.items(): print(f"{n:10s}", r[:60])`). Where do the tools disagree?

        ## 4. Concept 2 — Column entropy
        A conserved column has low entropy, $H = -\\sum_a p_a \\log_2 p_a$ (gaps ignored). The distal histidine (E7) and proximal histidine (F8) that hold the haem should be among the conserved columns.
        """),
        code(src("column_entropy") + '''


import matplotlib.pyplot as plt
rows = alignments["Clustal Omega 1.2.4"]
names = list(rows)
L = len(rows[names[0]])
H = [column_entropy([rows[n][c] for n in names]) for c in range(L)]
gapfrac = [sum(rows[n][c] == "-" for n in names) / len(names) for c in range(L)]
fully = [c for c in range(L) if H[c] == 0 and gapfrac[c] == 0]
print("columns identical in all nine globins:", len(fully))
print("residues there:", "".join(rows[names[0]][c] for c in fully))
fig, ax = plt.subplots(figsize=(10, 2.5))
ax.bar(range(L), H, width=1.0, color=["tab:red" if c in fully else "tab:blue" for c in range(L)])
ax.set_xlabel("alignment column (Clustal Omega)"); ax.set_ylabel("entropy (bits)")
plt.tight_layout(); plt.savefig(OUT_DIR / "column_entropy.png", dpi=100); plt.show()
'''),
        md("""
        **Python note.** `[rows[n][c] for n in names]` is one column of the alignment; a list of strings is the simplest MSA data structure.

        **Common mistakes**
        - Counting gaps as a 21st residue in entropy, which makes gap-rich columns look variable rather than unaligned.
        - Treating SP as a probability model: it over-counts information from closely related sequences (the five haemoglobins dominate the pairs).

        ## 5. Concept 3 — Exact alignment of three sequences
        DP generalises to N sequences: a cell for every combination of positions, and $2^N - 1$ moves into each cell (Durbin §6.4). For three sequences that is a cube and 7 moves.
        """),
        code(src("msa3_dp") + '''


score, rows3 = msa3_dp("HEAGAW", "PAWHEA", "HEAWGH", B62, -8)
print("optimal SP score:", score)
for r in rows3:
    print(r)
'''),
        code('''
        L = 150
        for N in (2, 3, 4, 5, 9):
            cells = (L + 1) ** N
            print(f"N = {N}: {cells:.2e} cells, {2 ** N - 1} moves each")
        '''),
        md("""
        For nine globins of length 150 the full hyper-lattice has about 4 × 10¹⁹ cells. Carrillo–Lipman bounds (used by the program MSA) prune this, but in practice anything beyond a handful of sequences needs a heuristic: progressive alignment (next notebook).

        ## 6. Summary
        - SP score = sum over columns and row pairs; easy to compute, biased by redundant sequences.
        - Entropy marks conserved columns.
        - Exact N-sequence DP costs O(L^N 2^N): exact only for 3–4 short sequences.

        ## 7. Next
        `U03_C2_Progressive_Alignment`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C2
def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U03_C2", "Progressive Alignment", 3, "Course", 40, "★★★", "Lecture L15, Practical S9 (Part B)",
               "U03_C1, U02_C2"),
        md("""
        ## 1. What you will learn
        - **Build** a guide tree from pairwise distances with UPGMA [LO4].
        - **Merge** alignments by aligning profiles along the guide tree [LO4].
        - **Compare** a toy progressive aligner with ClustalW2 and Clustal Omega, including their guide trees [LO4, LO7].
        """),
        md("""
        ## 2. Biological question
        Progressive aligners (Feng & Doolittle 1987; ClustalW, 1994) align the most similar sequences first: the five haemoglobin chains before myoglobin, neuroglobin and cytoglobin. A gap placed early is kept ("once a gap, always a gap"). Does the order of merging change the result?
        """),
        setup("U03_C2", LOAD),
        md("""
        ## 3. Concept 1 — Distances and a UPGMA guide tree
        Distance between two sequences = 1 – fraction identity in their pairwise NW alignment. UPGMA repeatedly joins the closest pair of clusters and averages distances (L21 covers it as a tree method).
        """),
        code(src("needleman_wunsch", "upgma") + '''


hg = read_fasta(DATA_DIR / "sequences" / "globins_human.fasta")
names = list(hg)
n = len(names)
D = [[0.0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        _, _, ax, ay = needleman_wunsch(hg[names[i]], hg[names[j]], B62, -8)
        pairs = [(a, b) for a, b in zip(ax, ay) if a != "-" and b != "-"]
        D[i][j] = D[j][i] = 1 - sum(a == b for a, b in pairs) / len(pairs)
print(pd.DataFrame(D, index=names, columns=names).round(2))
guide = upgma(names, D)
print("\\nUPGMA guide tree:", guide)
'''),
        md("""
        ## 4. Concept 2 — Profile–profile alignment and the progressive algorithm
        To merge two groups, align their columns with NW. A column pair scores the average BLOSUM62 score over all residue pairs across the two groups. Gaps inserted into a group are inserted into every row of it.
        """),
        code(src("profile_align", "progressive_msa", "sum_of_pairs") + '''


prog = progressive_msa(hg, B62, -8)
for name in names:
    print(f"{name:10s} {prog[name][:75]}")
print("columns:", len(prog[names[0]]), "| SP score:", sum_of_pairs([prog[k] for k in names], B62, -8))
'''),
        md("""
        **Python note.** `progressive_msa` keeps a dictionary of groups; each merge removes two keys and adds one, until one group remains — the same loop as UPGMA.

        ## 5. Compare with the tools
        """),
        code('''
        from Bio import Phylo
        import io
        for tool, fn, fmt in (("ClustalW 2.1", "clustalw2_human_globins", "clustal"),
                              ("Clustal Omega 1.2.4", "clustalo_human_globins", "clustal")):
            aln = AlignIO.read(DATA_DIR / "expected" / f"{fn}.aln", fmt)
            sp = sum_of_pairs([str(r.seq) for r in aln], B62, -8)
            print(f"{tool:20s} {aln.get_alignment_length()} columns, SP {sp:.0f}")
            tree = Phylo.read(DATA_DIR / "expected" / f"{fn}.dnd", "newick")
            print("  guide tree leaves in order:", [c.name.split("|")[-1] for c in tree.get_terminals()])
        '''),
        md("""
        Our toy aligner scores higher on *this* SP measure than the tools, because SP with BLOSUM62 and a linear gap of –8 is exactly what it optimises at each merge. The tools optimise other objectives (affine, position-specific gaps; profile HMMs in Clustal Omega) that give more biologically plausible gap placement — compare where each puts the gaps around the D helix of the α-like chains. A higher score under one model does not make an alignment more correct; benchmark alignments built from structures (BAliBASE) are used to judge aligners.

        **Try it.** Remove cytoglobin and neuroglobin from `hg`, re-run `progressive_msa`, and see whether the haemoglobin rows change.

        **Common mistakes**
        - Reading a guide tree as a phylogeny. It is built from crude distances only to order the merges.
        - Forgetting that early errors propagate: progressive methods never revisit a merged group (iterative refinement in MUSCLE does).

        ## 6. Summary
        - Progressive alignment = distances → guide tree → profile merges in tree order.
        - Fast (N² pairwise alignments + N–1 merges) but greedy.
        - ClustalW, Clustal Omega and MUSCLE differ in distances, tree method, merge scoring and refinement.

        ## 7. Next
        `U03_C3_Hidden_Markov_Models`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C3
def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U03_C3", "Hidden Markov Models: Viterbi, Forward, Backward and Training", 3, "Course", 50, "★★★",
               "Lectures L16–L17, Practical S10 (Part B)", "U01_C3"),
        md("""
        ## 1. What you will learn
        - **Specify** an HMM by its states, transition and emission probabilities [LO4].
        - **Decode** the most probable state path (Viterbi) and the posterior state probabilities (forward–backward) [LO4].
        - **Verify** both against brute-force enumeration on a short sequence [LO4].
        - **Re-estimate** parameters with Baum–Welch and watch the likelihood rise [LO4].
        """),
        md("""
        ## 2. Biological question
        Durbin's casino uses a fair die and occasionally a loaded one; we see the rolls, not the die. The same structure appears in biology: CpG island vs not (hidden) behind the observed bases, or match/insert/delete states behind an observed protein in a profile HMM (next notebook).
        """),
        setup("U03_C3", LOAD + CASINO),
        md("""
        ## 3. Concept 1 — Viterbi
        $v_l(i+1) = e_l(x_{i+1}) \\max_k v_k(i) a_{kl}$, done in log space to avoid underflow; keep a pointer to the best k, then trace back.
        """),
        code(src("_log", "viterbi") + '''


rolls, truth = simulate(300, seed=2026)
logv, vpath = viterbi(rolls, states, start, trans, emit)
vpath = "".join(vpath)
for k in range(0, 120, 60):
    print("rolls  ", rolls[k:k + 60]); print("truth  ", truth[k:k + 60]); print("viterbi", vpath[k:k + 60]); print()
print("Viterbi agrees with the true die at", sum(a == b for a, b in zip(vpath, truth)), "of 300 positions")
'''),
        md("""
        **Python note.** `max(states, key=lambda k: ...)` returns the state that maximises the expression — the argmax.

        ## 4. Concept 2 — Forward, backward and posterior decoding
        Forward sums over paths instead of maximising: $f_l(i+1) = e_l(x_{i+1}) \\sum_k f_k(i) a_{kl}$, giving $P(x)$. Backward runs the other way. Then $P(\\pi_i = k \\mid x) = f_k(i) b_k(i) / P(x)$.
        """),
        code(src("_logsum", "forward", "backward", "posterior") + '''


logp, _ = forward(rolls, states, start, trans, emit)
print(f"log P(x) = {logp:.2f}   log P(x, best path) = {logv:.2f}")
post = posterior(rolls, states, start, trans, emit)
pL = [p["L"] for p in post]
pdec = "".join("L" if p > 0.5 else "F" for p in pL)
print("posterior decoding agrees with the true die at", sum(a == b for a, b in zip(pdec, truth)), "of 300 positions")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(10, 2.5))
ax.plot(pL, label="P(loaded | rolls)")
ax.fill_between(range(300), 0, [1 if t == "L" else 0 for t in truth], color="grey", alpha=0.3, label="truly loaded")
ax.set_xlabel("roll"); ax.legend(loc="upper right"); plt.tight_layout()
plt.savefig(OUT_DIR / "casino_posterior.png", dpi=100); plt.show()
'''),
        md("""
        The path probability is a small share of P(x): many paths explain the rolls almost equally well. That is why posterior probabilities are often more useful than one Viterbi path.

        ## 5. Concept 3 — Check by brute force
        For 7 rolls there are 2⁷ = 128 paths; we can enumerate them all.
        """),
        code(src("brute_force_hmm") + '''


short = "3166626"
total, best, best_p = brute_force_hmm(short, states, start, trans, emit)
lv, vp = viterbi(short, states, start, trans, emit)
lf, _ = forward(short, states, start, trans, emit)
print(f"brute force: P(x) = {total:.4e}, best path {''.join(best)} with P = {best_p:.4e}")
print(f"algorithms : P(x) = {math.exp(lf):.4e}, Viterbi path {''.join(vp)} with P = {math.exp(lv):.4e}")
'''),
        md("""
        **Try it.** Change `short` to "1234561". Which die does Viterbi choose now?

        ## 6. Concept 4 — Baum–Welch training
        If the parameters are unknown, start from a guess and iterate: expected transition and emission counts from forward–backward, then normalise (EM). The log-likelihood never decreases. We train on 10 simulated sequences of 300 rolls from a deliberately poor start.
        """),
        code(src("baum_welch_step") + '''


train = [simulate(300, seed=s)[0] for s in range(10)]
s0 = {"F": 0.5, "L": 0.5}
t0 = {"F": {"F": 0.8, "L": 0.2}, "L": {"F": 0.2, "L": 0.8}}
e0 = {"F": {str(i): 1 / 6 for i in range(1, 7)}, "L": {**{str(i): 0.15 for i in range(1, 6)}, "6": 0.25}}
for it in range(15):
    s0, t0, e0, ll = baum_welch_step(train, states, "123456", s0, t0, e0, pseudo=0.1)
    if it % 3 == 0 or it == 14:
        print(f"iteration {it:2d}: log-likelihood {ll:9.2f} | a_FL {t0['F']['L']:.3f} a_LF {t0['L']['F']:.3f} | e_L(6) {e0['L']['6']:.3f}")
print("true values:                       a_FL 0.050 a_LF 0.100 | e_L(6) 0.500")
'''),
        md("""
        The likelihood rises at every iteration, but after 15 iterations the estimates are still far from the true values: 3000 rolls contain few switches between dice, so the switching rates are poorly determined and EM converges slowly. Run 100 iterations to see where it settles.

        **Common mistakes**
        - Multiplying probabilities over 300 positions without logs (underflow to 0).
        - Taking the log of a sum in the forward algorithm as the sum of logs. Use log-sum-exp (`_logsum`).
        - Expecting Baum–Welch to find the global optimum; it finds a local one that depends on the start.

        ## 7. Compare with the tool
        In Practical S10 HMMER's `hmmsearch` runs the same forward algorithm (with a profile HMM) to compute its scores; the next notebook builds that model.

        ## 8. Summary
        | Algorithm | Gives | Recurrence |
        |---|---|---|
        | Viterbi | best path, P(x, π*) | max over k |
        | Forward | P(x) | sum over k |
        | Backward + forward | P(π_i = k \\| x) | f · b / P(x) |
        | Baum–Welch | new parameters | expected counts, normalise |

        ## 9. Next
        `U03_C4_Profile_HMMs`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C4
def c4():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U03_C4", "Profile HMMs for Sequence Families", 3, "Course", 45, "★★★",
               "Lectures L18–L19, Practical S10", "U03_C3, U03_C1"),
        md("""
        ## 1. What you will learn
        - **Choose** match columns from an MSA and estimate a profile HMM by counting with pseudocounts [LO4].
        - **Score** sequences against the model with Viterbi in log-odds bits [LO4].
        - **Compare** our scores with HMMER 3.4's `hmmsearch` on the same seed alignment [LO4, LO7].
        """),
        md("""
        ## 2. Biological question
        Pairwise alignment gave HBA vs LGB2 a borderline score (U02_C5). A profile built from 73 diverse globins knows which positions are conserved (the proximal histidine, the hydrophobic haem pocket) and where gaps are common. Does it recognise all six of Durbin's globins and reject unrelated proteins?
        """),
        setup("U03_C4", LOAD),
        md("""
        ## 3. Concept 1 — From alignment to model
        Durbin ch. 5: columns with fewer than 50 % gaps become match states $M_k$; residues in other columns are emitted by insert states; gaps in match columns are delete states. Emission and transition probabilities are counts plus 1 (Laplace), normalised. Match emission scores are log-odds against the background.
        """),
        code(src("background_frequencies") + "\n\nAMINO = \"ACDEFGHIKLMNPQRSTVWY\"\n\n" + src("match_columns", "build_profile_hmm") + '''


seed = AlignIO.read(DATA_DIR / "alignments" / "pf00042_globin_seed.sto", "stockholm")
rows = [str(r.seq).upper().replace(".", "-") for r in seed]
library = read_fasta(DATA_DIR / "sequences" / "course_search_library.fasta")
bg = background_frequencies(list(library.values()), AMINO)
hmm = build_profile_hmm(rows, bg)
print("seed:", len(rows), "sequences x", len(rows[0]), "columns -> L =", hmm["L"], "match states")
# most probable residue per match state: largest log-odds score + log2 background = log2 e_Mk(a)
best = [max(AMINO, key=lambda a: hmm["em"][k][a] + math.log2(bg[a])) for k in range(1, hmm["L"] + 1)]
print("consensus (most probable residue per match state):")
print("".join(best))
'''),
        md("""
        **Try it.** Find the match state whose best residue is H with the highest score (`max(range(1, L+1), key=lambda k: hmm['em'][k]['H'])`). In globins this is the proximal histidine F8.
        """),
        md("""
        ## 4. Concept 2 — Viterbi against a profile
        Three states per position: M emits with a log-odds score, I emits at background (score 0), D is silent. The recurrence (Durbin eq. 5.8) is three coupled DP matrices — Gotoh's algorithm with position-specific scores.
        """),
        code(src("profile_viterbi") + '''


globins = read_fasta(DATA_DIR / "sequences" / "globins_durbin6.fasta")
controls = read_fasta(DATA_DIR / "sequences" / "nonglobin_controls.fasta")
ours = {n: profile_viterbi(hmm, s) for n, s in {**globins, **controls}.items()}
for n, v in ours.items():
    print(f"{n:12s} {'globin ' if n in globins else 'control'}  {v:7.1f} bits")
'''),
        md("""
        Every globin scores above 0 bits and every control below. The score is global over the model, so short controls are penalised heavily for the match states they must delete.

        ## 5. Compare with the tool
        HMMER 3.4 `hmmbuild` on the same seed made a model of 117 match states (we have 118: HMMER weights sequences and uses an entropy-based rule for match columns). `hmmsearch` scores (bits, local alignment, forward algorithm, E-values for a database of six sequences):
        """),
        code('''
        tbl = [l.split() for l in open(DATA_DIR / "expected" / "hmmsearch_globin_vs_durbin6.tbl") if not l.startswith("#")]
        hmmer = {t[0].split("|")[-1]: (float(t[5]), t[4]) for t in tbl}
        df = pd.DataFrame([{"sequence": n, "our Viterbi bits": round(ours[n], 1), "HMMER bits": hmmer[n][0],
                            "HMMER E-value": hmmer[n][1]} for n in globins])
        print(df.to_string(index=False))
        print("rank correlation:", round(df[["our Viterbi bits", "HMMER bits"]].corr(method="spearman").iloc[0, 1], 2))
        lib_tbl = [l.split() for l in open(DATA_DIR / "expected" / "hmmsearch_globin_vs_course_library.tbl") if not l.startswith("#")]
        ctrl_hits = [t[0] for t in lib_tbl if t[0].split("|")[-1] in controls]
        print(f"\\nhmmsearch against the {len(library)}-sequence course library: {len(lib_tbl)} hits reported; control proteins among them: {len(ctrl_hits)}")
        '''),
        md("""
        Both rank HBA and HBB highest, but HMMER gives the distant globins (LGB2, GLB1, GLB5) much higher scores relative to ours: sequence weighting, Dirichlet-mixture priors and local alignment make HMMER's model more sensitive. The leghaemoglobin that pairwise alignment found borderline (E(1) = 0.032 in SSEARCH) has E = 3 × 10⁻²⁸ against the profile.

        **Common mistakes**
        - Comparing raw scores from models of different length without converting to E-values.
        - Building a profile from an unweighted seed dominated by one subfamily.

        ## 6. Summary
        - Profile HMM = match/insert/delete states per alignment column; estimated by counting + pseudocounts.
        - Viterbi or forward against the model gives a log-odds score in bits.
        - Weighting and priors (HMMER, Pfam) make profiles far more sensitive than pairwise search for distant homologues.

        ## 7. Next
        `U03_P_Multiple_Alignment_and_HMMs`, then `U03_Q_Multiple_Alignment_and_HMMs`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- P
def practice():
    intro = [code(r'''
import math, random
import numpy as np
from Bio.Align import substitution_matrices
B62 = substitution_matrices.load("BLOSUM62")
NEG = float("-inf")
states = ("F", "L")
fair = {str(i): 1 / 6 for i in range(1, 7)}
loaded = {**{str(i): 0.1 for i in range(1, 6)}, "6": 0.5}
start = {"F": 0.5, "L": 0.5}
trans = {"F": {"F": 0.95, "L": 0.05}, "L": {"F": 0.1, "L": 0.9}}
emit = {"F": fair, "L": loaded}
''')]
    ex = [
        Exercise("Ex 3.1", "★☆☆", "SP score of one column",
                 "Each column of an MSA contributes the score of every pair of residues in it.",
                 "Compute `sp` for the column ['L', 'L', 'I', 'V'] with BLOSUM62.",
                 "6 pairs: L-L 4, L-I 2 (×2), L-V 1 (×2), I-V 3.",
                 "col = ['L', 'L', 'I', 'V']\nsp = ...",
                 "col = ['L', 'L', 'I', 'V']\nsp = sum(B62[col[i]][col[j]] for i in range(4) for j in range(i + 1, 4))",
                 """assert sp == 13, "add B62 over the 6 pairs i < j"
                 print("Ex 3.1 passed")"""),
        Exercise("Ex 3.2", "★☆☆", "Entropy of a column",
                 "Conserved columns have low entropy.",
                 "Compute `H` in bits for the column 'HHHHHHNQ' (gaps none).",
                 "between 0 and log2(3).",
                 "col = 'HHHHHHNQ'\nH = ...",
                 "col = 'HHHHHHNQ'\nfrom collections import Counter\nH = -sum(v / len(col) * math.log2(v / len(col)) for v in Counter(col).values())",
                 """assert abs(H - (-(0.75 * math.log2(0.75) + 2 * 0.125 * math.log2(0.125)))) < 1e-9, "H = -sum p log2 p"
                 print(f"H = {H:.3f} bits")
                 print("Ex 3.2 passed")"""),
        Exercise("Ex 3.3", "★★☆", "Size of the DP lattice",
                 "Exact multiple alignment is exponential in the number of sequences.",
                 "For 5 sequences of length 100, compute `cells` (including the 0 index in each dimension) and `moves` per cell.",
                 "cells = 101⁵, moves = 2⁵ – 1.",
                 "cells = ...\nmoves = ...",
                 "cells = 101 ** 5\nmoves = 2 ** 5 - 1",
                 """assert cells == 101 ** 5 and moves == 31, "(L+1)^N cells, 2^N - 1 moves"
                 print("Ex 3.3 passed")"""),
        Exercise("Ex 3.4", "★★☆", "Viterbi by hand for two rolls",
                 "The casino HMM: is '66' more likely from the loaded die?",
                 "Compute the probabilities of the four paths for rolls '66' (start 0.5/0.5). Store the best path as a string in `best` (e.g. 'FF') and its probability in `p_best`.",
                 "best = 'LL'.",
                 "paths = {}\nfor a in states:\n    for b in states:\n        paths[a + b] = ...\nbest = ...\np_best = ...",
                 "paths = {}\nfor a in states:\n    for b in states:\n        paths[a + b] = start[a] * emit[a]['6'] * trans[a][b] * emit[b]['6']\nbest = max(paths, key=paths.get)\np_best = paths[best]",
                 """assert best == "LL" and abs(p_best - 0.5 * 0.5 * 0.9 * 0.5) < 1e-12, "multiply start, emission, transition, emission"
                 print("Ex 3.4 passed")"""),
        Exercise("Ex 3.5", "★★★", "Complete the forward algorithm",
                 "P(rolls) sums over every possible sequence of dice.",
                 "Complete the recursion line of `my_forward` (plain probabilities; fine for short sequences).",
                 "my_forward('3166626') equals the sum over all 128 paths, 2.767e-05.",
                 """def my_forward(obs):
                     f = {k: start[k] * emit[k][obs[0]] for k in states}
                     for t in range(1, len(obs)):
                         f = {l: ... for l in states}     # emit[l][obs[t]] * sum over k of f[k] * trans[k][l]
                     return sum(f.values())""",
                 """def my_forward(obs):
                     f = {k: start[k] * emit[k][obs[0]] for k in states}
                     for t in range(1, len(obs)):
                         f = {l: emit[l][obs[t]] * sum(f[k] * trans[k][l] for k in states) for l in states}
                     return sum(f.values())""",
                 """from itertools import product
                 def brute(obs):
                     tot = 0.0
                     for path in product(states, repeat=len(obs)):
                         p = start[path[0]] * emit[path[0]][obs[0]]
                         for t in range(1, len(obs)):
                             p *= trans[path[t - 1]][path[t]] * emit[path[t]][obs[t]]
                         tot += p
                     return tot
                 for x in ("3166626", "666", "1234"):
                     assert abs(my_forward(x) - brute(x)) < 1e-15, f"forward differs from brute force on {x}"
                 print("Ex 3.5 passed")"""),
        Exercise("Ex 3.6", "★★★", "Posterior probability of the loaded die",
                 "Posterior decoding answers: how sure are we the casino cheated on roll t?",
                 "Write `my_backward(obs)` returning a list of dicts b[t][k], then compute `pL_mid` = P(die at the 4th roll = L | '3166626') as f·b / P(x). A plain-probability `forward_table` is given.",
                 "a probability between 0 and 1; check compares with brute force.",
                 """def forward_table(obs):
                     f = [{k: start[k] * emit[k][obs[0]] for k in states}]
                     for t in range(1, len(obs)):
                         f.append({l: emit[l][obs[t]] * sum(f[-1][k] * trans[k][l] for k in states) for l in states})
                     return f
                 def my_backward(obs):
                     T = len(obs)
                     b = [None] * T
                     b[T - 1] = {k: 1.0 for k in states}
                     for t in range(T - 2, -1, -1):
                         b[t] = ...
                     return b
                 x = "3166626"
                 f, b = forward_table(x), my_backward(x)
                 px = sum(f[-1].values())
                 pL_mid = ...""",
                 """def forward_table(obs):
                     f = [{k: start[k] * emit[k][obs[0]] for k in states}]
                     for t in range(1, len(obs)):
                         f.append({l: emit[l][obs[t]] * sum(f[-1][k] * trans[k][l] for k in states) for l in states})
                     return f
                 def my_backward(obs):
                     T = len(obs)
                     b = [None] * T
                     b[T - 1] = {k: 1.0 for k in states}
                     for t in range(T - 2, -1, -1):
                         b[t] = {k: sum(trans[k][l] * emit[l][obs[t + 1]] * b[t + 1][l] for l in states) for k in states}
                     return b
                 x = "3166626"
                 f, b = forward_table(x), my_backward(x)
                 px = sum(f[-1].values())
                 pL_mid = f[3]["L"] * b[3]["L"] / px""",
                 """from itertools import product
                 num = den = 0.0
                 for path in product(states, repeat=len(x)):
                     p = start[path[0]] * emit[path[0]][x[0]]
                     for t in range(1, len(x)):
                         p *= trans[path[t - 1]][path[t]] * emit[path[t]][x[t]]
                     den += p
                     num += p if path[3] == "L" else 0.0
                 assert abs(pL_mid - num / den) < 1e-12, "posterior = f_L(4) b_L(4) / P(x); remember t = 3 is the 4th roll"
                 print(f"P(loaded at roll 4) = {pL_mid:.3f}")
                 print("Ex 3.6 passed")"""),
        Exercise("Ex 3.7", "★★☆", "Match columns of a profile",
                 "Profile HMMs turn mostly-filled columns into match states.",
                 "For the toy alignment below, list `match` = indices of columns with fewer than 50 % gaps.",
                 "a list of column indices.",
                 "aln = ['VGA--HAGEY', 'V----NVDEV', 'VEA--DVAGH', 'VKG------D', 'VYS--TYETS', 'FNA--NIPKH', 'IAGADNGAGV']\nmatch = ...",
                 "aln = ['VGA--HAGEY', 'V----NVDEV', 'VEA--DVAGH', 'VKG------D', 'VYS--TYETS', 'FNA--NIPKH', 'IAGADNGAGV']\nmatch = [c for c in range(len(aln[0])) if sum(r[c] == '-' for r in aln) / len(aln) < 0.5]",
                 """assert match == [0, 1, 2, 5, 6, 7, 8, 9], "columns 3 and 4 are mostly gaps"
                 print("Ex 3.7 passed")"""),
    ]
    refl = """
    1. The casino Viterbi path agreed with the truth at about 82 % of rolls, posterior decoding at about 85 %. Why can posterior decoding do better position by position?
    2. Why does a profile HMM recognise leghaemoglobin as a globin with E ≈ 10⁻²⁸ when pairwise alignment to HBA gave E ≈ 0.03?
    3. Give one reason not to trust an MSA column just because SP says the alignment is good.
    """
    return build_practice("U03_P", "Multiple Alignment and HMMs", 3, "Lectures L13–L19, Practicals S9–S10",
                          "U03_C1–U03_C4", intro, ex, refl)


# --------------------------------------------------------------------------------------------- Q
def quiz():
    Q = [
        Question("q1", "The sum-of-pairs score of an MSA column with N residues adds<br>(a) N scores (b) N² scores (c) N(N–1)/2 pair scores (d) one score per column",
                 "c", "U03_C1 §3", "LO4"),
        Question("q2", "Exact DP alignment of N sequences of length L takes time proportional to<br>(a) L^N · 2^N (b) N · L² (c) N² · L (d) L log L",
                 "a", "U03_C1 §5", "LO4"),
        Question("q3", "In progressive alignment, the guide tree<br>(a) is the final phylogeny of the sequences (b) only decides the order in which sequences and groups are merged (c) is built by maximum likelihood (d) is not needed by Clustal",
                 "b", "U03_C2 §3", "LO4"),
        Question("q4", "The Viterbi algorithm returns<br>(a) P(x) summed over all paths (b) the posterior probability of each state (c) new parameter estimates (d) the single most probable state path",
                 "d", "U03_C3 §3", "LO4"),
        Question("q5", "Why are HMM computations done in log space?<br>(a) products of many probabilities underflow to zero (b) logs make the algorithm exact (c) HMMER requires it (d) logs remove the need for transitions",
                 "a", "U03_C3 §6", "LO4"),
        Question("q6", "In a profile HMM, a column of the seed alignment with 80 % gaps usually becomes<br>(a) a match state (b) a delete state only (c) part of an insert state (d) a begin state",
                 "c", "U03_C4 §3", "LO4"),
        Question("q7", "hmmsearch printed the table below for the Pfam globin model against Durbin's six globins. Which sequence has the lowest full-sequence bit score? Give its name, e.g. HBA_HUMAN.",
                 "GLB5_PETMA", "U03_C4 §5", "LO7", section="B",
                 shown_code='print("""sp|P69905|HBA_HUMAN  Globin  5.7e-37  115.6\nsp|P68871|HBB_HUMAN  Globin  6.8e-37  115.3\nsp|P02240|LGB2_LUPLU Globin  3.4e-28   87.3\nsp|P02185|MYG_PHYMC  Globin  4.2e-26   80.5\nsp|P02216|GLB1_GLYDI Globin  1.8e-25   78.5\nsp|P02208|GLB5_PETMA Globin  3.3e-25   77.6""")'),
        Question("q8", "The three tools gave these SP scores (BLOSUM62, gap –8) for the nine human globins. Which tool scored highest? Answer clustalo, clustalw2 or muscle.",
                 "clustalw2", "U03_C1 §3", "LO7", section="B",
                 shown_code='print("clustalo  191 columns SP 4689\\nclustalw2 191 columns SP 5117\\nmuscle    196 columns SP 5014")'),
        Question("q9", "Casino HMM (start 0.5/0.5, a_FF 0.95, a_FL 0.05, a_LL 0.9, a_LF 0.1; loaded die P(6) = 0.5, fair 1/6). Compute P(x = '6', path = 'L'), i.e. one roll. Give 2 decimals.",
                 0.25, "U03_C3 §3", "LO4", section="C",
                 student_answer='p = ...\ncheck("q9", round(p, 2) if p is not ... else "")     # LO4',
                 key_answer='p = 0.5 * 0.5\ncheck("q9", round(p, 2))     # LO4'),
        Question("q10", "Same model. Compute P(x = '66') summed over all four paths (forward). Give 4 decimals.",
                 0.1319, "U03_C3 §4", "LO4", section="C",
                 student_answer='p = ...\ncheck("q10", round(p, 4) if p is not ... else "")     # LO4',
                 key_answer='e = {"F": 1 / 6, "L": 0.5}\nt = {"F": {"F": 0.95, "L": 0.05}, "L": {"F": 0.1, "L": 0.9}}\np = sum(0.5 * e[a] * t[a][b] * e[b] for a in "FL" for b in "FL")\ncheck("q10", round(p, 4))     # LO4'),
    ]
    return build_quiz("U03_Q", "Multiple Alignment and HMMs", 3, "Lectures L13–L19", "U03_C1–C4, U03_P", Q)


def generate():
    UDIR.mkdir(parents=True, exist_ok=True)
    for name, fn in (("U03_C1_Scoring_MSA_and_Multidimensional_DP", c1), ("U03_C2_Progressive_Alignment", c2),
                     ("U03_C3_Hidden_Markov_Models", c3), ("U03_C4_Profile_HMMs", c4)):
        save(fn(), UDIR / f"{name}.ipynb", clear=True)
    s, k = practice()
    save(s, UDIR / "U03_P_Multiple_Alignment_and_HMMs.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U03_P_Multiple_Alignment_and_HMMs_Solutions.ipynb", clear=True)
    s, k = quiz()
    save(s, UDIR / "U03_Q_Multiple_Alignment_and_HMMs.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U03_Q_Multiple_Alignment_and_HMMs_Key.ipynb", clear=True)
