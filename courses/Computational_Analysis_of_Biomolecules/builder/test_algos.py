"""
test_algos.py - check every implementation in algos.py against Biopython or brute force.

Run from the course folder:  python -m pytest -q builder/test_algos.py
"""

import math
import random
import sys
from pathlib import Path

import numpy as np
import pytest
from Bio import Phylo
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import algos as A  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "data"
B62 = substitution_matrices.load("BLOSUM62")
SEQS = A.read_fasta(DATA / "sequences" / "globins_durbin6.fasta")
NAMES = list(SEQS)
HBA, HBB, LGB2 = SEQS[NAMES[0]], SEQS[NAMES[1]], SEQS[NAMES[4]]


def aligner(mode, open_, ext):
    al = PairwiseAligner()
    al.substitution_matrix = B62
    al.mode = mode
    al.open_gap_score = open_
    al.extend_gap_score = ext
    return al


@pytest.mark.parametrize("x,y", [("HEAGAWGHEE", "PAWHEAE"), (HBA[:60], HBB[:60]), (HBA, LGB2)])
def test_nw_sw_linear(x, y):
    s, _, ax, ay = A.needleman_wunsch(x, y, B62, -8)
    assert s == aligner("global", -8, -8).score(x, y)
    assert A.alignment_score(ax, ay, B62, -8) == s
    assert ax.replace("-", "") == x and ay.replace("-", "") == y
    s2, _, lx, ly, _ = A.smith_waterman(x, y, B62, -8)
    assert s2 == aligner("local", -8, -8).score(x, y)
    assert A.alignment_score(lx, ly, B62, -8) == s2


@pytest.mark.parametrize("x,y", [("HEAGAWGHEE", "PAWHEAE"), (HBA, HBB), (HBA, LGB2)])
def test_gotoh(x, y):
    assert A.gotoh(x, y, B62, -11, -1) == aligner("global", -11, -1).score(x, y)
    assert A.gotoh(x, y, B62, -11, -1, local=True) == aligner("local", -11, -1).score(x, y)
    assert A.gotoh(x, y, B62, -12, -2) == aligner("global", -12, -2).score(x, y)


def test_overlap():
    x, y = HBA[:50], HBA[20:90]
    al = aligner("global", -8, -8)
    al.end_gap_score = 0
    assert A.overlap_alignment(x, y, B62, -8) == al.score(x, y)


def test_banded_and_hirschberg():
    full = A.needleman_wunsch(HBA, HBB, B62, -8)[0]
    assert A.banded_global(HBA, HBB, B62, -8, 30) == full
    assert A.banded_global(HBA, HBB, B62, -8, 2) <= full
    ax, ay = A.hirschberg(HBA, HBB, B62, -8)
    assert ax.replace("-", "") == HBA and ay.replace("-", "") == HBB
    assert A.alignment_score(ax, ay, B62, -8) == full
    ax, ay = A.hirschberg(HBA, LGB2, B62, -8)
    assert A.alignment_score(ax, ay, B62, -8) == A.needleman_wunsch(HBA, LGB2, B62, -8)[0]


def test_repeated_matches_toy():
    # Durbin Fig 2.7 setting (BLOSUM50, gap -8, T = 20): two matches, AWGHE/AW-HE (28) and HEA/HEA (21),
    # each counts score - T, total (28 - 20) + (21 - 20) = 9
    B50 = substitution_matrices.load("BLOSUM50")
    assert A.repeated_matches("HEAGAWGHEE", "PAWHEAE", B50, -8, 20) == 9


def test_durbin_fig_2_5():
    B50 = substitution_matrices.load("BLOSUM50")
    assert A.needleman_wunsch("HEAGAWGHEE", "PAWHEAE", B50, -8)[0] == 1
    assert A.smith_waterman("HEAGAWGHEE", "PAWHEAE", B50, -8)[0] == 28


def test_karlin_lambda_blosum62():
    freqs = A.background_frequencies(list(SEQS.values()))
    assert A.expected_score(B62, freqs) < 0
    lam = A.karlin_lambda(B62, freqs)
    tot = sum(freqs[a] * freqs[b] * math.exp(lam * B62[a][b]) for a in freqs for b in freqs)
    assert abs(tot - 1) < 1e-9 and 0.2 < lam < 0.5


