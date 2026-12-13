"""unit04.py - Unit 4 notebooks: phylogenetic trees."""

import nbformat as nbf

from .common import (NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice, build_quiz, code, header, md,
                     save, setup, src)

UNIT = 4
UDIR = NOTEBOOKS_DIR / UNITS[UNIT][0]

LOAD = '''
import math
import random
import io
import numpy as np
import pandas as pd
from Bio import Phylo

def read_fasta(path):
    """Return a dict {name: sequence} from a FASTA file (name = first word of the header)."""
    seqs, name = {}, None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:].split()[0]; seqs[name] = []
            elif name is not None and line:
                seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}

cyt = read_fasta(DATA_DIR / "alignments" / "cytc_orthologues_clustalo.afa")
print(len(cyt), "cytochrome c sequences,", len(next(iter(cyt.values()))), "alignment columns (Clustal Omega)")
'''


def show_tree_cell(var="nj"):
    return f'''
tree = Phylo.read(io.StringIO({var}), "newick")
tree.root_with_outgroup("CYC_EUGGR")
tree.ladderize()
Phylo.draw_ascii(tree)
'''


# --------------------------------------------------------------------------------------------- C1
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U04_C1", "Distances and Neighbour Joining", 4, "Course", 45, "★★☆",
               "Lectures L20–L22, Practical S11 (Part B)", "U02_C6, U03_C2"),
        md("""
        ## 1. What you will learn
        - **Compute** p-distances and correct them for multiple substitutions (Poisson, Kimura) [LO5].
        - **Build** a tree by UPGMA and by neighbour joining, and explain why NJ does not assume a clock [LO5].
        - **Check** our NJ against Biopython's and compare it with the PhyML maximum-likelihood tree from Practical S12 [LO5, LO7].
        """),
        md("""
        ## 2. Biological question
        Cytochrome c is a classic molecular clock protein: Fitch & Margoliash built one of the first molecular phylogenies from it in 1967. Our 19 sequences span mammals, birds, a reptile, a fish, insects, fungi, plants, a slime mould and *Euglena*. Human and horse differ at 12 of 105 aligned positions; human and yeast at 39 of 104. How do we turn such counts into a tree?
        """),
        setup("U04_C1", LOAD),
        md("""
        ## 3. Concept 1 — Observed and corrected distances
        The p-distance counts differences per compared site. Over long times one site can change several times, so p underestimates the number of substitutions. Corrections:
        - Poisson: $d = -\\ln(1-p)$
        - Kimura (1983) for proteins: $d = -\\ln(1 - p - 0.2p^2)$
        """),
        code(src("p_distance", "poisson_distance", "kimura_protein_distance") + '''


hu = cyt["CYC_HUMAN"]
rows = []
for other in ("CYC_MACMU", "CYC_HORSE", "CYC_CHICK", "CYC_KATPE", "CYC2_DROME", "CYC1_YEAST", "CYC_WHEAT"):
    p = p_distance(hu, cyt[other])
    rows.append({"human vs": other, "p": round(p, 3), "Poisson": round(poisson_distance(p), 3),
                 "Kimura": round(kimura_protein_distance(p), 3)})
print(pd.DataFrame(rows).to_string(index=False))
'''),
        md("""
        For close pairs the three agree; for human vs yeast (p = 0.375) the corrected distances are 25–40 % larger.

        **Try it.** At what p does the Kimura formula break down (argument of the log reaches 0)? Solve 1 – p – 0.2p² = 0.

        ## 4. Concept 2 — UPGMA assumes a molecular clock
        UPGMA joins the closest clusters and places every leaf at the same distance from the root. If some lineages evolve faster, it can join the wrong pairs.
        """),
        code(src("distance_matrix", "upgma") + '''


names, D = distance_matrix(cyt)
up = upgma(names, D)
'''),
        code(show_tree_cell("up")),
        md("""
        ## 5. Concept 3 — Neighbour joining
        NJ (Saitou & Nei 1987) picks the pair i, j minimising $Q(i,j) = (n-2)d_{ij} - r_i - r_j$ with $r_i = \\sum_k d_{ik}$. Subtracting the row sums corrects for lineages that are long overall, so NJ recovers additive trees without a clock. It returns an unrooted tree; we root it on *Euglena* only for display.
        """),
        code(src("neighbor_joining") + '''


nj = neighbor_joining(names, D)
'''),
        code(show_tree_cell("nj")),
        md("""
        **Python note.** `Phylo.read(io.StringIO(text), "newick")` reads a tree from a string; `io.StringIO` makes a string behave like an open file.

        ## 6. Check against Biopython and compare with PhyML
        Biopython's `DistanceTreeConstructor` implements NJ too. The Robinson–Foulds (RF) distance counts splits present in one tree but not the other (0 = same topology).
        """),
        code(src("parse_newick", "leaves", "splits", "robinson_foulds") + '''


from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor
lower = [[D[i][j] for j in range(i + 1)] for i in range(len(names))]
bio_nj = DistanceTreeConstructor().nj(DistanceMatrix(names, lower))
buf = io.StringIO(); Phylo.write(bio_nj, buf, "newick")
print("RF(our NJ, Biopython NJ) =", robinson_foulds(parse_newick(nj), parse_newick(buf.getvalue())))
phyml = open(DATA_DIR / "expected" / "cytc_phyml_tree.txt").read()
print("RF(our NJ, PhyML LG ML tree) =", robinson_foulds(parse_newick(nj), parse_newick(phyml)),
      "of a maximum", 2 * (len(names) - 3))
print("RF(UPGMA, PhyML) =", robinson_foulds(parse_newick(up), parse_newick(phyml)))
'''),
        md("""
        Our NJ and Biopython's agree exactly. NJ and the PhyML maximum-likelihood tree (PhyML 3.3, LG model, Practical S12) share most splits; the differences sit on short internal branches with low bootstrap support (next notebooks).

        **Common mistakes**
        - Reading branch order on the page as meaningful: rotating children around a node changes nothing.
        - Rooting an NJ tree at its midpoint without saying so; the root is an extra assumption.

        ## 7. Summary
        - p underestimates change; Poisson and Kimura corrections grow as p rises.
        - UPGMA assumes a clock; NJ does not and is exact for additive distances.
        - RF distance compares topologies.

        ## 8. Next
        `U04_C2_Parsimony`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C2
def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U04_C2", "Parsimony", 4, "Course", 40, "★★☆", "Lecture L23, Practical S11 (Part B)", "U04_C1"),
        md("""
        ## 1. What you will learn
        - **Count** the minimum number of changes on a given tree with Fitch's algorithm, and with weighted costs (Sankoff) [LO5].
        - **Enumerate** every unrooted tree for a few taxa and find the most parsimonious one [LO5].
        - **Explain** why exhaustive search is impossible for 19 taxa [LO5].
        """),
        md("""
        ## 2. Biological question
        Parsimony prefers the tree that explains the data with the fewest substitutions. For five vertebrate and insect cytochromes c — human, horse, chicken, tuna and *Drosophila* — which of the 15 possible unrooted trees needs the fewest changes, and does it match the accepted relationships?
        """),
        setup("U04_C2", LOAD),
        md("""
        ## 3. Concept 1 — Fitch's algorithm for one site
        Work up from the leaves: a node's set is the intersection of its children's sets if that is non-empty; otherwise their union, and one change is counted (Durbin §7.4).
        """),
        code(src("fitch") + '''


tree = (("A_human", "B_horse"), ("C_chick", "D_tuna"))
site = {"A_human": "K", "B_horse": "K", "C_chick": "R", "D_tuna": "R"}
print("changes:", fitch(tree, site))
site2 = {"A_human": "K", "B_horse": "R", "C_chick": "K", "D_tuna": "R"}
print("changes:", fitch(tree, site2))
'''),
        md("""
        **Try it.** For site2, which tree of the four taxa would need only one change?

        ## 4. Concept 2 — Weighted parsimony (Sankoff)
        If some changes are more costly than others (e.g. transversions vs transitions in DNA), Sankoff's DP keeps, for each node and state, the minimal cost of the subtree.
        """),
        code(src("sankoff") + '''


cost = {a: {b: (0 if a == b else (1 if {a, b} in ({"A", "G"}, {"C", "T"}) else 2)) for b in "ACGT"} for a in "ACGT"}
dna_tree = (("s1", "s2"), ("s3", "s4"))
cols = {"s1": "A", "s2": "G", "s3": "C", "s4": "C"}
res = sankoff(dna_tree, cols, "ACGT", cost)
print({a: v for a, v in res.items()}, "-> minimum", min(res.values()))
print("Fitch (all changes cost 1):", fitch(dna_tree, cols)[0])
'''),
        md("""
        ## 5. Concept 3 — Search over all trees
        """),
        code(src("parsimony_score", "all_unrooted_trees") + '''


five = {k: cyt[k] for k in ("CYC_HUMAN", "CYC_HORSE", "CYC_CHICK", "CYC_KATPE", "CYC2_DROME")}
keep = [c for c in range(len(cyt["CYC_HUMAN"])) if all(v[c] != "-" for v in five.values())]
five = {k: "".join(v[c] for c in keep) for k, v in five.items()}
trees = all_unrooted_trees(list(five))
scored = sorted((parsimony_score(t, five), str(t)) for t in trees)
print(len(trees), "unrooted trees for 5 taxa;", len(keep), "gap-free columns")
for s, t in scored[:4]:
    print(s, t)
print("...")
print(scored[-1][0], scored[-1][1])
'''),
        md("""
        The best tree groups human with horse (mammals), then chicken, then tuna and *Drosophila* — the accepted relationships, written as an unrooted tree. Note how small the difference between best and worst is: most sites are constant or change once on every tree; only the *parsimony-informative* sites (at least two states each shared by at least two taxa) discriminate.
        """),
        code('''
        for n in (4, 5, 6, 7, 10, 19, 30):
            print(f"{n:3d} taxa: {math.prod(range(1, 2 * n - 4, 2)):.3e} unrooted trees")
        '''),
        md("""
        **Common mistakes**
        - Counting constant sites or singletons as evidence for a topology (they add the same number of changes to every tree).
        - Forgetting long-branch attraction: parsimony can group two fast-evolving lineages because parallel changes look like shared ones.

        ## 6. Compare with the tool
        PHYLIP's `protpars` and PAUP* use the same Fitch counting with heuristic tree search (stepwise addition plus branch swapping) once exhaustive search is impossible.

        ## 7. Summary
        - Fitch: intersection or union-plus-one, O(n) per site.
        - Sankoff: weighted costs by DP.
        - (2n–5)!! unrooted trees: exhaustive search ends around 10–11 taxa.

        ## 8. Next
        `U04_C3_Bootstrap_and_Tree_Comparison`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- C3
def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header("U04_C3", "Bootstrap and Tree Comparison", 4, "Course", 40, "★★★",
               "Lectures L24–L25, Practical S12 (Part B)", "U04_C1"),
        md("""
        ## 1. What you will learn
        - **Resample** alignment columns to build bootstrap replicates and count split support [LO5].
        - **Read** support values in the PhyML tree from Practical S12 [LO5, LO7].
        - **Interpret** low support and disagreements between NJ and maximum likelihood [LO5].
        """),
        md("""
        ## 2. Biological question
        The NJ and ML trees of cytochrome c agree on the mammals but differ deeper down, among fungi, plants and protists. Are those deep branches supported by the data, or would a slightly different sample of sites change them? Felsenstein's (1985) bootstrap answers by resampling columns.
        """),
        setup("U04_C3", LOAD),
        code(src("p_distance", "kimura_protein_distance", "distance_matrix", "neighbor_joining", "parse_newick",
                 "leaves", "splits", "robinson_foulds", "bootstrap_columns")),
        md("""
        ## 3. Concept 1 — Bootstrap replicates
        A replicate samples L columns with replacement from the L columns of the alignment, then rebuilds the tree with the same method. The support of a split is the percentage of replicates that contain it. 100 replicates of NJ take a few seconds.
        """),
        code('''
        names, D = distance_matrix(cyt)
        nj = neighbor_joining(names, D)
        ref = splits(parse_newick(nj))
        rng = random.Random(11)
        support = {s: 0 for s in ref}
        for _ in range(100):
            rep = bootstrap_columns(cyt, rng)
            n2, D2 = distance_matrix(rep)
            found = splits(parse_newick(neighbor_joining(n2, D2)))
            for s in ref:
                support[s] += s in found
        for s, v in sorted(support.items(), key=lambda kv: -kv[1]):
            side = sorted(s) if len(s) <= len(names) // 2 else sorted(set(names) - s)
            print(f"{v:3d}%  {', '.join(x.replace('CYC_', '').replace('CYC1_', '').replace('CYC2_', '') for x in side)}")
        '''),
        md("""
        **Python note.** A split is stored as a `frozenset` (an unchangeable set) so it can be a dictionary key; we print the smaller side.

        Human–macaque (95 %) is well supported, but the NJ tree does not recover the mammals as one group: the rattlesnake joins the primates (67 %), and the other mammals form their own group (62 %). Rattlesnake cytochrome c is unusually divergent for a reptile, a long-standing oddity of this data set. Several deep groupings have support below 50 %. A second surprise: *Arabidopsis* groups with *Neurospora* (a fungus) with high support in NJ. PhyML puts them together too (support 73). A plant with a fungus contradicts everything else we know; a well-supported but wrong split can come from a single short protein, compositional bias, or alignment error. Bootstrap measures sampling variation of the sites, not whether the model is right.

        ## 4. Concept 2 — Support values in the PhyML tree
        PhyML writes bootstrap support as labels on internal nodes.
        """),
        code('''
        ml = Phylo.read(DATA_DIR / "expected" / "cytc_phyml_tree.txt", "newick")
        ml.root_with_outgroup("CYC_EUGGR"); ml.ladderize()
        Phylo.draw_ascii(ml)
        sup = [c.confidence for c in ml.get_nonterminals() if c.confidence is not None]
        print("internal branches with support:", len(sup), "| >= 70:", sum(s >= 70 for s in sup), "| < 50:", sum(s < 50 for s in sup))
        stats = open(DATA_DIR / "expected" / "cytc_phyml_stats.txt").read()
        print([l.strip() for l in stats.splitlines() if "Log-likelihood" in l or "Model of amino" in l])
        print("RF(NJ, PhyML) =", robinson_foulds(parse_newick(nj), parse_newick(open(DATA_DIR / "expected" / "cytc_phyml_tree.txt").read())))
        '''),
        md("""
        **Try it.** Find the splits that differ between the NJ and PhyML trees (`splits(...) ^ splits(...)`). What is their NJ bootstrap support?

        **Common mistakes**
        - Reading 70 % bootstrap support as a 70 % probability that the clade is true.
        - Comparing support values from different methods (bootstrap, aLRT, posterior probabilities) as if they were on one scale.

        ## 5. Summary
        - Bootstrap: resample columns, rebuild, count splits.
        - High support = robust to resampling sites, not proof of correctness.
        - Trees from different methods agree on well-supported splits and differ on poorly supported ones.

        ## 6. Next
        `U04_P_Phylogenetic_Trees`, then `U04_Q_Phylogenetic_Trees`.
        """),
    ]
    return nb


