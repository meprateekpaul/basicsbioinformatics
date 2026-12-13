"""unit01.py - Unit 1 notebooks: Python bridge, probabilistic models, Markov chains."""

import nbformat as nbf

from .common import (NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice, build_quiz, code, header, md,
                     save, setup, src)

UNIT = 1
UDIR = NOTEBOOKS_DIR / UNITS[UNIT][0]


def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U01_C1", "Python for Sequence Analysis (a bridge from C)", 1, "Course", 45, "★☆☆",
               "Lecture L1, Practical S1 (Part B)", "Programming in C; Data Structures in C"),
        md("""
        ## 1. What you will learn
        - **Translate** the C you know (arrays, loops, functions, structs) into Python lists, loops, functions and dictionaries [LO7].
        - **Read** a FASTA file of Durbin's six globins and inspect sequences as strings [LO7].
        - **Compute** percent identity of two aligned sequences, the first number every alignment tool reports [LO1].
        - **Use** a NumPy array as a 2-D table, the data structure behind every dynamic-programming matrix in this course [LO2].
        """),
        md("""
        ## 2. Biological question
        Human haemoglobin alpha (HBA) and beta (HBB) chains are clearly related; lupin leghaemoglobin (LGB2) is related to both, but much more distantly. Before we can align them we need to hold sequences in a program, count residues, and compare positions. This notebook builds those habits in Python, using the same six globins as Durbin et al. (1998).
        """),
        setup("U01_C1"),
        md("""
        ## 3. Concept 1 — Values, strings and lists
        In C a protein sequence is a `char` array with a terminating `'\\0'`. In Python it is a **string** (`str`): it knows its own length, it cannot be changed in place, and you index it from 0 exactly as in C. Slicing `s[a:b]` gives characters `a` to `b-1`, like a `for (i = a; i < b; i++)` loop.

        | C | Python |
        |---|---|
        | `int n = 5;` | `n = 5` (no type declaration) |
        | `char s[] = "MVLS";` `strlen(s)` | `s = "MVLS"`; `len(s)` |
        | `for (i = 0; i < n; i++) {...}` | `for i in range(n):` (the body is indented, no braces) |
        | `int a[10];` | `a = [0] * 10` (a **list**, which can grow with `a.append(x)`) |
        | `if (x == y && z) {...}` | `if x == y and z:` |
        """),
        code('''
        hba_start = "MVLSPADKTNVKAAWGKVGAHAGEYGAEALERMF"     # first 34 residues of HBA_HUMAN
        print(len(hba_start))            # length, like strlen()
        print(hba_start[0], hba_start[-1])   # first and last character (negative index counts from the end)
        print(hba_start[1:5])            # residues 2-5 in biological numbering: positions 1..4 in Python

        # A C-style loop and the Python way of counting glycines
        n_gly = 0
        for i in range(len(hba_start)):
            if hba_start[i] == "G":
                n_gly = n_gly + 1
        print("glycines (loop):", n_gly, "| glycines (str.count):", hba_start.count("G"))
        '''),
        md("""
        **Try it.** Change `"G"` to `"A"` in both places and predict the number before you run the cell.

        **Common mistakes**
        - Biological residue 1 is Python index 0. Residue *k* is `s[k-1]`.
        - Python uses indentation instead of braces; mixing tabs and spaces breaks a loop.
        - Strings cannot be modified in place (`s[0] = "A"` is an error); build a new string instead.
        """),
        md("""
        ## 4. Concept 2 — Functions and dictionaries (hash tables)
        A Python function is a C function without type declarations. A **dictionary** (`dict`) maps keys to values, like the hash table you wrote in Data Structures: `counts["G"]` looks up the value stored under `"G"`. We use dictionaries for residue counts, probabilities and substitution scores.

        The function below reads a FASTA file. It is the same function used in every later notebook.
        """),
        code(src("read_fasta") + '''


globins = read_fasta(DATA_DIR / "sequences" / "globins_durbin6.fasta")
for name, seq in globins.items():          # .items() gives (key, value) pairs
    print(f"{name:28s} {len(seq):4d} aa   starts {seq[:10]}")
'''),
        md("""
        **Python note.** `f"{name:28s} {len(seq):4d}"` is an *f-string*: the same idea as `printf("%-28s %4d", ...)`.
        `with open(path) as fh:` opens a file and closes it automatically at the end of the block.
        """),
        code('''
        def composition(seq):
            """Count each residue in seq. Returns a dict residue -> count."""
            counts = {}
            for c in seq:
                counts[c] = counts.get(c, 0) + 1       # .get(key, default) avoids a missing-key error
            return counts

        names = list(globins)                     # the six keys in file order
        hba, hbb, lgb2 = globins[names[0]], globins[names[1]], globins[names[4]]
        comp = composition(hba)
        top = sorted(comp.items(), key=lambda kv: kv[1], reverse=True)[:5]
        print("Most common residues in HBA_HUMAN:", top)
        '''),
        md("""
        **Try it.** Run `composition(lgb2)` and compare the five most common residues. Plants and mammals use different globins, but both are rich in the same few residues — which ones, and why might helices favour them?

        **Common mistakes**
        - `counts[c] += 1` fails the first time `c` is seen; use `counts.get(c, 0) + 1`.
        - A function without `return` returns `None`, which then breaks the next line.
        """),
        md("""
        ## 5. Concept 3 — Percent identity of an alignment
        An alignment is two equal-length strings with `-` for gaps. Percent identity is the number of identical columns divided by a length — and tools differ in *which* length: aligned columns without gaps, the whole alignment, or the shorter sequence. Below is the EMBOSS Needle alignment of HBA vs HBB (from `data/expected/needle_hba_hbb.txt`, EMBOSS 6.6.0, EBLOSUM62, gap open 10, extend 0.5). Needle reports **65/149 (43.6 %)**, i.e. identities over the full alignment length.
        """),
        code(r'''
        def read_emboss_pair(path):
            """Return the two aligned rows of an EMBOSS 'pair' format alignment file."""
            rows = {}
            order = []
            with open(path) as fh:
                for line in fh:
                    if line.startswith("#") or not line.strip():
                        continue
                    parts = line.split()
                    # sequence lines look like: name  start  RESIDUES  end
                    if len(parts) == 4 and parts[1].isdigit() and parts[3].isdigit():
                        if parts[0] not in rows:
                            rows[parts[0]] = ""
                            order.append(parts[0])
                        rows[parts[0]] += parts[2]
            return rows[order[0]], rows[order[1]]

        row1, row2 = read_emboss_pair(DATA_DIR / "expected" / "needle_hba_hbb.txt")
        print(row1[:60]); print(row2[:60])

        def percent_identity(a, b):
            """Identities / alignment length * 100 (EMBOSS convention)."""
            same = 0
            for x, y in zip(a, b):            # zip walks two sequences in step, like a[i], b[i]
                if x == y and x != "-":
                    same += 1
            return 100 * same / len(a)

        print(f"identity = {percent_identity(row1, row2):.1f} %  (EMBOSS reports 43.6 %)")
        '''),
        md("""
        **Try it.** Write the other common definition — identities divided by the number of columns where *neither* row has a gap — and see how much the number moves.

        **Common mistakes**
        - Comparing a gap with a gap and counting it as identical.
        - Quoting a percent identity without saying which length it was divided by.
        """),
        md("""
        ## 6. Concept 4 — NumPy arrays as 2-D tables
        Every alignment algorithm in Unit 2 fills a table `F[i][j]`. In C you would write `double F[N+1][M+1];`. In Python we use a **NumPy array**: `F = np.zeros((n + 1, m + 1))` makes the table and `F[i, j]` reads one cell.
        """),
        code('''
        import numpy as np

        x, y = "HEAGAWGHEE", "PAWHEAE"           # Durbin's running example
        F = np.zeros((len(x) + 1, len(y) + 1))   # (rows, columns), filled with 0.0
        for i in range(len(x) + 1):
            F[i, 0] = -8 * i                     # first column: i gaps of score -8
        for j in range(len(y) + 1):
            F[0, j] = -8 * j                     # first row
        print(F[:4, :4])
        print("table shape:", F.shape, "| cells:", F.size)
        '''),
        md("""
        ## 7. Compare with the tool
        Biopython can read the same EMBOSS file; its count of identities must match ours.
        """),
        code('''
        from Bio import AlignIO
        aln = AlignIO.read(DATA_DIR / "expected" / "needle_hba_hbb.txt", "emboss")
        a, b = str(aln[0].seq), str(aln[1].seq)
        print("same rows as our parser:", a == row1 and b == row2)
        print("identities:", sum(1 for p, q in zip(a, b) if p == q and p != "-"), "of", len(a))
        '''),
        md("""
        ## 8. Summary
        - Strings, lists and dictionaries replace C arrays and hand-written hash tables.
        - `for x in sequence:` and `zip(a, b)` replace index loops in most sequence code.
        - Percent identity depends on the denominator; EMBOSS divides by alignment length.
        - NumPy arrays hold DP matrices; `F[i, j]` is one cell.

        | Function | Does |
        |---|---|
        | `read_fasta(path)` | dict name → sequence |
        | `composition(seq)` | dict residue → count |
        | `percent_identity(a, b)` | identities / alignment length |
        | `np.zeros((r, c))` | an r × c table of zeros |

        ## 9. Next
        `U01_C2_Probabilistic_Models`, then `U01_P_Probability_and_Markov_Chains`.
        """),
    ]
    return nb