def test_hmm_vs_bruteforce():
    states = ("F", "L")
    start = {"F": 0.5, "L": 0.5}
    trans = {"F": {"F": 0.95, "L": 0.05}, "L": {"F": 0.1, "L": 0.9}}
    emit = {"F": {str(i): 1 / 6 for i in range(1, 7)},
            "L": {**{str(i): 0.1 for i in range(1, 6)}, "6": 0.5}}
    obs = "3166626"
    tot, best, best_p = A.brute_force_hmm(obs, states, start, trans, emit)
    lp, path = A.viterbi(obs, states, start, trans, emit)
    assert path == best and abs(math.exp(lp) - best_p) < 1e-15
    lf, _ = A.forward(obs, states, start, trans, emit)
    assert abs(math.exp(lf) - tot) < 1e-15
    post = A.posterior(obs, states, start, trans, emit)
    assert all(abs(sum(p.values()) - 1) < 1e-9 for p in post)
    # Baum-Welch never decreases the likelihood
    s0, t0, e0 = start, trans, emit
    s1, t1, e1, ll0 = A.baum_welch_step([obs, "1234566"], states, "123456", s0, t0, e0)
    _, _, _, ll1 = A.baum_welch_step([obs, "1234566"], states, "123456", s1, t1, e1)
    assert ll1 >= ll0 - 1e-9


def test_msa3_vs_sp():
    x, y, z = "HEAGAW", "PAWHEA", "HEAWGH"
    s, rows = A.msa3_dp(x, y, z, B62, -8)
    assert [r.replace("-", "") for r in rows] == [x, y, z]
    assert abs(A.sum_of_pairs(rows, B62, -8) - s) < 1e-9
    prog = A.progressive_msa({"x": x, "y": y, "z": z}, B62, -8)
    assert A.sum_of_pairs([prog["x"], prog["y"], prog["z"]], B62, -8) <= s + 1e-9


def test_progressive_preserves_sequences():
    sub = {k: SEQS[k] for k in NAMES[:4]}
    out = A.progressive_msa(sub, B62, -8)
    assert all(out[k].replace("-", "") == sub[k] for k in sub)
    assert len({len(v) for v in out.values()}) == 1


def test_nj_matches_biopython():
    rows = A.read_fasta(DATA / "alignments" / "cytc_orthologues_clustalo.afa")
    names, D = A.distance_matrix(rows, lambda p: p)
    mine = A.parse_newick(A.neighbor_joining(names, D))
    lower = [[D[i][j] for j in range(i + 1)] for i in range(len(names))]
    bt = DistanceTreeConstructor().nj(DistanceMatrix(names, lower))
    from io import StringIO
    h = StringIO()
    Phylo.write(bt, h, "newick")
    theirs = A.parse_newick(h.getvalue())
    assert A.robinson_foulds(mine, theirs) == 0


def test_tree_enumeration_and_fitch():
    for n, count in [(4, 3), (5, 15), (6, 105)]:
        names = [f"t{i}" for i in range(n)]
        trees = A.all_unrooted_trees(names)
        assert len(trees) == count
        assert len({frozenset(A.splits(t)) for t in trees}) == count
    tree = (("A", "B"), ("C", "D"))
    assert A.fitch(tree, {"A": "G", "B": "G", "C": "T", "D": "T"})[0] == 1
    assert A.fitch(tree, {"A": "G", "B": "T", "C": "G", "D": "T"})[0] == 2
    unit = {a: {b: (0 if a == b else 1) for b in "ACGT"} for a in "ACGT"}
    for st in ({"A": "G", "B": "T", "C": "G", "D": "T"}, {"A": "A", "B": "C", "C": "G", "D": "T"}):
        assert min(A.sankoff(tree, st, "ACGT", unit).values()) == A.fitch(tree, st)[0]


def test_nussinov():
    n, db, _ = A.nussinov("GGGAAAUCC", min_loop=3)
    assert n == 3
    # brute force on short random sequences
    rng = random.Random(1)
    for _ in range(20):
        s = "".join(rng.choice("ACGU") for _ in range(12))
        n, db, _ = A.nussinov(s)
        assert n == len(A.dotbracket_pairs(db))
        assert n == _brute_max_pairs(s, 3)


def _brute_max_pairs(s, h):
    from functools import lru_cache

    @lru_cache(None)
    def best(i, j):
        if j - i <= h:
            return 0
        b = best(i + 1, j)
        for k in range(i + h + 1, j + 1):
            if A.can_pair(s[i], s[k]):
                b = max(b, 1 + best(i + 1, k - 1) + (best(k + 1, j) if k < j else 0))
        return b
    return best(0, len(s) - 1)


def test_blosum_from_alignment_runs():
    rows = ["ACDEFGHIK", "ACDEFGHIK", "ACDQFGHLK", "SCDEWGHIK"]
    sc, q, p = A.blosum_from_alignment(rows, cluster_identity=0.95)
    assert abs(sum(q.values()) - 1) < 1e-9 and abs(sum(p.values()) - 1) < 1e-9
