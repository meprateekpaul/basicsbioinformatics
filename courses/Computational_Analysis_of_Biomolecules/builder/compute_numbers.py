"""
compute_numbers.py - compute every number quoted in lectures, lab keys and assessment keys.

    python builder/compute_numbers.py          # writes builder/numbers.json and prints it

The lecture and key text was written from this output; re-run after any change to data/ or algos.py
and compare.
"""

import json
import math
from collections import Counter
import random
import re
import sys
from pathlib import Path

import numpy as np
from Bio import AlignIO, Phylo
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import algos as A  # noqa: E402

DATA = HERE.parent / "data"
B62 = substitution_matrices.load("BLOSUM62")
B50 = substitution_matrices.load("BLOSUM50")
OUT = {}


def put(key, value):
    if isinstance(value, (np.floating, np.integer)):
        value = value.item()
    if isinstance(value, float):
        value = float(f"{value:.4g}") if 0 < abs(value) < 1e-2 else round(value, 4)
    OUT[key] = value


def turner():
    d = json.loads((DATA / "structures" / "turner2004_simplified.json").read_text())
    stack = {tuple(k.split("|")): v for k, v in d["stack"].items()}
    f = lambda t: [99.0 if v is None else v for v in t]  # noqa: E731
    return stack, f(d["hairpin"]), f(d["bulge"]), f(d["interior"]), d["multiloop"]