def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U01_C2", "Probabilistic Models", 1, "Course", 40, "★★☆", "Lecture L2, Practical S2 (Part B)",
               "U01_C1"),
        md("""
        ## 1. What you will learn
        - **Apply** Bayes' theorem to decide between two models given data (the occasionally dishonest casino) [LO1].
        - **Estimate** residue probabilities by maximum likelihood and with pseudocounts, and explain why zero counts are a problem [LO1].
        - **Compare** two sequence models with a log-odds score, the idea behind every substitution score in Unit 2 [LO1, LO3].
        """),
        md("""
        ## 2. Biological question
        Is a protein a member of a family? Is a stretch of DNA a CpG island? Is a die loaded? All three are the same question: which of two probabilistic models explains the data better? We start with dice (Durbin et al. §1.3) and end with globin composition.
        """),
        setup("U01_C2"),
        md("""
        ## 3. Concept 1 — Bayes' theorem on the casino
        A casino uses a fair die most of the time and a loaded die (P(6) = 0.5, other faces 0.1 each) 1 % of the time.

        $$P(\\text{loaded} \\mid D) = \\frac{P(D \\mid \\text{loaded})\\,P(\\text{loaded})}{P(D \\mid \\text{loaded})P(\\text{loaded}) + P(D \\mid \\text{fair})P(\\text{fair})}$$

        Rolls are independent, so the likelihood of a run of rolls is the product of single-roll probabilities.
        """),
        code(src("dice_likelihood", "bayes_posterior") + '''


fair = {str(f): 1 / 6 for f in range(1, 7)}
loaded = {**{str(f): 0.1 for f in range(1, 6)}, "6": 0.5}
prior = {"fair": 0.99, "loaded": 0.01}

for rolls in ["6", "66", "666", "6666666666", "1234561234"]:
    lik = {"fair": dice_likelihood(rolls, fair), "loaded": dice_likelihood(rolls, loaded)}
    post = bayes_posterior(prior, lik)
    print(f"{rolls:12s} P(loaded | rolls) = {post['loaded']:.4f}")
'''),
        md("""
        Three sixes in a row raise P(loaded) from 0.01 to 0.214; ten sixes push it to 0.998.

        **Python note.** `{str(f): 1/6 for f in range(1, 7)}` is a *dict comprehension*: a loop that builds a dictionary in one line. `{**a, "6": 0.5}` copies dict `a` and overrides one key.

        **Try it.** Change the prior to 0.5/0.5 and predict whether "666" now makes the loaded die more likely than not.

        **Common mistakes**
        - Reporting P(D | loaded) as if it were P(loaded | D).
        - Forgetting the prior: with a 1 % prior, even strong evidence needs to overcome odds of 99 to 1.
        """),
        md("""
        ## 4. Concept 2 — Maximum likelihood and pseudocounts
        The maximum-likelihood (ML) estimate of a residue probability is its frequency, $p_a = n_a / N$. With small samples ML assigns probability 0 to anything not seen, and a single unseen residue then makes a whole sequence impossible. Adding $\\alpha$ pseudocounts to each of the $K$ categories (a uniform Dirichlet prior) gives $p_a = (n_a + \\alpha)/(N + K\\alpha)$.
        """),
        code(src("ml_estimate", "pseudocount_estimate") + '''


from Bio import SeqIO
hba = str(next(SeqIO.parse(DATA_DIR / "sequences" / "globins_durbin6.fasta", "fasta")).seq)
AMINO = "ACDEFGHIKLMNPQRSTVWY"
counts = {a: hba.count(a) for a in AMINO}
ml = ml_estimate(counts)
pc = pseudocount_estimate(counts, alpha=1.0)
for a in "CWIQ":
    print(f"{a}: count {counts[a]:2d}   ML {ml[a]:.4f}   with pseudocounts {pc[a]:.4f}")
print("residues never seen in HBA:", [a for a in AMINO if counts[a] == 0])
'''),
        md("""
        HBA_HUMAN has 142 residues; the printed list shows the amino acids it lacks altogether. Under the ML model any sequence containing one of them has probability zero.

        **Try it.** Set `alpha=0.1` and `alpha=10`. Which estimate stays closest to ML, and which approaches 1/20 = 0.05?
        """),
        md("""
        ## 5. Concept 3 — Comparing two models with log-odds
        To ask "is this sequence more like model M than background model R?", compute
        $$S = \\log_2 \\frac{P(x \\mid M)}{P(x \\mid R)} = \\sum_i \\log_2 \\frac{p^M_{x_i}}{q_{x_i}}.$$
        Positive scores favour M. The sum of per-residue log-odds is exactly how alignment scores are built in Unit 2.
        """),
        code('''
        import math
        from Bio import SeqIO

        globin_seqs = [str(r.seq) for r in SeqIO.parse(DATA_DIR / "sequences" / "globins_human.fasta", "fasta")]
        control_seqs = {r.id.split("|")[-1]: str(r.seq) for r in SeqIO.parse(DATA_DIR / "sequences" / "nonglobin_controls.fasta", "fasta")}

        def composition_model(seqs, alpha=1.0):
            c = {a: 1e-9 for a in AMINO}
            for s in seqs:
                for ch in s:
                    if ch in c:
                        c[ch] += 1
            return pseudocount_estimate(c, alpha)

        M = composition_model(globin_seqs)
        R = composition_model(list(control_seqs.values()) + globin_seqs)   # a crude "any protein" background

        def log_odds(seq, M, R):
            return sum(math.log2(M[c] / R[c]) for c in seq if c in M) / len(seq)

        lgb2 = str(list(SeqIO.parse(DATA_DIR / "sequences" / "globins_durbin6.fasta", "fasta"))[4].seq)
        to_score = [("LGB2 (globin)", lgb2)] + list(control_seqs.items())
        for name, s in to_score:
            print(f"{name:14s} {log_odds(s, M, R):+.3f} bits per residue")
        '''),
        md("""
        Composition alone separates the classes only weakly — leghaemoglobin scores barely above some controls. Residue *order* carries most of the information, which is why we will need alignments (Unit 2) and Markov models (next notebook, and Unit 3).

        ## 6. Compare with the tool
        No web tool computes a casino posterior, but you can check `bayes_posterior` against `scipy.stats`: the posterior odds equal the prior odds times the likelihood ratio.
        """),
        code('''
        from scipy import stats
        lr = stats.binom.pmf(3, 3, 0.5) / stats.binom.pmf(3, 3, 1/6)       # P(3 sixes | loaded) / P(3 sixes | fair)
        post_odds = (0.01 / 0.99) * lr
        print("posterior from odds:", round(post_odds / (1 + post_odds), 4))
        '''),
        md("""
        ## 7. Summary
        - Bayes: posterior ∝ likelihood × prior; normalise over the models.
        - ML estimates are frequencies; pseudocounts stop unseen events having probability 0.
        - A log-odds score sums per-residue log ratios; positive favours the model.

        | Function | Does |
        |---|---|
        | `dice_likelihood(rolls, probs)` | product of face probabilities |
        | `bayes_posterior(prior, likelihood)` | normalised posterior |
        | `ml_estimate(counts)`, `pseudocount_estimate(counts, alpha)` | probability estimates |

        ## 8. Next
        `U01_C3_Markov_Chains_and_CpG_Islands`.
        """),
    ]
    return nb