# --------------------------------------------------------------------------------------------- P
def practice():
    intro = [code(r'''
import math
def fitch(tree, states):
    """Fitch small parsimony for one site on a rooted binary tree of nested tuples."""
    if isinstance(tree, str):
        return 0, {states[tree]}
    cl, sl = fitch(tree[0], states)
    cr, sr = fitch(tree[1], states)
    return (cl + cr, sl & sr) if sl & sr else (cl + cr + 1, sl | sr)
''')]
    ex = [
        Exercise("Ex 4.1", "★☆☆", "p-distance",
                 "Human and horse cytochrome c differ at a dozen positions.",
                 "Compute `p` for the aligned fragments below, skipping columns where either has a gap.",
                 "differences / compared sites.",
                 "a = 'GDVEKGKKIFVQKCAQCHTVEK'\nb = 'GDVEKGKKIFVQKCAQCHTVEK'.replace('VQ', 'IQ', 1).replace('TVEK', 'TV-K')\np = ...",
                 "a = 'GDVEKGKKIFVQKCAQCHTVEK'\nb = 'GDVEKGKKIFVQKCAQCHTVEK'.replace('VQ', 'IQ', 1).replace('TVEK', 'TV-K')\npairs = [(x, y) for x, y in zip(a, b) if x != '-' and y != '-']\np = sum(x != y for x, y in pairs) / len(pairs)",
                 """assert abs(p - 1 / 21) < 1e-12, "one difference over 21 gap-free columns"
                 print("Ex 4.1 passed")"""),
        Exercise("Ex 4.2", "★☆☆", "Correct for multiple hits",
                 "Human vs yeast cytochrome c: p = 0.375.",
                 "Compute the Poisson distance `d_pois` and the Kimura distance `d_kim`.",
                 "about 0.470 and 0.516.",
                 "p = 0.375\nd_pois = ...\nd_kim = ...",
                 "p = 0.375\nd_pois = -math.log(1 - p)\nd_kim = -math.log(1 - p - 0.2 * p * p)",
                 """assert abs(d_pois - 0.4700) < 1e-3 and abs(d_kim - 0.5164) < 1e-3, "use -ln(1-p) and -ln(1-p-0.2p^2)"
                 print("Ex 4.2 passed")"""),
        Exercise("Ex 4.3", "★★☆", "One step of neighbour joining",
                 "NJ chooses the pair that minimises Q, not the closest pair.",
                 "For the 4-taxon additive matrix below, compute the Q matrix entries for all pairs and store the chosen pair as a sorted tuple in `pair`.",
                 "a tuple of two names.",
                 """names = ["A", "B", "C", "D"]
                 D = {("A","B"): 3, ("A","C"): 4, ("A","D"): 7, ("B","C"): 5, ("B","D"): 8, ("C","D"): 7}
                 d = lambda x, y: 0 if x == y else D.get((x, y), D.get((y, x)))
                 n = 4
                 r = {x: sum(d(x, y) for y in names) for x in names}
                 Q = {}
                 for i in range(n):
                     for j in range(i + 1, n):
                         Q[(names[i], names[j])] = ...
                 pair = ...""",
                 """names = ["A", "B", "C", "D"]
                 D = {("A","B"): 3, ("A","C"): 4, ("A","D"): 7, ("B","C"): 5, ("B","D"): 8, ("C","D"): 7}
                 d = lambda x, y: 0 if x == y else D.get((x, y), D.get((y, x)))
                 n = 4
                 r = {x: sum(d(x, y) for y in names) for x in names}
                 Q = {}
                 for i in range(n):
                     for j in range(i + 1, n):
                         Q[(names[i], names[j])] = (n - 2) * d(names[i], names[j]) - r[names[i]] - r[names[j]]
                 pair = tuple(sorted(min(Q, key=Q.get)))""",
                 """best = min(Q.values())
                 assert Q[pair] == best, "pick the pair with the smallest Q"
                 assert all(Q[k] == (n - 2) * d(*k) - r[k[0]] - r[k[1]] for k in Q), "Q(i,j) = (n-2) d_ij - r_i - r_j"
                 print("Q =", Q, "-> join", pair)
                 print("Ex 4.3 passed")"""),
        Exercise("Ex 4.4", "★★☆", "Fitch on a whole alignment",
                 "The parsimony length of a tree is the sum over sites.",
                 "Compute `length` of the tree ((human, chimp), (mouse, rat)) for the four short sequences.",
                 "an integer.",
                 """seqs = {"human": "AKVGT", "chimp": "AKVGS", "mouse": "SRIGT", "rat": "SRLGT"}
                 tree = (("human", "chimp"), ("mouse", "rat"))
                 length = ...""",
                 """seqs = {"human": "AKVGT", "chimp": "AKVGS", "mouse": "SRIGT", "rat": "SRLGT"}
                 tree = (("human", "chimp"), ("mouse", "rat"))
                 length = sum(fitch(tree, {k: v[c] for k, v in seqs.items()})[0] for c in range(5))""",
                 """assert length == 1 + 1 + 2 + 0 + 1, "sum the Fitch count over the 5 sites"
                 print("Ex 4.4 passed")"""),
        Exercise("Ex 4.5", "★★☆", "How many trees?",
                 "Exhaustive search is limited by the number of trees.",
                 "Compute `n_unrooted` for 12 taxa, (2n–5)!!, and `n_rooted` = (2n–3)!!.",
                 "integers.",
                 "n = 12\nn_unrooted = ...\nn_rooted = ...",
                 "n = 12\nn_unrooted = math.prod(range(1, 2 * n - 4, 2))\nn_rooted = math.prod(range(1, 2 * n - 2, 2))",
                 """assert n_unrooted == 654729075 and n_rooted == 13749310575, "double factorial of odd numbers"
                 print("Ex 4.5 passed")"""),
        Exercise("Ex 4.6", "★★★", "A bootstrap replicate by hand",
                 "Bootstrap support comes from resampling columns.",
                 "With the given random column indices, build the replicate alignment `rep` (dict name → string) from `seqs` of Ex 4.4.",
                 "each row has 5 characters taken from columns idx.",
                 "idx = [4, 0, 0, 3, 2]\nrep = ...",
                 "idx = [4, 0, 0, 3, 2]\nrep = {k: ''.join(v[i] for i in idx) for k, v in seqs.items()}",
                 """assert rep == {"human": "TAAGV", "chimp": "SAAGV", "mouse": "TSSGI", "rat": "TSSGL"}, "take columns in the order of idx"
                 print("Ex 4.6 passed")"""),
    ]
    refl = """
    1. NJ chose the pair with the smallest Q in Ex 4.3. Was it also the pair with the smallest distance? Why might they differ?
    2. Which of the five sites in Ex 4.4 are parsimony-informative?
    3. The *Arabidopsis*–*Neurospora* grouping had high bootstrap support. Name two reasons a well-supported split can still be wrong.
    """
    return build_practice("U04_P", "Phylogenetic Trees", 4, "Lectures L20–L25, Practicals S11–S12",
                          "U04_C1–U04_C3", intro, ex, refl)