def main():
    g = A.read_fasta(DATA / "sequences" / "globins_durbin6.fasta")
    names = list(g)
    hba, hbb, myg, glb5, lgb2, glb1 = (g[n] for n in names)
    put("len_hba", len(hba)); put("len_hbb", len(hbb)); put("len_lgb2", len(lgb2))

    # ---------- Unit 1 ----------
    # Casino: P(fair | three sixes in a row), prior 0.99 fair (Durbin 1.3 style)
    fair = {str(i): 1 / 6 for i in range(1, 7)}
    loaded = {**{str(i): 0.1 for i in range(1, 6)}, "6": 0.5}
    lik = {"fair": A.dice_likelihood("666", fair), "loaded": A.dice_likelihood("666", loaded)}
    post = A.bayes_posterior({"fair": 0.99, "loaded": 0.01}, lik)
    put("casino_666_post_loaded", post["loaded"])
    lik10 = {"fair": A.dice_likelihood("6" * 10, fair), "loaded": A.dice_likelihood("6" * 10, loaded)}
    put("casino_6x10_post_loaded", A.bayes_posterior({"fair": 0.99, "loaded": 0.01}, lik10)["loaded"])
    # composition of HBA: ML vs pseudocount for tryptophan
    counts = {a: hba.count(a) for a in A.AMINO}
    put("hba_W_count", counts["W"]); put("hba_C_count", counts["C"])
    put("hba_ml_C", A.ml_estimate(counts)["C"]); put("hba_pc_C", A.pseudocount_estimate(counts)["C"])
    # CpG Markov chains
    hox = A.read_fasta(DATA / "genomic" / "hoxa_cluster_hg38.fasta")
    hox = next(iter(hox.values()))
    isl = [l.split("\t") for l in (DATA / "genomic" / "hoxa_cluster_cpg_islands_hg38.tsv").read_text().splitlines()[1:]]
    inside = [hox[int(x[3]):int(x[4])] for x in isl]
    mask = [False] * len(hox)
    for x in isl:
        for k in range(int(x[3]), int(x[4])):
            mask[k] = True
    outside, cur = [], []
    for k, c in enumerate(hox):
        if not mask[k]:
            cur.append(c)
        elif cur:
            outside.append("".join(cur)); cur = []
    if cur:
        outside.append("".join(cur))
    plus = A.train_markov_chain(inside)
    minus = A.train_markov_chain(outside)
    put("cpg_n_islands", len(inside)); put("cpg_bp_inside", sum(map(len, inside)))
    put("cpg_plus_CG", plus["C"]["G"]); put("cpg_minus_CG", minus["C"]["G"])
    put("cpg_beta_CG_bits", math.log2(plus["C"]["G"] / minus["C"]["G"]))
    hbbl = next(iter(A.read_fasta(DATA / "genomic" / "hbb_locus_hg38.fasta").values()))
    win = 200
    sc = [A.markov_log_odds(hbbl[k:k + win], plus, minus) for k in range(0, len(hbbl) - win, 100)]
    put("hbb_locus_windows", len(sc)); put("hbb_locus_windows_positive", sum(s > 0 for s in sc))
    put("hbb_locus_max_bits", max(sc))
    sci = [A.markov_log_odds(s, plus, minus) for s in inside]
    put("hox_islands_positive", sum(s > 0 for s in sci))

    # ---------- Unit 2 ----------
    put("durbin_toy_nw_b50", A.needleman_wunsch("HEAGAWGHEE", "PAWHEAE", B50, -8)[0])
    put("durbin_toy_sw_b50", A.smith_waterman("HEAGAWGHEE", "PAWHEAE", B50, -8)[0])
    put("durbin_toy_overlap_b50", A.overlap_alignment("HEAGAWGHEE", "PAWHEAE", B50, -8))
    put("durbin_toy_repeat_b50_T20", A.repeated_matches("HEAGAWGHEE", "PAWHEAE", B50, -8, 20))
    for tag, y in (("hbb", hbb), ("lgb2", lgb2)):
        put(f"nw_hba_{tag}_b62_lin8", A.needleman_wunsch(hba, y, B62, -8)[0])
        put(f"sw_hba_{tag}_b62_lin8", A.smith_waterman(hba, y, B62, -8)[0])
        put(f"gotoh_glob_hba_{tag}_11_1", A.gotoh(hba, y, B62, -11, -1))
        put(f"gotoh_loc_hba_{tag}_11_1", A.gotoh(hba, y, B62, -11, -1, local=True))
    # EMBOSS needle equivalent: open 10 extend 0.5, end gaps free
    al = PairwiseAligner(); al.substitution_matrix = B62; al.mode = "global"
    al.open_gap_score = -10; al.extend_gap_score = -0.5; al.end_gap_score = 0
    put("biopython_needle_equiv_hba_hbb", al.score(hba, hbb))
    put("biopython_needle_equiv_hba_lgb2", al.score(hba, lgb2))
    for f in ("needle_hba_hbb", "needle_hba_lgb2", "water_hba_hbb", "water_hba_lgb2"):
        t = (DATA / "expected" / f"{f}.txt").read_text()
        put(f"emboss_{f}_score", float(re.search(r"# Score: ([\d.]+)", t).group(1)))
        put(f"emboss_{f}_identity", re.search(r"# Identity:\s+(\S+ \(\S+\))", t).group(1))
    # small affine hand example (DNA, +2/-1, open -3, extend -1)
    dna = {a: {b: (2 if a == b else -1) for b in "ACGT"} for a in "ACGT"}
    put("hand_affine_ACGTTA_ACTA", A.gotoh("ACGTTA", "ACTA", dna, -3, -1))
    put("hand_linear_ACGTTA_ACTA_gap2", A.needleman_wunsch("ACGTTA", "ACTA", dna, -2)[0])
    put("hand_nw_alignment", list(A.needleman_wunsch("ACGTTA", "ACTA", dna, -2)[2:]))
    # banded
    full = A.needleman_wunsch(hba, hbb, B62, -8)[0]
    for band in (2, 5, 10, 20):
        put(f"banded_hba_hbb_w{band}", A.banded_global(hba, hbb, B62, -8, band))
    put("cells_full_hba_hbb", (len(hba) + 1) * (len(hbb) + 1))
    # neighbourhood words
    for T in (11, 13, 15):
        put(f"neigh_PQG_T{T}", len(A.neighbourhood_words("PQG", B62, T)))
    put("selfscore_PQG", sum(B62[c][c] for c in "PQG"))
    d = A.kmer_diagonals(hba, hbb, 2)
    best = max(d, key=d.get)
    put("ktup2_hba_hbb_best_diag", best); put("ktup2_hba_hbb_best_hits", d[best])
    # significance
    lib = A.read_fasta(DATA / "sequences" / "course_search_library.fasta")
    freqs = A.background_frequencies(list(lib.values()))
    lam = A.karlin_lambda(B62, freqs)
    put("lambda_b62_courselib", lam); put("lambda_b62_bits_per_unit", lam / math.log(2))
    put("expected_score_b62", A.expected_score(B62, freqs))
    put("rel_entropy_b62_bits", A.relative_entropy(B62, freqs, lam))
    obs = A.gotoh(hba, lgb2, B62, -11, -1, local=True)
    shuf = A.shuffle_scores(hba, lgb2, lambda x, y: A.gotoh(x, y, B62, -11, -1, local=True), 200, seed=7)
    mu_s, sd_s = float(np.mean(shuf)), float(np.std(shuf, ddof=1))
    glam, gmu = A.gumbel_fit_moments(shuf)
    put("shuffle_obs_hba_lgb2", obs); put("shuffle_mean", mu_s); put("shuffle_sd", sd_s)
    put("shuffle_z", (obs - mu_s) / sd_s); put("shuffle_gumbel_lambda", glam); put("shuffle_gumbel_mu", gmu)
    put("shuffle_gumbel_p", A.gumbel_pvalue(obs, glam, gmu)); put("shuffle_n_ge_obs", sum(s >= obs for s in shuf))
    obs_hbb = A.gotoh(hba, hbb, B62, -11, -1, local=True)
    put("shuffle_obs_hba_hbb", obs_hbb)
    # BLOSUM from the Pfam globin seed
    seed = AlignIO.read(DATA / "alignments" / "pf00042_globin_seed.sto", "stockholm")
    rows = [str(r.seq).upper().replace(".", "-") for r in seed]
    put("pfam_seed_nseq", len(rows)); put("pfam_seed_ncol", len(rows[0]))
    sc62, q, p = A.blosum_from_alignment(rows, 0.62)
    xs, ys = [], []
    for a in A.AMINO:
        for b in A.AMINO:
            if sc62[a][b] is not None and a <= b:
                xs.append(sc62[a][b]); ys.append(B62[a][b])
    put("globin_blosum_pairs_scored", len(xs)); put("globin_blosum_corr_b62", float(np.corrcoef(xs, ys)[0, 1]))
    put("globin_blosum_WW", sc62["W"]["W"]); put("b62_WW", B62["W"]["W"])
    put("globin_blosum_LI", sc62["L"]["I"]); put("b62_LI", B62["L"]["I"])
    # PAM idea with a toy 4-letter Jukes-Cantor PAM1
    P1 = np.full((4, 4), 0.01 / 3); np.fill_diagonal(P1, 0.99)
    for n in (1, 50, 100, 250):
        put(f"jc_pam{n}_identity", float(np.trace(A.pam_power(P1, n)) / 4))

    # ---------- Unit 3 ----------
    s3, r3 = A.msa3_dp("HEAGAW", "PAWHEA", "HEAWGH", B62, -8)
    put("msa3_toy_score", s3); put("msa3_toy_rows", r3)
    hg = A.read_fasta(DATA / "sequences" / "globins_human.fasta")
    for tag, fn, fmt in (("clustalo", "clustalo_human_globins.aln", "clustal"),
                         ("clustalw2", "clustalw2_human_globins.aln", "clustal"),
                         ("muscle", "muscle_human_globins.afa", "fasta")):
        aln = AlignIO.read(DATA / "expected" / fn, fmt)
        put(f"sp_{tag}_human_globins", A.sum_of_pairs([str(r.seq) for r in aln], B62, -8))
        put(f"cols_{tag}_human_globins", aln.get_alignment_length())
    prog = A.progressive_msa(hg, B62, -8)
    put("sp_toyprog_human_globins", A.sum_of_pairs(list(prog.values()), B62, -8))
    put("cols_toyprog_human_globins", len(next(iter(prog.values()))))
    # casino HMM
    states = ("F", "L")
    start = {"F": 0.5, "L": 0.5}
    trans = {"F": {"F": 0.95, "L": 0.05}, "L": {"F": 0.1, "L": 0.9}}
    emit = {"F": fair, "L": loaded}
    rng = random.Random(2026)
    st, rolls, path = "F", [], []
    for _ in range(300):
        rolls.append(rng.choices(list(emit[st]), weights=list(emit[st].values()))[0]); path.append(st)
        st = rng.choices(["F", "L"], weights=[trans[st]["F"], trans[st]["L"]])[0]
    rolls = "".join(rolls)
    lv, vp = A.viterbi(rolls, states, start, trans, emit)
    lf, _ = A.forward(rolls, states, start, trans, emit)
    post = A.posterior(rolls, states, start, trans, emit)
    pd = ["L" if p["L"] > 0.5 else "F" for p in post]
    put("casino_n", 300); put("casino_true_L", path.count("L"))
    put("casino_viterbi_acc", sum(a == b for a, b in zip(vp, path)) / 300)
    put("casino_posterior_acc", sum(a == b for a, b in zip(pd, path)) / 300)
    put("casino_log_viterbi", lv); put("casino_log_forward", lf)
    tot, best, best_p = A.brute_force_hmm("3166626", states, start, trans, emit)
    put("casino_short_P", tot); put("casino_short_best", "".join(best)); put("casino_short_best_p", best_p)
    # profile HMM from Pfam seed
    bg = A.background_frequencies(list(lib.values()), A.AMINO)
    hmm = A.build_profile_hmm(rows, bg)
    put("phmm_L", hmm["L"])
    sc = {n: A.profile_viterbi(hmm, s) for n, s in g.items()}
    ctrl = A.read_fasta(DATA / "sequences" / "nonglobin_controls.fasta")
    scc = {n: A.profile_viterbi(hmm, s) for n, s in ctrl.items()}
    put("phmm_scores_globins", {n.split("|")[-1]: round(v, 1) for n, v in sc.items()})
    put("phmm_scores_controls", {n.split("|")[-1]: round(v, 1) for n, v in scc.items()})
    tbl = [l.split() for l in (DATA / "expected" / "hmmsearch_globin_vs_durbin6.tbl").read_text().splitlines()
           if not l.startswith("#")]
    put("hmmsearch_durbin6", {t[0].split("|")[-1]: (float(t[5]), t[4]) for t in tbl})
    tbl2 = [l.split() for l in (DATA / "expected" / "hmmsearch_globin_vs_course_library.tbl").read_text().splitlines()
            if not l.startswith("#")]
    put("hmmsearch_lib_hits", len(tbl2))
    put("hmmsearch_lib_controls_hit", [t[0] for t in tbl2 if not t[0].startswith("seed|") and
                                       any(c in t[0] for c in ("CYC", "LYS", "INS", "CALM", "THIO", "RNAS", "GFP"))])
    put("lib_size", len(lib))

    # ---------- Unit 4 ----------
    cyt = A.read_fasta(DATA / "alignments" / "cytc_orthologues_clustalo.afa")
    put("cytc_ntaxa", len(cyt)); put("cytc_ncols", len(next(iter(cyt.values()))))
    hu, ho = cyt["CYC_HUMAN"], cyt["CYC_HORSE"]
    put("cytc_human_horse_diffs", sum(1 for a, b in zip(hu, ho) if a != b and a != "-" and b != "-"))
    put("cytc_human_yeast_p", A.p_distance(hu, cyt["CYC1_YEAST"]))
    put("cytc_human_wheat_p", A.p_distance(hu, cyt["CYC_WHEAT"]))
    p = A.p_distance(hu, cyt["CYC1_YEAST"])
    put("cytc_human_yeast_poisson", A.poisson_distance(p)); put("cytc_human_yeast_kimura", A.kimura_protein_distance(p))
    nms, D = A.distance_matrix(cyt)
    nj = A.neighbor_joining(nms, D)
    put("cytc_nj_newick", nj)
    phy = (DATA / "expected" / "cytc_phyml_tree.txt").read_text()
    put("cytc_rf_nj_vs_phyml", A.robinson_foulds(A.parse_newick(nj), A.parse_newick(phy)))
    put("n_unrooted_trees_19", math.prod(range(1, 2 * 19 - 4, 2)))
    for n in (4, 5, 6, 7, 10):
        put(f"n_unrooted_trees_{n}", math.prod(range(1, 2 * n - 4, 2)))
    # bootstrap NJ
    rngb = random.Random(11)
    ref_splits = A.splits(A.parse_newick(nj))
    support = {s: 0 for s in ref_splits}
    for _ in range(100):
        rep = A.bootstrap_columns(cyt, rngb)
        n2, D2 = A.distance_matrix(rep)
        sp = A.splits(A.parse_newick(A.neighbor_joining(n2, D2)))
        for s in ref_splits:
            support[s] += s in sp
    put("cytc_nj_boot_support", sorted(support.values(), reverse=True))
    put("cytc_nj_boot_splits", {",".join(sorted(s)) if len(s) <= 6 else f"{len(s)} taxa": v for s, v in support.items()})
    # parsimony on 5 vertebrates (exhaustive, 15 trees)
    five = {k: cyt[k] for k in ("CYC_HUMAN", "CYC_HORSE", "CYC_CHICK", "CYC_KATPE", "CYC2_DROME")}
    keep = [c for c in range(len(hu)) if all(v[c] != "-" for v in five.values())]
    five = {k: "".join(v[c] for c in keep) for k, v in five.items()}
    scores = []
    for t in A.all_unrooted_trees(list(five)):
        scores.append((A.parsimony_score(t, five), t))
    scores.sort(key=lambda x: x[0])
    put("pars5_best", scores[0][0]); put("pars5_worst", scores[-1][0]); put("pars5_best_tree", str(scores[0][1]))
    put("pars5_n_best", sum(1 for s, _ in scores if s == scores[0][0]))
    put("pars5_informative_sites", sum(1 for c in range(len(keep)) if
                                       sum(1 for v in {x[c] for x in five.values()}
                                           if sum(1 for x in five.values() if x[c] == v) >= 2) >= 2))
    ph = (DATA / "expected" / "cytc_phyml_stats.txt").read_text()
    put("phyml_loglik", float(re.search(r"Log-likelihood:\s+(\S+)", ph).group(1)))

    # ---------- Unit 5 ----------
    trna = next(iter(A.read_fasta(DATA / "sequences" / "trna_phe_yeast.fasta").values()))
    ref = (DATA / "structures" / "trna_phe_reference.dbn").read_text().split("\n")[2]
    n, ndb, _ = A.nussinov(trna)
    put("trna_len", len(trna)); put("trna_ref_pairs", len(A.dotbracket_pairs(ref)))
    put("nussinov_trna_pairs", n); put("nussinov_trna_db", ndb)
    put("nussinov_trna_sens_ppv", [round(x, 3) for x in A.compare_structures(ndb, ref)])
    put("nussinov_toy", list(A.nussinov("GGGAAAUCC")[:2]))
    put("nussinov_toy2", list(A.nussinov("GGGAAAUCCCAAAGGG")[:2]))
    stack, hp, bu, it, ml = turner()
    kw = dict(ml_closing=ml["closing"], ml_branch=ml["per_branch"], ml_unpaired=ml["per_unpaired"])
    e, edb = A.simple_energy_fold(trna, stack, hp, bu, it, **kw)
    put("simple_fold_trna_E", e); put("simple_fold_trna_db", edb)
    put("simple_fold_trna_sens_ppv", [round(x, 3) for x in A.compare_structures(edb, ref)])
    put("simple_eval_ref_E", A.simple_energy_eval(trna, ref, stack, hp, bu, it, **kw))
    rf = (DATA / "expected" / "rnafold_trna_phe.txt").read_text().splitlines()
    mfe_db, mfe_e = rf[2].split(" ", 1)
    put("rnafold_mfe_db", mfe_db); put("rnafold_mfe_E", float(mfe_e.strip("() ")))
    put("rnafold_sens_ppv", [round(x, 3) for x in A.compare_structures(mfe_db, ref)])
    put("rnafold_ensemble", rf[-1].strip())
    put("rnafold_mfe_eq_ref", mfe_db == ref)
    put("hairpin_GGGGAAACCCC", A.simple_energy_fold("GGGGAAACCCC", stack, hp, bu, it, **kw))
    put("hand_stack_GGGGAAACCCC", [stack[("GC", "GC")], hp[3]])

    # covariation in the Rfam RF00005 seed (Lecture 29): mutual information of SS_cons pairs vs random column pairs
    rf = AlignIO.read(DATA / "alignments" / "rf00005_trna_seed.sto", "stockholm")
    ss = rf.column_annotations["secondary_structure"]
    rrows = [str(r.seq).upper().replace("T", "U") for r in rf]
    opn, cls = "<([{", ">)]}"
    stk, cons_pairs = {c: [] for c in opn}, []
    for k, ch in enumerate(ss):
        if ch in opn:
            stk[ch].append(k)
        elif ch in cls:
            cons_pairs.append((stk[opn[cls.index(ch)]].pop(), k))

    def mutual_info(i, j):
        good = [(r[i], r[j]) for r in rrows if r[i] in "ACGU" and r[j] in "ACGU"]
        n = len(good)
        cij = Counter(good); ci = Counter(a for a, _ in good); cj = Counter(b for _, b in good)
        return sum(c / n * math.log2((c / n) / ((ci[a] / n) * (cj[b] / n))) for (a, b), c in cij.items())
    rng_mi = random.Random(3)
    rand_mi = []
    while len(rand_mi) < 200:
        i, j = sorted(rng_mi.sample(range(len(ss)), 2))
        if (i, j) not in cons_pairs:
            rand_mi.append(mutual_info(i, j))
    paired_mi = [mutual_info(i, j) for i, j in cons_pairs]
    put("rf00005_nseq", len(rrows)); put("rf00005_cons_pairs", len(cons_pairs))
    put("rf00005_mi_paired_mean", sum(paired_mi) / len(paired_mi)); put("rf00005_mi_paired_max", max(paired_mi))
    put("rf00005_mi_random_mean", sum(rand_mi) / len(rand_mi))

    (HERE / "numbers.json").write_text(json.dumps(OUT, indent=1))
    print(json.dumps(OUT, indent=1))


if __name__ == "__main__":
    main()