def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U01_C3", "Markov Chains and CpG Islands", 1, "Course", 40, "★★☆",
               "Lecture L3, Practical S3 (Part B)", "U01_C2"),
        md("""
        ## 1. What you will learn
        - **Estimate** first-order Markov-chain transition probabilities from labelled DNA [LO1].
        - **Score** a sequence by the log-odds of two Markov chains and interpret the sign [LO1].
        - **Scan** a genomic region with a sliding window and relate the scores to annotation [LO1].
        """),
        md("""
        ## 2. Biological question
        In the human genome the dinucleotide CG is rare because methylated C mutates to T, except in CpG islands around many promoters. Can a model that remembers only the previous base tell island DNA from the rest? We train on the HOXA cluster (36 islands annotated by UCSC) and test on the beta-globin locus, which has **no** annotated CpG island.
        """),
        setup("U01_C3"),
        md("""
        ## 3. Concept 1 — Transition probabilities
        A first-order Markov chain says $P(x) = P(x_1) \\prod_i a_{x_{i-1} x_i}$, where $a_{st} = P(x_i = t \\mid x_{i-1} = s)$. The ML estimate is $a_{st} = c_{st} / \\sum_{t'} c_{st'}$ from dinucleotide counts $c_{st}$; we add one pseudocount to each.
        """),
        code(src("read_fasta", "train_markov_chain") + '''


import csv
hox = next(iter(read_fasta(DATA_DIR / "genomic" / "hoxa_cluster_hg38.fasta").values()))
with open(DATA_DIR / "genomic" / "hoxa_cluster_cpg_islands_hg38.tsv") as fh:
    islands = list(csv.DictReader(fh, delimiter="\\t"))
inside = [hox[int(r["local_start"]):int(r["local_end"])] for r in islands]

in_island = [False] * len(hox)
for r in islands:
    for k in range(int(r["local_start"]), int(r["local_end"])):
        in_island[k] = True
outside, current = [], []
for base, flag in zip(hox, in_island):
    if not flag:
        current.append(base)
    elif current:
        outside.append("".join(current)); current = []
if current:
    outside.append("".join(current))

print(f"HOXA region {len(hox)} bp; {len(inside)} islands covering {sum(map(len, inside))} bp")
plus = train_markov_chain(inside)
minus = train_markov_chain(outside)
import pandas as pd
print("\\n+ model (rows: previous base, columns: next base)")
print(pd.DataFrame(plus).T.round(3))
print("\\n- model")
print(pd.DataFrame(minus).T.round(3))
'''),
        md("""
        Read the C row: in islands P(G | C) is about 0.27, outside about 0.08. That single cell carries most of the signal.

        **Python note.** `csv.DictReader` reads a tab-separated file into one dictionary per row, keyed by the header line. `pd.DataFrame(d)` turns a dict of dicts into a table for printing.
        """),
        md("""
        ## 4. Concept 2 — Log-odds of two chains
        $$S(x) = \\sum_i \\log_2 \\frac{a^+_{x_{i-1}x_i}}{a^-_{x_{i-1}x_i}} = \\sum_i \\beta_{x_{i-1}x_i}$$
        Dividing by length gives bits per base. Below, the β table, then the score of every training island (all should be positive).
        """),
        code(src("markov_log_odds") + '''


import math
beta = {s: {t: math.log2(plus[s][t] / minus[s][t]) for t in "ACGT"} for s in "ACGT"}
print(pd.DataFrame(beta).T.round(3))
scores = [markov_log_odds(s, plus, minus) for s in inside]
print("islands with positive score:", sum(sc > 0 for sc in scores), "of", len(scores))
'''),
        md("""
        **Try it.** Score a 200-bp piece from the middle of `outside[0]`. Predict the sign first.

        **Common mistakes**
        - Scoring the island sequences you trained on and calling it validation (it is not — see the next section).
        - Forgetting pseudocounts, so that an unseen dinucleotide gives log(0).
        """),
        md("""
        ## 5. Concept 3 — Scanning a region the model has not seen
        The beta-globin locus is CpG-poor. Slide a 200-bp window in steps of 100 bp and plot the score.
        """),
        code('''
        import matplotlib.pyplot as plt
        hbb_locus = next(iter(read_fasta(DATA_DIR / "genomic" / "hbb_locus_hg38.fasta").values()))
        win, step = 200, 100
        pos = list(range(0, len(hbb_locus) - win, step))
        sc = [markov_log_odds(hbb_locus[p:p + win], plus, minus) for p in pos]
        print("windows:", len(sc), "| positive:", sum(s > 0 for s in sc), "| max:", round(max(sc), 3))

        hox_pos = list(range(0, len(hox) - win, step))
        hox_sc = [markov_log_odds(hox[p:p + win], plus, minus) for p in hox_pos]
        fig, ax = plt.subplots(2, 1, figsize=(9, 4.5), sharey=True)
        ax[0].plot([p / 1000 for p in hox_pos], hox_sc, lw=0.6)
        for r in islands:
            ax[0].axvspan(int(r["local_start"]) / 1000, int(r["local_end"]) / 1000, color="orange", alpha=0.3)
        ax[0].set_title("HOXA cluster (training region; orange = UCSC CpG islands)")
        ax[1].plot([p / 1000 for p in pos], sc, lw=0.6, color="tab:green")
        ax[1].set_title("beta-globin locus (no annotated CpG island)")
        for a in ax:
            a.axhline(0, color="k", lw=0.5); a.set_ylabel("bits / base")
        ax[1].set_xlabel("position in region (kb)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "cpg_scan.png", dpi=100); plt.show()
        '''),
        md("""
        Only a handful of the 748 windows in the globin locus score above zero, and none reaches island-like scores. A window score cannot say *where* an island starts; that needs a model with hidden states (island / not island) — the hidden Markov model of Unit 3.

        ## 6. Compare with the tool
        UCSC's islands come from a rule, not a Markov chain: length ≥ 200 bp, GC ≥ 50 %, observed/expected CpG ≥ 0.6. Check the rule on the training islands.
        """),
        code('''
        def obs_exp_cpg(s):
            c, g = s.count("C"), s.count("G")
            return s.count("CG") * len(s) / (c * g) if c and g else 0.0
        oe = [obs_exp_cpg(s) for s in inside]
        gc = [(s.count("G") + s.count("C")) / len(s) for s in inside]
        print("min obs/exp CpG in islands:", round(min(oe), 2), "| min GC:", round(min(gc), 2))
        '''),
        md("""
        ## 7. Summary
        - A first-order Markov chain is a table of 16 transition probabilities.
        - Two chains give a log-odds (β) table; the CG cell dominates.
        - Window scores find CpG-rich DNA but not boundaries; hidden states solve that (Unit 3).

        | Function | Does |
        |---|---|
        | `train_markov_chain(seqs)` | transition table with pseudocounts |
        | `markov_log_odds(seq, plus, minus)` | bits per base, + favours `plus` |

        ## 8. Next
        `U01_P_Probability_and_Markov_Chains`, then `U01_Q_Introduction`.
        """),
    ]
    return nb