# --------------------------------------------------------------------------------------------- Q
def quiz():
    Q = [
        Question("q1", "UPGMA gives a wrong tree when<br>(a) distances are additive (b) the number of taxa is odd (c) lineages evolve at different rates (no molecular clock) (d) protein sequences are used",
                 "c", "U04_C1 §4", "LO5"),
        Question("q2", "The Poisson correction d = –ln(1 – p)<br>(a) accounts for multiple substitutions at the same site (b) removes gaps (c) roots the tree (d) gives the bootstrap support",
                 "a", "U04_C1 §3", "LO5"),
        Question("q3", "Fitch's algorithm at an internal node whose children have state sets {A, G} and {C}<br>(a) returns {A, G} with no change (b) returns {A, C, G} and counts one change (c) returns {} (d) counts two changes",
                 "b", "U04_C2 §3", "LO5"),
        Question("q4", "A parsimony-informative site<br>(a) is constant in all taxa (b) has one taxon different (c) has a gap (d) has at least two states each shared by at least two taxa",
                 "d", "U04_C2 §5", "LO5"),
        Question("q5", "A bootstrap support of 95 % for a clade means<br>(a) the clade is in 95 % of trees built from column-resampled alignments (b) the clade is true with probability 0.95 (c) 95 % of sites support it (d) the ML likelihood is 0.95",
                 "a", "U04_C3 §3", "LO5"),
        Question("q6", "The Robinson–Foulds distance between two trees counts<br>(a) differences in branch length (b) the number of taxa that differ (c) splits present in one tree but not the other (d) the difference in log-likelihood",
                 "c", "U04_C1 §6", "LO5"),
        Question("q7", "PhyML printed the line below for the cytochrome c alignment. Which model of amino-acid substitution was used? Answer with the model name only.",
                 "LG", "U04_C3 §4", "LO7", section="B",
                 shown_code='print(". Model of amino acids substitution:\\tLG\\n. Log-likelihood:\\t\\t\\t-1756.73700")'),
        Question("q8", "Below is part of the NJ bootstrap output for cytochrome c (100 replicates). What is the support for the split {HUMAN, MACMU}?",
                 95, "U04_C3 §3", "LO5", section="B",
                 shown_code='print(" 97%  ARATH, NEUCR\\n 95%  HUMAN, MACMU\\n 91%  ...")',
                 student_answer='support = ...\ncheck("q8", support if support is not ... else "")     # LO5',
                 key_answer='support = 95\ncheck("q8", support)     # LO5'),
        Question("q9", "Human vs yeast cytochrome c has p = 0.375. Compute the Kimura protein distance d = –ln(1 – p – 0.2p²) to 3 decimals.",
                 0.516, "U04_C1 §3", "LO5", section="C",
                 student_answer='import math\nd = ...\ncheck("q9", round(d, 3) if d is not ... else "")     # LO5',
                 key_answer='import math\np = 0.375\nd = -math.log(1 - p - 0.2 * p * p)\ncheck("q9", round(d, 3))     # LO5'),
        Question("q10", "How many unrooted binary trees exist for 8 taxa?",
                 10395, "U04_C2 §5", "LO5", section="C",
                 student_answer='n_trees = ...\ncheck("q10", n_trees if n_trees is not ... else "")     # LO5',
                 key_answer='import math\nn_trees = math.prod(range(1, 2 * 8 - 4, 2))\ncheck("q10", n_trees)     # LO5'),
    ]
    return build_quiz("U04_Q", "Phylogenetic Trees", 4, "Lectures L20–L25", "U04_C1–C3, U04_P", Q)


def generate():
    UDIR.mkdir(parents=True, exist_ok=True)
    for name, fn in (("U04_C1_Distances_and_Neighbour_Joining", c1), ("U04_C2_Parsimony", c2),
                     ("U04_C3_Bootstrap_and_Tree_Comparison", c3)):
        save(fn(), UDIR / f"{name}.ipynb", clear=True)
    s, k = practice()
    save(s, UDIR / "U04_P_Phylogenetic_Trees.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U04_P_Phylogenetic_Trees_Solutions.ipynb", clear=True)
    s, k = quiz()
    save(s, UDIR / "U04_Q_Phylogenetic_Trees.ipynb", clear=True)
    save(k, UDIR / "solutions" / "U04_Q_Phylogenetic_Trees_Key.ipynb", clear=True)