def practice():
    intro = [md("""
    Functions you may use (already defined below): `read_fasta`, `train_markov_chain`, `markov_log_odds`.
    """), code(src("read_fasta", "train_markov_chain", "markov_log_odds")
               + "\n\nimport math\nAMINO = \"ACDEFGHIKLMNPQRSTVWY\"\nglobins = read_fasta(DATA_DIR / \"sequences\" / \"globins_durbin6.fasta\")\nnames = list(globins)")]
    ex = [
        Exercise("Ex 1.1", "★☆☆", "Length of every globin",
                 "Leghaemoglobin and myoglobin are longer than haemoglobin chains.",
                 "Make a dict `lengths` mapping each name in `globins` to its length.",
                 "six entries; HBA_HUMAN is 142.",
                 "lengths = {}\nfor name, seq in globins.items():\n    lengths[name] = ...",
                 "lengths = {}\nfor name, seq in globins.items():\n    lengths[name] = len(seq)",
                 """assert isinstance(lengths, dict) and len(lengths) == 6, "lengths should have six entries"
                 assert all(lengths[n] == len(globins[n]) for n in globins), "each value should be len(sequence)"
                 print("Ex 1.1 passed")"""),
        Exercise("Ex 1.2", "★☆☆", "Posterior after a run of sixes",
                 "A croupier suspects the loaded die is in play after four sixes in a row.",
                 "With prior P(loaded) = 0.05, P(6|loaded) = 0.5, P(6|fair) = 1/6, compute `post` = P(loaded | 6666).",
                 "a probability between 0.5 and 1.",
                 "lik_loaded = 0.5 ** 4\nlik_fair = ...\npost = ...",
                 "lik_loaded = 0.5 ** 4\nlik_fair = (1 / 6) ** 4\npost = lik_loaded * 0.05 / (lik_loaded * 0.05 + lik_fair * 0.95)",
                 """assert 0 < post < 1, "a probability is between 0 and 1"
                 odds = post / (1 - post)
                 assert abs(odds - (0.05 / 0.95) * (0.5 / (1 / 6)) ** 4) < 1e-9, "posterior odds = prior odds x likelihood ratio"
                 print("Ex 1.2 passed")"""),
        Exercise("Ex 1.3", "★★☆", "Pseudocounts for leghaemoglobin composition",
                 "LGB2_LUPLU is the most distant of the six globins; some residues are absent from it.",
                 "Count residues of `globins[names[4]]` into `counts` (all 20 amino acids, zeros included) and compute `p_w`, the probability of W with one pseudocount per amino acid.",
                 "a small positive number; with zero W counts it equals 1/(N + 20).",
                 "lgb2 = globins[names[4]]\ncounts = {a: lgb2.count(a) for a in AMINO}\np_w = ...",
                 "lgb2 = globins[names[4]]\ncounts = {a: lgb2.count(a) for a in AMINO}\np_w = (counts['W'] + 1) / (sum(counts.values()) + 20)",
                 """assert len(counts) == 20, "counts must have all 20 amino acids"
                 N = sum(counts.values())
                 assert abs(p_w * (N + 20) - (counts["W"] + 1)) < 1e-9, "use (n_W + 1) / (N + 20)"
                 print("Ex 1.3 passed")"""),
        Exercise("Ex 1.4", "★★☆", "Train a Markov chain on the globin coding sequence",
                 "Coding DNA has its own dinucleotide preferences; CYCS mRNA is a convenient example.",
                 "Train `chain` on the CYCS mRNA sequence (file `cycs_human_mrna.fasta`) with `train_markov_chain`. Store P(G | C) in `p_cg`.",
                 "every row of `chain` sums to 1.",
                 "mrna = next(iter(read_fasta(DATA_DIR / 'sequences' / 'cycs_human_mrna.fasta').values()))\nchain = ...\np_cg = ...",
                 "mrna = next(iter(read_fasta(DATA_DIR / 'sequences' / 'cycs_human_mrna.fasta').values()))\nchain = train_markov_chain([mrna])\np_cg = chain['C']['G']",
                 """assert all(abs(sum(chain[s].values()) - 1) < 1e-9 for s in "ACGT"), "rows must sum to 1"
                 assert 0 < p_cg < 0.5 and p_cg == chain["C"]["G"], "p_cg should be chain['C']['G']"
                 print("Ex 1.4 passed")"""),
        Exercise("Ex 1.5", "★★☆", "Log-odds of a short sequence by hand",
                 "Durbin's CpG example scores a sequence by summing beta values.",
                 "Given the two toy chains below, compute `s`, the total (not per-base) log2-odds of `x = 'CGCG'` under `plus` versus `minus` — three transitions.",
                 "a positive number (CG and GC are both enriched in `plus`).",
                 "plus = {'C': {'A': .1, 'C': .3, 'G': .4, 'T': .2}, 'G': {'A': .2, 'C': .4, 'G': .3, 'T': .1}}\nminus = {'C': {'A': .3, 'C': .3, 'G': .1, 'T': .3}, 'G': {'A': .3, 'C': .2, 'G': .3, 'T': .2}}\nx = 'CGCG'\ns = 0.0\nfor a, b in zip(x, x[1:]):\n    s += ...",
                 "plus = {'C': {'A': .1, 'C': .3, 'G': .4, 'T': .2}, 'G': {'A': .2, 'C': .4, 'G': .3, 'T': .1}}\nminus = {'C': {'A': .3, 'C': .3, 'G': .1, 'T': .3}, 'G': {'A': .3, 'C': .2, 'G': .3, 'T': .2}}\nx = 'CGCG'\ns = 0.0\nfor a, b in zip(x, x[1:]):\n    s += math.log2(plus[a][b] / minus[a][b])",
                 """assert abs(s - (2 * math.log2(4) + math.log2(2))) < 1e-9, "sum log2(plus/minus) over CG, GC, CG"
                 print("Ex 1.5 passed")"""),
        Exercise("Ex 1.6", "★★★", "Where would an island caller draw a boundary?",
                 "The HOXA cluster contains CpG islands next to non-island DNA.",
                 "Train `plus` and `minus` as in U01_C3 (provided). Score 100-bp windows (step 50) across the first 20 kb of the HOXA region and store the start positions of windows scoring > 0.2 bits/base in `hot`.",
                 "a non-empty list of positions; most should fall inside annotated islands.",
                 r"""import csv
                 hox = next(iter(read_fasta(DATA_DIR / "genomic" / "hoxa_cluster_hg38.fasta").values()))
                 with open(DATA_DIR / "genomic" / "hoxa_cluster_cpg_islands_hg38.tsv") as fh:
                     isl = [(int(r["local_start"]), int(r["local_end"])) for r in csv.DictReader(fh, delimiter="\t")]
                 inside = [hox[a:b] for a, b in isl]
                 outside = [hox[a:b] for a, b in zip([0] + [e for _, e in isl], [s for s, _ in isl] + [len(hox)]) if b > a]
                 plus, minus = train_markov_chain(inside), train_markov_chain(outside)
                 hot = []
                 for p in range(0, 20000 - 100, 50):
                     ...""",
                 r"""import csv
                 hox = next(iter(read_fasta(DATA_DIR / "genomic" / "hoxa_cluster_hg38.fasta").values()))
                 with open(DATA_DIR / "genomic" / "hoxa_cluster_cpg_islands_hg38.tsv") as fh:
                     isl = [(int(r["local_start"]), int(r["local_end"])) for r in csv.DictReader(fh, delimiter="\t")]
                 inside = [hox[a:b] for a, b in isl]
                 outside = [hox[a:b] for a, b in zip([0] + [e for _, e in isl], [s for s, _ in isl] + [len(hox)]) if b > a]
                 plus, minus = train_markov_chain(inside), train_markov_chain(outside)
                 hot = []
                 for p in range(0, 20000 - 100, 50):
                     if markov_log_odds(hox[p:p + 100], plus, minus) > 0.2:
                         hot.append(p)""",
                 """assert isinstance(hot, list) and len(hot) > 0, "hot should be a non-empty list of window starts"
                 frac = sum(any(a - 100 <= p <= b for a, b in isl) for p in hot) / len(hot)
                 print(f"{len(hot)} hot windows, {frac:.0%} overlap an annotated island")
                 assert frac > 0.6, "most high-scoring windows should overlap annotated islands"
                 print("Ex 1.6 passed")"""),
    ]
    refl = """
    1. Ex 1.2 used a prior of 0.05. How many sixes in a row would you need with a prior of 0.001 before P(loaded) > 0.5? Reason with odds, not by trial.
    2. Why is it misleading to test the CpG model on the islands used to train it?
    3. The window scan cannot report island boundaries precisely. What extra ingredient does a hidden Markov model add?
    """
    return build_practice("U01_P", "Probability and Markov Chains", 1, "Lectures L1–L3, Practicals S2–S3",
                          "U01_C1, U01_C2, U01_C3", intro, ex, refl)


def quiz():
    Q = [
        Question("q1", "Two proteins share 25 % identity over 150 residues. Which statement is correct?<br>(a) They are 25 % homologous (b) They cannot be homologous (c) They must have the same structure (d) Homology is a yes/no inference about common ancestry; 25 % identity is evidence that needs a significance test",
                 "d", "L1; U01_C1 §5", "LO1"),
        Question("q2", "Which pair are paralogues?<br>(a) human HBA and human HBB (b) human HBB and mouse Hbb (c) human CYCS and yeast CYC1 (d) human HBB and sickle-cell HBB",
                 "a", "L1", "LO1"),
        Question("q3", "P(D | loaded) = 0.125 and P(D | fair) = 0.0046 for three sixes. With a 1 % prior on the loaded die, P(loaded | D) is closest to<br>(a) 0.96 (b) 0.50 (c) 0.21 (d) 0.01",
                 "c", "U01_C2 §3", "LO1"),
        Question("q4", "Why add pseudocounts when estimating residue probabilities from 10 sequences?<br>(a) To make the estimate unbiased (b) So that residues not yet observed do not get probability zero (c) To speed up the calculation (d) Because ML estimates do not sum to 1",
                 "b", "U01_C2 §4", "LO1"),
        Question("q5", "A first-order Markov chain over DNA has how many free transition parameters (each row must sum to 1)?<br>(a) 4 (b) 16 (c) 12 (d) 64",
                 "c", "L3; U01_C3 §3", "LO1"),
        Question("q6", "A positive log-odds score S = log2 P(x|M)/P(x|R) means<br>(a) M explains x better than R does (b) x is certainly from M (c) P(M | x) > 0.5 regardless of priors (d) the alignment is significant",
                 "a", "U01_C2 §5", "LO1"),
        Question("q7", "The table printed below is the CpG-island (+) transition table from U01_C3. Which transition shows the largest difference between the island and non-island models? Answer as two letters, e.g. `AT`.",
                 "cg", "U01_C3 §3", "LO1", section="B",
                 shown_code='''print("+ model row C:  A 0.155  C 0.364  G 0.272  T 0.209")
print("- model row C:  A 0.296  C 0.329  G 0.079  T 0.296")'''),
        Question("q8", "Below is the output of a window scan. What fraction of windows in the beta-globin locus score above zero? Give a percentage rounded to one decimal place (number only).",
                 1.1, "U01_C3 §5", "LO1", section="B",
                 shown_code='print("windows: 748 | positive: 8 | max: 0.216")',
                 student_answer='frac = ...          # percentage of positive windows\ncheck("q8", round(frac, 1) if frac is not ... else "")     # LO1',
                 key_answer='frac = 100 * 8 / 748\ncheck("q8", round(frac, 1))     # LO1'),
        Question("q9", "Compute P(loaded | ten sixes) with prior 0.01, P(6|loaded) = 0.5, P(6|fair) = 1/6. Round to 3 decimal places.",
                 0.998, "U01_C2 §3", "LO1", section="C",
                 student_answer='p = ...\ncheck("q9", round(p, 3) if p is not ... else "")     # LO1',
                 key_answer='lf, ll = (1/6) ** 10, 0.5 ** 10\np = ll * 0.01 / (ll * 0.01 + lf * 0.99)\ncheck("q9", round(p, 3))     # LO1'),
        Question("q10", "HBA_HUMAN (142 residues) contains 1 Cys. Give the Cys probability with one pseudocount per amino acid (20 amino acids), rounded to 4 decimal places.",
                 0.0123, "U01_C2 §4", "LO1", section="C",
                 student_answer='p_c = ...\ncheck("q10", round(p_c, 4) if p_c is not ... else "")     # LO1',
                 key_answer='p_c = (1 + 1) / (142 + 20)\ncheck("q10", round(p_c, 4))     # LO1'),
    ]
    return build_quiz("U01_Q", "Introduction", 1, "Lectures L1–L3", "U01_C1–C3, U01_P", Q)


def generate():
    UDIR.mkdir(parents=True, exist_ok=True)
    out = []
    for name, nb in (("U01_C1_Python_for_Sequence_Analysis", c1()), ("U01_C2_Probabilistic_Models", c2()),
                     ("U01_C3_Markov_Chains_and_CpG_Islands", c3())):
        save(nb, UDIR / f"{name}.ipynb", clear=True); out.append(UDIR / f"{name}.ipynb")
    s, k = practice()
    save(s, UDIR / "U01_P_Probability_and_Markov_Chains.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U01_P_Probability_and_Markov_Chains_Solutions.ipynb", clear=True)
    s, k = quiz()
    save(s, UDIR / "U01_Q_Introduction.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U01_Q_Introduction_Key.ipynb", clear=True)
