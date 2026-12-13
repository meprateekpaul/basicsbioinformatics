"""
algos.py - reference implementations for CBBI-507.

Every algorithm the notebooks teach is written once here, tested in builder/test_algos.py against
Biopython or brute force, and copied into the notebooks as source text by the unit builders
(inspect.getsource), so the code students read is the code that was tested. Numbers quoted in the
lectures and answer keys are computed with these functions by builder/compute_numbers.py.

Style is deliberately plain (lists, loops, dicts, a little numpy) because students arrive from C.
"""

import math
import random
from itertools import product

import numpy as np

NEG = float("-inf")


# =============================================================================================
# Unit 1 - probabilities, probabilistic models, Markov chains
# =============================================================================================

def read_fasta(path):
    """Return a dict {name: sequence} from a FASTA file (name = first word of the header)."""
    seqs, name = {}, None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:].split()[0]
                seqs[name] = []
            elif name is not None and line:
                seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}


def ml_estimate(counts):
    """Maximum-likelihood probabilities from a dict of counts: p_a = n_a / N."""
    total = sum(counts.values())
    return {a: n / total for a, n in counts.items()}


def pseudocount_estimate(counts, alpha=1.0):
    """Posterior-mean estimate with a uniform Dirichlet prior: p_a = (n_a + alpha) / (N + K alpha)."""
    total = sum(counts.values())
    k = len(counts)
    return {a: (n + alpha) / (total + k * alpha) for a, n in counts.items()}


def bayes_posterior(prior, likelihood):
    """P(model | data) for each model, from P(model) and P(data | model) (both dicts)."""
    joint = {m: prior[m] * likelihood[m] for m in prior}
    z = sum(joint.values())
    return {m: v / z for m, v in joint.items()}


def dice_likelihood(rolls, probs):
    """P(rolls | die) for independent rolls of a die with face probabilities probs[face]."""
    p = 1.0
    for r in rolls:
        p *= probs[r]
    return p


def train_markov_chain(seqs, alphabet="ACGT", pseudo=1.0):
    """First-order Markov chain: a[s][t] = P(next = t | current = s), estimated with pseudocounts."""
    counts = {s: {t: pseudo for t in alphabet} for s in alphabet}
    for seq in seqs:
        for s, t in zip(seq, seq[1:]):
            if s in counts and t in counts[s]:
                counts[s][t] += 1
    return {s: {t: counts[s][t] / sum(counts[s].values()) for t in alphabet} for s in alphabet}


def markov_log_odds(seq, plus, minus):
    """Length-normalised log2-odds score of seq under model `plus` versus model `minus` (bits per base)."""
    score, n = 0.0, 0
    for s, t in zip(seq, seq[1:]):
        if s in plus and t in plus[s]:
            score += math.log2(plus[s][t] / minus[s][t])
            n += 1
    return score / n if n else 0.0


# =============================================================================================
# Unit 2 - pairwise alignment
# =============================================================================================

def score_pair(a, b, matrix):
    """Substitution score s(a, b) from a Biopython substitution matrix or a dict of dicts."""
    return matrix[a][b]


def needleman_wunsch(x, y, matrix, gap):
    """Global alignment with a linear gap score `gap` (negative). Returns (score, F, aligned_x, aligned_y)."""
    n, m = len(x), len(y)
    F = np.zeros((n + 1, m + 1))
    for i in range(1, n + 1):
        F[i, 0] = i * gap
    for j in range(1, m + 1):
        F[0, j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            F[i, j] = max(F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                          F[i - 1, j] + gap,
                          F[i, j - 1] + gap)
    # traceback from the bottom-right corner
    ax, ay, i, j = [], [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and F[i, j] == F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]]:
            ax.append(x[i - 1]); ay.append(y[j - 1]); i -= 1; j -= 1
        elif i > 0 and F[i, j] == F[i - 1, j] + gap:
            ax.append(x[i - 1]); ay.append("-"); i -= 1
        else:
            ax.append("-"); ay.append(y[j - 1]); j -= 1
    return F[n, m], F, "".join(reversed(ax)), "".join(reversed(ay))


def smith_waterman(x, y, matrix, gap):
    """Local alignment, linear gap. Returns (score, F, aligned_x, aligned_y, (start_x, start_y))."""
    n, m = len(x), len(y)
    F = np.zeros((n + 1, m + 1))
    best, bi, bj = 0.0, 0, 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            F[i, j] = max(0.0,
                          F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                          F[i - 1, j] + gap,
                          F[i, j - 1] + gap)
            if F[i, j] > best:
                best, bi, bj = F[i, j], i, j
    ax, ay, i, j = [], [], bi, bj
    while i > 0 and j > 0 and F[i, j] > 0:
        if F[i, j] == F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]]:
            ax.append(x[i - 1]); ay.append(y[j - 1]); i -= 1; j -= 1
        elif F[i, j] == F[i - 1, j] + gap:
            ax.append(x[i - 1]); ay.append("-"); i -= 1
        else:
            ax.append("-"); ay.append(y[j - 1]); j -= 1
    return best, F, "".join(reversed(ax)), "".join(reversed(ay)), (i, j)


def overlap_alignment(x, y, matrix, gap):
    """Ends-free (overlap) alignment: leading and trailing gaps are free. Returns the best score."""
    n, m = len(x), len(y)
    F = np.zeros((n + 1, m + 1))          # first row and column stay 0: free leading gaps
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            F[i, j] = max(F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                          F[i - 1, j] + gap,
                          F[i, j - 1] + gap)
    # free trailing gaps: best value on the last row or last column
    return max(F[n, :].max(), F[:, m].max())


def repeated_matches(x, y, matrix, gap, T):
    """Durbin et al. section 2.3: total score of non-overlapping local matches in x (each scoring > T) against y."""
    n, m = len(x), len(y)
    F = np.zeros((n + 1, m + 1))
    for i in range(1, n + 1):
        F[i, 0] = max(F[i - 1, 0], max(F[i - 1, j] - T for j in range(1, m + 1)) if i > 1 else 0.0)
        for j in range(1, m + 1):
            F[i, j] = max(F[i, 0],
                          F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]],
                          F[i - 1, j] + gap,
                          F[i, j - 1] + gap)
    return max(F[n, 0], max(F[n, j] - T for j in range(1, m + 1)))


def gotoh(x, y, matrix, gap_open, gap_extend, local=False):
    """Affine gaps: a gap of length g scores gap_open + (g - 1) * gap_extend (both negative).

    Three matrices: M (x_i aligned to y_j), X (x_i aligned to a gap), Y (y_j aligned to a gap).
    This is Biopython's convention: open_gap_score = gap_open, extend_gap_score = gap_extend.
    Returns the optimal score (global or local).
    """
    n, m = len(x), len(y)
    M = np.full((n + 1, m + 1), NEG)
    X = np.full((n + 1, m + 1), NEG)
    Y = np.full((n + 1, m + 1), NEG)
    M[0, 0] = 0.0
    if not local:
        for i in range(1, n + 1):
            X[i, 0] = gap_open + (i - 1) * gap_extend
        for j in range(1, m + 1):
            Y[0, j] = gap_open + (j - 1) * gap_extend
    best = 0.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = matrix[x[i - 1]][y[j - 1]]
            prev = max(M[i - 1, j - 1], X[i - 1, j - 1], Y[i - 1, j - 1])
            if local:
                prev = max(prev, 0.0)           # a local alignment may start here
            M[i, j] = prev + s
            X[i, j] = max(M[i - 1, j] + gap_open, X[i - 1, j] + gap_extend, Y[i - 1, j] + gap_open)
            Y[i, j] = max(M[i, j - 1] + gap_open, Y[i, j - 1] + gap_extend, X[i, j - 1] + gap_open)
            if local:
                best = max(best, M[i, j])
    if local:
        return best
    return max(M[n, m], X[n, m], Y[n, m])


def banded_global(x, y, matrix, gap, band):
    """Global alignment restricted to cells with |i - j| <= band (linear gap). Returns the score."""
    n, m = len(x), len(y)
    F = np.full((n + 1, m + 1), NEG)
    F[0, 0] = 0.0
    for i in range(0, n + 1):
        for j in range(max(0, i - band), min(m, i + band) + 1):
            if i == 0 and j == 0:
                continue
            best = NEG
            if i > 0 and j > 0:
                best = max(best, F[i - 1, j - 1] + matrix[x[i - 1]][y[j - 1]])
            if i > 0:
                best = max(best, F[i - 1, j] + gap)
            if j > 0:
                best = max(best, F[i, j - 1] + gap)
            F[i, j] = best
    return F[n, m]


def nw_last_row(x, y, matrix, gap):
    """Score-only global DP keeping two rows: returns the last row F(len(x), 0..len(y)) in O(len(y)) memory."""
    prev = [j * gap for j in range(len(y) + 1)]
    for i in range(1, len(x) + 1):
        cur = [i * gap] + [0.0] * len(y)
        for j in range(1, len(y) + 1):
            cur[j] = max(prev[j - 1] + matrix[x[i - 1]][y[j - 1]], prev[j] + gap, cur[j - 1] + gap)
        prev = cur
    return prev


def hirschberg(x, y, matrix, gap):
    """Linear-space global alignment (Hirschberg 1975). Returns (aligned_x, aligned_y)."""
    if len(x) == 0:
        return "-" * len(y), y
    if len(y) == 0:
        return x, "-" * len(x)
    if len(x) == 1 or len(y) == 1:
        _, _, ax, ay = needleman_wunsch(x, y, matrix, gap)
        return ax, ay
    mid = len(x) // 2
    left = nw_last_row(x[:mid], y, matrix, gap)                      # forward half
    right = nw_last_row(x[mid:][::-1], y[::-1], matrix, gap)         # backward half
    total = [left[j] + right[len(y) - j] for j in range(len(y) + 1)]
    split = total.index(max(total))                                  # where the optimal path crosses row mid
    ax1, ay1 = hirschberg(x[:mid], y[:split], matrix, gap)
    ax2, ay2 = hirschberg(x[mid:], y[split:], matrix, gap)
    return ax1 + ax2, ay1 + ay2


def alignment_score(ax, ay, matrix, gap):
    """Score a gapped pairwise alignment with a linear gap score."""
    s = 0.0
    for a, b in zip(ax, ay):
        if a == "-" or b == "-":
            s += gap
        else:
            s += matrix[a][b]
    return s


def kmer_diagonals(x, y, k):
    """FASTA step 1: count exact k-mer matches on each diagonal (j - i). Returns {diagonal: hits}."""
    index = {}
    for j in range(len(y) - k + 1):
        index.setdefault(y[j:j + k], []).append(j)
    diag = {}
    for i in range(len(x) - k + 1):
        for j in index.get(x[i:i + k], []):
            diag[j - i] = diag.get(j - i, 0) + 1
    return diag


def neighbourhood_words(word, matrix, T, alphabet="ARNDCQEGHILKMFPSTWYV"):
    """BLAST step 1: all words of the same length scoring >= T against `word`."""
    out = []
    for w in product(alphabet, repeat=len(word)):
        if sum(matrix[a][b] for a, b in zip(word, w)) >= T:
            out.append("".join(w))
    return out


def xdrop_extend(x, y, i, j, matrix, X):
    """Ungapped extension to the right from x[i], y[j]; stop when the score falls X below the best.
    Returns (best_score, length_of_best_extension)."""
    score = best = 0.0
    best_len = k = 0
    while i + k < len(x) and j + k < len(y):
        score += matrix[x[i + k]][y[j + k]]
        k += 1
        if score > best:
            best, best_len = score, k
        if best - score > X:
            break
    return best, best_len


def background_frequencies(seqs, alphabet="ARNDCQEGHILKMFPSTWYV"):
    """Residue frequencies pooled over a list of sequences (only letters in alphabet counted)."""
    counts = {a: 0 for a in alphabet}
    for s in seqs:
        for c in s:
            if c in counts:
                counts[c] += 1
    total = sum(counts.values())
    return {a: counts[a] / total for a in alphabet}


def karlin_lambda(matrix, freqs, lo=1e-6, hi=5.0):
    """Solve sum_ab p_a p_b exp(lambda * s_ab) = 1 for lambda > 0 by bisection (needs negative expected score)."""
    def f(lam):
        return sum(freqs[a] * freqs[b] * math.exp(lam * matrix[a][b]) for a in freqs for b in freqs) - 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def expected_score(matrix, freqs):
    """Expected substitution score sum_ab p_a p_b s_ab for random residue pairs."""
    return sum(freqs[a] * freqs[b] * matrix[a][b] for a in freqs for b in freqs)


def relative_entropy(matrix, freqs, lam):
    """H = sum_ab q_ab * lambda * s_ab in bits, with target frequencies q_ab = p_a p_b exp(lambda s_ab)."""
    h = 0.0
    for a in freqs:
        for b in freqs:
            q = freqs[a] * freqs[b] * math.exp(lam * matrix[a][b])
            h += q * lam * matrix[a][b]
    return h / math.log(2)


def shuffle_scores(x, y, score_fn, n, seed=0):
    """Scores of x against n shuffled copies of y (composition kept, order destroyed)."""
    rng = random.Random(seed)
    letters = list(y)
    out = []
    for _ in range(n):
        rng.shuffle(letters)
        out.append(score_fn(x, "".join(letters)))
    return out


def gumbel_fit_moments(scores):
    """Fit an extreme-value (Gumbel) distribution by moments. Returns (lambda, mu)."""
    mean = sum(scores) / len(scores)
    var = sum((s - mean) ** 2 for s in scores) / (len(scores) - 1)
    lam = math.pi / math.sqrt(6 * var)
    mu = mean - 0.5772156649 / lam
    return lam, mu


def gumbel_pvalue(S, lam, mu):
    """P(score >= S) under a Gumbel distribution with scale 1/lam and location mu."""
    return 1.0 - math.exp(-math.exp(-lam * (S - mu)))


def blosum_from_alignment(rows, cluster_identity=0.62, alphabet="ARNDCQEGHILKMFPSTWYV", scale=2.0):
    """Henikoff & Henikoff (1992) procedure on one block of aligned, equal-length rows.

    1. cluster rows that are >= cluster_identity identical (single linkage); each cluster gets weight 1,
       shared equally by its members;
    2. count weighted residue pairs between rows of different clusters, column by column;
    3. q_ab = pair frequency, p_a = sum_b q_ab / 2 (+ q_aa / 2), e_ab = p_a p_b (2 p_a p_b if a != b);
    4. s_ab = round(scale * log2(q_ab / e_ab)).
    Returns (scores dict of dicts, q, p). Pairs never observed get no score (None).
    """
    n = len(rows)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def identity(a, b):
        same = tot = 0
        for c, d in zip(a, b):
            if c in alphabet and d in alphabet:
                tot += 1
                same += c == d
        return same / tot if tot else 0.0

    for i in range(n):
        for j in range(i + 1, n):
            if identity(rows[i], rows[j]) >= cluster_identity:
                parent[find(i)] = find(j)
    clusters = {}
    for i in range(n):
        clusters.setdefault(find(i), []).append(i)
    weight = [0.0] * n
    for members in clusters.values():
        for i in members:
            weight[i] = 1.0 / len(members)
    cid = [find(i) for i in range(n)]

    pair = {}
    for col in range(len(rows[0])):
        for i in range(n):
            a = rows[i][col]
            if a not in alphabet:
                continue
            for j in range(i + 1, n):
                b = rows[j][col]
                if b not in alphabet or cid[i] == cid[j]:
                    continue
                key = tuple(sorted((a, b)))
                pair[key] = pair.get(key, 0.0) + weight[i] * weight[j]
    total = sum(pair.values())
    q = {k: v / total for k, v in pair.items()}
    p = {a: 0.0 for a in alphabet}
    for (a, b), v in q.items():
        p[a] += v / 2
        p[b] += v / 2
    scores = {a: {b: None for b in alphabet} for a in alphabet}
    for (a, b), v in q.items():
        e = p[a] * p[b] if a == b else 2 * p[a] * p[b]
        s = round(scale * math.log2(v / e))
        scores[a][b] = scores[b][a] = s
    return scores, q, p


def pam_power(P1, n):
    """PAM-n mutation probability matrix as the n-th power of the PAM-1 matrix (numpy array)."""
    return np.linalg.matrix_power(P1, n)


# =============================================================================================
# Unit 3 - multiple alignment, HMMs, profile HMMs
# =============================================================================================

def sum_of_pairs(columns, matrix, gap, gap_gap=0.0):
    """Sum-of-pairs score of an MSA given as a list of equal-length rows, linear gap score."""
    total = 0.0
    nrow = len(columns)
    for col in range(len(columns[0])):
        for i in range(nrow):
            for j in range(i + 1, nrow):
                a, b = columns[i][col], columns[j][col]
                if a == "-" and b == "-":
                    total += gap_gap
                elif a == "-" or b == "-":
                    total += gap
                else:
                    total += matrix[a][b]
    return total


def column_entropy(column):
    """Shannon entropy (bits) of the residues in one MSA column, gaps ignored."""
    counts = {}
    for c in column:
        if c != "-":
            counts[c] = counts.get(c, 0) + 1
    n = sum(counts.values())
    return -sum(v / n * math.log2(v / n) for v in counts.values()) if n else 0.0


def msa3_dp(x, y, z, matrix, gap):
    """Exact 3-sequence alignment maximising the sum-of-pairs score (linear gap, gap-gap = 0).
    Cube of size (|x|+1)(|y|+1)(|z|+1); 7 predecessor moves per cell. Returns (score, rows)."""
    def s(a, b):
        if a == "-" and b == "-":
            return 0.0
        if a == "-" or b == "-":
            return gap
        return matrix[a][b]
    L1, L2, L3 = len(x), len(y), len(z)
    F = np.full((L1 + 1, L2 + 1, L3 + 1), NEG)
    F[0, 0, 0] = 0.0
    moves = [m for m in product((0, 1), repeat=3) if any(m)]
    for i in range(L1 + 1):
        for j in range(L2 + 1):
            for k in range(L3 + 1):
                if i == j == k == 0:
                    continue
                best = NEG
                for di, dj, dk in moves:
                    pi, pj, pk = i - di, j - dj, k - dk
                    if pi < 0 or pj < 0 or pk < 0:
                        continue
                    a = x[pi] if di else "-"
                    b = y[pj] if dj else "-"
                    c = z[pk] if dk else "-"
                    v = F[pi, pj, pk] + s(a, b) + s(a, c) + s(b, c)
                    if v > best:
                        best = v
                F[i, j, k] = best
    # traceback
    rows = ["", "", ""]
    i, j, k = L1, L2, L3
    while i or j or k:
        for di, dj, dk in moves:
            pi, pj, pk = i - di, j - dj, k - dk
            if pi < 0 or pj < 0 or pk < 0:
                continue
            a = x[pi] if di else "-"
            b = y[pj] if dj else "-"
            c = z[pk] if dk else "-"
            if abs(F[pi, pj, pk] + s(a, b) + s(a, c) + s(b, c) - F[i, j, k]) < 1e-9:
                rows = [a + rows[0], b + rows[1], c + rows[2]]
                i, j, k = pi, pj, pk
                break
    return F[L1, L2, L3], rows


def profile_align(P, Q, matrix, gap):
    """Align two profiles (lists of equal-length rows) by NW; a column pair scores the average
    sum-of-pairs over all cross pairs; a gap column scores `gap` per residue it faces. Returns merged rows."""
    def colpair(ci, cj):
        tot, n = 0.0, 0
        for a in ci:
            for b in cj:
                n += 1
                if a == "-" and b == "-":
                    continue
                tot += gap if (a == "-" or b == "-") else matrix[a][b]
        return tot / n
    pc = ["".join(r[k] for r in P) for k in range(len(P[0]))]
    qc = ["".join(r[k] for r in Q) for k in range(len(Q[0]))]
    n, m = len(pc), len(qc)
    F = np.zeros((n + 1, m + 1))
    for i in range(1, n + 1):
        F[i, 0] = F[i - 1, 0] + gap
    for j in range(1, m + 1):
        F[0, j] = F[0, j - 1] + gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            F[i, j] = max(F[i - 1, j - 1] + colpair(pc[i - 1], qc[j - 1]),
                          F[i - 1, j] + gap, F[i, j - 1] + gap)
    outP, outQ = [""] * len(P), [""] * len(Q)
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and abs(F[i, j] - (F[i - 1, j - 1] + colpair(pc[i - 1], qc[j - 1]))) < 1e-9:
            outP = [pc[i - 1][r] + outP[r] for r in range(len(P))]
            outQ = [qc[j - 1][r] + outQ[r] for r in range(len(Q))]
            i, j = i - 1, j - 1
        elif i > 0 and abs(F[i, j] - (F[i - 1, j] + gap)) < 1e-9:
            outP = [pc[i - 1][r] + outP[r] for r in range(len(P))]
            outQ = ["-" + outQ[r] for r in range(len(Q))]
            i -= 1
        else:
            outP = ["-" + outP[r] for r in range(len(P))]
            outQ = [qc[j - 1][r] + outQ[r] for r in range(len(Q))]
            j -= 1
    return outP + outQ


def upgma(names, D):
    """UPGMA on a distance matrix (list of lists). Returns a Newick string with branch lengths."""
    clusters = {i: (names[i], 1, 0.0) for i in range(len(names))}   # id: (newick, size, height)
    dist = {(i, j): D[i][j] for i in range(len(names)) for j in range(i + 1, len(names))}
    nxt = len(names)
    while len(clusters) > 1:
        (i, j), dij = min(dist.items(), key=lambda kv: kv[1])
        ni, si, hi = clusters.pop(i)
        nj, sj, hj = clusters.pop(j)
        h = dij / 2
        new = f"({ni}:{h - hi:.4f},{nj}:{h - hj:.4f})"
        newd = {}
        for k in clusters:
            dik = dist[(min(i, k), max(i, k))]
            djk = dist[(min(j, k), max(j, k))]
            newd[k] = (si * dik + sj * djk) / (si + sj)
        dist = {key: v for key, v in dist.items() if i not in key and j not in key}
        for k, v in newd.items():
            dist[(k, nxt)] = v
        clusters[nxt] = (new, si + sj, h)
        nxt += 1
    return next(iter(clusters.values()))[0] + ";"


def progressive_msa(seqs, matrix, gap):
    """Toy progressive aligner: NW distances -> UPGMA guide tree -> profile-profile merges.
    seqs: dict name -> sequence. Returns dict name -> aligned row."""
    names = list(seqs)
    n = len(names)
    D = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            _, _, ax, ay = needleman_wunsch(seqs[names[i]], seqs[names[j]], matrix, gap)
            pairs = [(a, b) for a, b in zip(ax, ay) if a != "-" and b != "-"]
            ident = sum(a == b for a, b in pairs) / max(1, len(pairs))
            D[i][j] = D[j][i] = 1.0 - ident
    groups = {i: ([names[i]], [seqs[names[i]]]) for i in range(n)}
    dist = {(i, j): D[i][j] for i in range(n) for j in range(i + 1, n)}
    size = {i: 1 for i in range(n)}
    nxt = n
    while len(groups) > 1:
        (i, j), _ = min(dist.items(), key=lambda kv: kv[1])
        gi, gj = groups.pop(i), groups.pop(j)
        rows = profile_align(gi[1], gj[1], matrix, gap)
        newd = {k: (size[i] * dist[(min(i, k), max(i, k))] + size[j] * dist[(min(j, k), max(j, k))])
                / (size[i] + size[j]) for k in groups}
        dist = {key: v for key, v in dist.items() if i not in key and j not in key}
        for k, v in newd.items():
            dist[(k, nxt)] = v
        size[nxt] = size[i] + size[j]
        groups[nxt] = (gi[0] + gj[0], rows)
        nxt += 1
    order, rows = next(iter(groups.values()))
    return dict(zip(order, rows))


# ---------- hidden Markov models (log space) ----------

def _log(p):
    return math.log(p) if p > 0 else NEG


def _logsum(a, b):
    if a == NEG:
        return b
    if b == NEG:
        return a
    if a > b:
        return a + math.log1p(math.exp(b - a))
    return b + math.log1p(math.exp(a - b))


def viterbi(obs, states, start, trans, emit):
    """Most probable state path. start[k], trans[k][l], emit[k][symbol] are probabilities.
    Returns (log probability of the best path, path as a list of states)."""
    V = [{k: _log(start[k]) + _log(emit[k][obs[0]]) for k in states}]
    ptr = [{}]
    for t in range(1, len(obs)):
        V.append({})
        ptr.append({})
        for l in states:
            best_k = max(states, key=lambda k: V[t - 1][k] + _log(trans[k][l]))
            V[t][l] = V[t - 1][best_k] + _log(trans[best_k][l]) + _log(emit[l][obs[t]])
            ptr[t][l] = best_k
    last = max(states, key=lambda k: V[-1][k])
    path = [last]
    for t in range(len(obs) - 1, 0, -1):
        path.append(ptr[t][path[-1]])
    return V[-1][last], path[::-1]


def forward(obs, states, start, trans, emit):
    """Forward algorithm in log space. Returns (log P(obs), list of dicts f[t][k])."""
    f = [{k: _log(start[k]) + _log(emit[k][obs[0]]) for k in states}]
    for t in range(1, len(obs)):
        f.append({})
        for l in states:
            acc = NEG
            for k in states:
                acc = _logsum(acc, f[t - 1][k] + _log(trans[k][l]))
            f[t][l] = acc + _log(emit[l][obs[t]])
    total = NEG
    for k in states:
        total = _logsum(total, f[-1][k])
    return total, f


def backward(obs, states, trans, emit):
    """Backward algorithm in log space. Returns list of dicts b[t][k] (b at the last position = 0)."""
    T = len(obs)
    b = [dict() for _ in range(T)]
    for k in states:
        b[T - 1][k] = 0.0
    for t in range(T - 2, -1, -1):
        for k in states:
            acc = NEG
            for l in states:
                acc = _logsum(acc, _log(trans[k][l]) + _log(emit[l][obs[t + 1]]) + b[t + 1][l])
            b[t][k] = acc
    return b


def posterior(obs, states, start, trans, emit):
    """Posterior state probabilities P(state at t = k | obs). Returns list of dicts."""
    logp, f = forward(obs, states, start, trans, emit)
    b = backward(obs, states, trans, emit)
    return [{k: math.exp(f[t][k] + b[t][k] - logp) for k in states} for t in range(len(obs))]


def brute_force_hmm(obs, states, start, trans, emit):
    """Enumerate every state path (only for very short obs). Returns (P(obs), best path, its probability)."""
    total, best, best_p = 0.0, None, -1.0
    for path in product(states, repeat=len(obs)):
        p = start[path[0]] * emit[path[0]][obs[0]]
        for t in range(1, len(obs)):
            p *= trans[path[t - 1]][path[t]] * emit[path[t]][obs[t]]
        total += p
        if p > best_p:
            best, best_p = list(path), p
    return total, best, best_p


def baum_welch_step(seqs, states, alphabet, start, trans, emit, pseudo=0.0):
    """One Baum-Welch (EM) iteration. Returns (new_start, new_trans, new_emit, total log-likelihood)."""
    A = {k: {l: pseudo for l in states} for k in states}
    E = {k: {s: pseudo for s in alphabet} for k in states}
    S0 = {k: pseudo for k in states}
    total = 0.0
    for obs in seqs:
        logp, f = forward(obs, states, start, trans, emit)
        b = backward(obs, states, trans, emit)
        total += logp
        for k in states:
            S0[k] += math.exp(f[0][k] + b[0][k] - logp)
        for t in range(len(obs)):
            for k in states:
                E[k][obs[t]] += math.exp(f[t][k] + b[t][k] - logp)
                if t + 1 < len(obs):
                    for l in states:
                        A[k][l] += math.exp(f[t][k] + _log(trans[k][l]) + _log(emit[l][obs[t + 1]])
                                            + b[t + 1][l] - logp)
    ns = {k: S0[k] / sum(S0.values()) for k in states}
    nt = {k: {l: A[k][l] / sum(A[k].values()) for l in states} for k in states}
    ne = {k: {s: E[k][s] / sum(E[k].values()) for s in alphabet} for k in states}
    return ns, nt, ne, total


# ---------- profile HMMs ----------

AMINO = "ACDEFGHIKLMNPQRSTVWY"


def match_columns(rows, max_gap_fraction=0.5):
    """Columns of an MSA that become match states: fewer than max_gap_fraction gaps."""
    cols = []
    for c in range(len(rows[0])):
        gaps = sum(1 for r in rows if r[c] in "-.")
        if gaps / len(rows) < max_gap_fraction:
            cols.append(c)
    return cols


def build_profile_hmm(rows, background, pseudo=1.0, max_gap_fraction=0.5):
    """Durbin et al. ch. 5: estimate a profile HMM (M, I, D states) from an MSA by counting.

    Returns a dict with L (number of match states), log-odds emission scores for match states
    em[k][a] = log2(e_Mk(a) / q_a) for k = 1..L, and transition log2 probabilities
    tr[k][(X, Y)] for k = 0..L with X, Y in 'MID'. Insert emissions equal background (score 0).
    """
    rows = [r.upper().replace(".", "-") for r in rows]
    cols = match_columns(rows, max_gap_fraction)
    L = len(cols)
    colset = set(cols)
    ecount = [{a: pseudo for a in AMINO} for _ in range(L + 1)]
    tcount = [{(x, y): pseudo for x in "MID" for y in "MID"} for _ in range(L + 1)]
    for r in rows:
        k, state = 0, "M"              # begin counts as M0
        for c in range(len(r)):
            ch = r[c]
            if c in colset:
                k_next = k + 1
                new = "D" if ch == "-" else "M"
                tcount[k][(state, new)] += 1
                if new == "M" and ch in AMINO:
                    ecount[k_next][ch] += 1
                k, state = k_next, new
            else:
                if ch != "-":
                    tcount[k][(state, "I")] += 1
                    state = "I"
        tcount[k][(state, "M")] += 1       # transition into the end state, counted as M(L+1)
    em = [None] + [{a: math.log2((ecount[k][a] / sum(ecount[k].values())) / background[a]) for a in AMINO}
                   for k in range(1, L + 1)]
    tr = []
    for k in range(L + 1):
        t = {}
        for x in "MID":
            tot = sum(tcount[k][(x, y)] for y in "MID")
            for y in "MID":
                t[(x, y)] = math.log2(tcount[k][(x, y)] / tot)
        tr.append(t)
    return {"L": L, "em": em, "tr": tr, "cols": cols}


def profile_viterbi(hmm, seq):
    """Global (Durbin eq. 5.8) Viterbi log-odds score, in bits, of seq against a profile HMM."""
    L, em, tr = hmm["L"], hmm["em"], hmm["tr"]
    seq = [c for c in seq.upper() if c in AMINO]
    n = len(seq)
    VM = np.full((L + 1, n + 1), NEG)
    VI = np.full((L + 1, n + 1), NEG)
    VD = np.full((L + 1, n + 1), NEG)
    VM[0, 0] = 0.0
    for j in range(0, n + 1):
        for k in range(0, L + 1):
            if k > 0 and j > 0:
                VM[k, j] = em[k][seq[j - 1]] + max(VM[k - 1, j - 1] + tr[k - 1][("M", "M")],
                                                   VI[k - 1, j - 1] + tr[k - 1][("I", "M")],
                                                   VD[k - 1, j - 1] + tr[k - 1][("D", "M")])
            if j > 0:
                VI[k, j] = max(VM[k, j - 1] + tr[k][("M", "I")],
                               VI[k, j - 1] + tr[k][("I", "I")],
                               VD[k, j - 1] + tr[k][("D", "I")])      # insert emission score is 0
            if k > 0:
                VD[k, j] = max(VM[k - 1, j] + tr[k - 1][("M", "D")],
                               VI[k - 1, j] + tr[k - 1][("I", "D")],
                               VD[k - 1, j] + tr[k - 1][("D", "D")])
    return max(VM[L, n] + tr[L][("M", "M")], VI[L, n] + tr[L][("I", "M")], VD[L, n] + tr[L][("D", "M")])


# =============================================================================================
# Unit 4 - phylogenetic trees
# =============================================================================================

def p_distance(a, b):
    """Proportion of differing sites over columns where neither row has a gap."""
    diff = tot = 0
    for c, d in zip(a, b):
        if c != "-" and d != "-":
            tot += 1
            diff += c != d
    return diff / tot


def poisson_distance(p):
    """Poisson-corrected protein distance d = -ln(1 - p)."""
    return -math.log(1 - p)


def kimura_protein_distance(p):
    """Kimura (1983) protein distance d = -ln(1 - p - 0.2 p^2)."""
    return -math.log(1 - p - 0.2 * p * p)


def jukes_cantor(p):
    """Jukes-Cantor DNA distance d = -3/4 ln(1 - 4p/3)."""
    return -0.75 * math.log(1 - 4 * p / 3)


def neighbor_joining(names, D):
    """Saitou & Nei (1987) neighbour joining. D: list of lists. Returns an unrooted Newick string."""
    nodes = list(names)
    d = {(a, b): D[i][j] for i, a in enumerate(names) for j, b in enumerate(names)}
    while len(nodes) > 2:
        n = len(nodes)
        r = {a: sum(d[(a, b)] for b in nodes) for a in nodes}
        best, pair = None, None
        for i in range(n):
            for j in range(i + 1, n):
                a, b = nodes[i], nodes[j]
                q = (n - 2) * d[(a, b)] - r[a] - r[b]
                if best is None or q < best:
                    best, pair = q, (a, b)
        a, b = pair
        la = 0.5 * d[(a, b)] + (r[a] - r[b]) / (2 * (n - 2))
        lb = d[(a, b)] - la
        u = f"({a}:{la:.4f},{b}:{lb:.4f})"
        for c in nodes:
            if c not in (a, b):
                d[(u, c)] = d[(c, u)] = 0.5 * (d[(a, c)] + d[(b, c)] - d[(a, b)])
        d[(u, u)] = 0.0
        nodes = [c for c in nodes if c not in (a, b)] + [u]
    a, b = nodes
    return f"({a}:{d[(a, b)] / 2:.4f},{b}:{d[(a, b)] / 2:.4f});"


def parse_newick(s):
    """Minimal Newick parser -> nested tuples of leaf names (branch lengths and support values dropped)."""
    s = s.strip().rstrip(";")
    pos = 0

    def node():
        nonlocal pos
        if s[pos] == "(":
            pos += 1
            kids = [node()]
            while s[pos] == ",":
                pos += 1
                kids.append(node())
            pos += 1                      # ')'
            while pos < len(s) and s[pos] not in ",)":
                pos += 1                  # skip label / support / length
            return tuple(kids)
        start = pos
        while pos < len(s) and s[pos] not in ",):":
            pos += 1
        name = s[start:pos]
        while pos < len(s) and s[pos] not in ",)":
            pos += 1
        return name
    return node()


def leaves(t):
    return [t] if isinstance(t, str) else [x for c in t for x in leaves(c)]


def splits(t):
    """Non-trivial bipartitions of an (unrooted) tree, each as a frozenset of the side without the first leaf."""
    allv = sorted(leaves(t))
    ref = allv[0]
    out = set()

    def walk(n):
        ls = leaves(n)
        if 1 < len(ls) < len(allv) - 1:
            side = frozenset(ls) if ref not in ls else frozenset(set(allv) - set(ls))
            out.add(side)
        if not isinstance(n, str):
            for c in n:
                walk(c)
    walk(t)
    return out


def robinson_foulds(t1, t2):
    """Robinson-Foulds distance between two trees given as nested tuples."""
    return len(splits(t1) ^ splits(t2))


def fitch(tree, states):
    """Fitch (1971) small parsimony on a rooted binary tree (nested tuples) for one site.
    states: dict leaf -> character. Returns (number of changes, state set at the root)."""
    if isinstance(tree, str):
        return 0, {states[tree]}
    cl, sl = fitch(tree[0], states)
    cr, sr = fitch(tree[1], states)
    inter = sl & sr
    if inter:
        return cl + cr, inter
    return cl + cr + 1, sl | sr


def sankoff(tree, states, alphabet, cost):
    """Sankoff (1975) weighted parsimony for one site. cost[a][b] = cost of a change a -> b.
    Returns dict state -> minimal cost of the subtree given that state at its root."""
    if isinstance(tree, str):
        return {a: (0.0 if a == states[tree] else math.inf) for a in alphabet}
    left = sankoff(tree[0], states, alphabet, cost)
    right = sankoff(tree[1], states, alphabet, cost)
    out = {}
    for a in alphabet:
        out[a] = min(left[b] + cost[a][b] for b in alphabet) + min(right[b] + cost[a][b] for b in alphabet)
    return out


def parsimony_score(tree, rows):
    """Total Fitch length of an alignment (dict leaf -> row) on a rooted binary tree."""
    L = len(next(iter(rows.values())))
    return sum(fitch(tree, {k: v[c] for k, v in rows.items()})[0] for c in range(L))


def all_unrooted_trees(names):
    """Every unrooted binary tree on names, by stepwise addition; each tree returned rooted at names[0]'s
    neighbour as nested tuples. (2n-5)!! trees: 3 for 4 taxa, 15 for 5, 105 for 6, 945 for 7."""
    first = (names[0], (names[1], names[2]))

    def insert_everywhere(t, leaf):
        out = [(t, leaf)]                       # attach on the branch above this subtree
        if not isinstance(t, str):
            a, b = t
            out += [(x, b) for x in insert_everywhere(a, leaf)]
            out += [(a, x) for x in insert_everywhere(b, leaf)]
        return out

    trees = [first]
    for leaf in names[3:]:
        new = []
        for t in trees:
            root_leaf, rest = t
            for r in insert_everywhere(rest, leaf):
                new.append((root_leaf, r))
        trees = new
    return trees


def bootstrap_columns(rows, rng):
    """One bootstrap replicate: sample alignment columns with replacement. rows: dict name -> row."""
    L = len(next(iter(rows.values())))
    idx = [rng.randrange(L) for _ in range(L)]
    return {k: "".join(v[i] for i in idx) for k, v in rows.items()}


def distance_matrix(rows, correction=kimura_protein_distance):
    names = list(rows)
    D = [[0.0] * len(names) for _ in names]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            p = p_distance(rows[names[i]], rows[names[j]])
            D[i][j] = D[j][i] = correction(p)
    return names, D


# =============================================================================================
# Unit 5 - RNA secondary structure
# =============================================================================================

def can_pair(a, b, wobble=True):
    pairs = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}
    if wobble:
        pairs |= {("G", "U"), ("U", "G")}
    return (a, b) in pairs


def nussinov(seq, min_loop=3, wobble=True):
    """Nussinov (1978) maximum base-pair DP. Returns (number of pairs, dot-bracket string, N matrix)."""
    n = len(seq)
    N = np.zeros((n, n), dtype=int)
    for length in range(min_loop + 1, n):          # j - i = length
        for i in range(0, n - length):
            j = i + length
            best = max(N[i + 1, j], N[i, j - 1])
            if can_pair(seq[i], seq[j], wobble):
                best = max(best, N[i + 1, j - 1] + 1)
            for k in range(i + 1, j):
                best = max(best, N[i, k] + N[k + 1, j])
            N[i, j] = best
    pairs = []
    stack = [(0, n - 1)]
    while stack:
        i, j = stack.pop()
        if j - i <= min_loop:
            continue
        if N[i, j] == N[i + 1, j]:
            stack.append((i + 1, j))
        elif N[i, j] == N[i, j - 1]:
            stack.append((i, j - 1))
        elif can_pair(seq[i], seq[j], wobble) and N[i, j] == N[i + 1, j - 1] + 1:
            pairs.append((i, j))
            stack.append((i + 1, j - 1))
        else:
            for k in range(i + 1, j):
                if N[i, j] == N[i, k] + N[k + 1, j]:
                    stack.append((i, k))
                    stack.append((k + 1, j))
                    break
    db = ["."] * n
    for i, j in pairs:
        db[i], db[j] = "(", ")"
    return int(N[0, n - 1]) if n else 0, "".join(db), N


def dotbracket_pairs(db):
    """Set of (i, j) 0-based pairs from a dot-bracket string."""
    stack, out = [], set()
    for k, c in enumerate(db):
        if c == "(":
            stack.append(k)
        elif c == ")":
            out.add((stack.pop(), k))
    return out


def compare_structures(pred, ref):
    """Sensitivity (fraction of reference pairs found) and PPV (fraction of predicted pairs correct)."""
    P, R = dotbracket_pairs(pred), dotbracket_pairs(ref)
    tp = len(P & R)
    return tp / len(R) if R else 0.0, tp / len(P) if P else 0.0


def simple_energy_fold(seq, stack, hairpin, bulge, interior, ml_closing=3.4, ml_branch=0.0, ml_unpaired=0.0,
                       min_loop=3, max_loop=30):
    """A reduced Zuker-style minimum-free-energy fold (kcal/mol).

    Energy terms: stacking of adjacent pairs (stack[(pair1, pair2)]), hairpin, bulge and interior loops by
    length only (tables indexed by loop length), and a linear multiloop penalty
    a + b * branches + c * unpaired. No dangles, terminal mismatches, special hairpins or
    coaxial stacking, so it is simpler than RNAfold on purpose. Returns (energy, dot-bracket).
    """
    n = len(seq)
    INF = float("inf")
    V = [[INF] * n for _ in range(n)]     # best energy with i.j paired
    WM = [[INF] * n for _ in range(n)]    # inside a multiloop, at least one branch
    PAIRS = {"AU", "UA", "GC", "CG", "GU", "UG"}

    def loop_len_energy(table, L):
        return table[L] if L < len(table) else table[-1] + 1.07856 * math.log(L / (len(table) - 1))

    for d in range(min_loop + 1, n):
        for i in range(0, n - d):
            j = i + d
            if seq[i] + seq[j] not in PAIRS:
                continue
            best = loop_len_energy(hairpin, j - i - 1)
            # stacks, bulges, interior loops: inner pair p.q
            for p in range(i + 1, min(i + max_loop + 2, j - min_loop - 1)):
                for q in range(max(p + min_loop + 1, j - 1 - (max_loop - (p - i - 1))), j):
                    if V[p][q] == INF:
                        continue
                    l1, l2 = p - i - 1, j - q - 1
                    if l1 == 0 and l2 == 0:
                        e = stack.get((seq[i] + seq[j], seq[p] + seq[q]), INF)
                    elif l1 == 0 or l2 == 0:
                        e = loop_len_energy(bulge, l1 + l2)
                        if l1 + l2 == 1:
                            e += stack.get((seq[i] + seq[j], seq[p] + seq[q]), 0.0)
                    else:
                        e = loop_len_energy(interior, l1 + l2)
                    best = min(best, e + V[p][q])
            # multiloop closed by i.j
            for k in range(i + 2, j - 1):
                if WM[i + 1][k - 1] < INF and WM[k][j - 1] < INF:
                    best = min(best, ml_closing + ml_branch + WM[i + 1][k - 1] + WM[k][j - 1])
            V[i][j] = best
        for i in range(0, n - d):
            j = i + d
            best = V[i][j] + ml_branch
            best = min(best, WM[i + 1][j] + ml_unpaired, WM[i][j - 1] + ml_unpaired)
            for k in range(i + 1, j):
                best = min(best, WM[i][k] + WM[k + 1][j])
            WM[i][j] = best
    # exterior loop
    W = [0.0] * (n + 1)                       # W[j] = best energy of seq[0:j]
    choice = [None] * (n + 1)
    for j in range(1, n + 1):
        W[j], choice[j] = W[j - 1], None
        for i in range(0, j - min_loop - 1):
            if V[i][j - 1] < INF and W[i] + V[i][j - 1] < W[j]:
                W[j], choice[j] = W[i] + V[i][j - 1], i
    # traceback
    db = ["."] * n

    def trace_V(i, j):
        db[i], db[j] = "(", ")"
        target = V[i][j]
        if abs(target - loop_len_energy(hairpin, j - i - 1)) < 1e-9:
            return
        for p in range(i + 1, min(i + max_loop + 2, j - min_loop - 1)):
            for q in range(max(p + min_loop + 1, j - 1 - (max_loop - (p - i - 1))), j):
                if V[p][q] == INF:
                    continue
                l1, l2 = p - i - 1, j - q - 1
                if l1 == 0 and l2 == 0:
                    e = stack.get((seq[i] + seq[j], seq[p] + seq[q]), INF)
                elif l1 == 0 or l2 == 0:
                    e = loop_len_energy(bulge, l1 + l2)
                    if l1 + l2 == 1:
                        e += stack.get((seq[i] + seq[j], seq[p] + seq[q]), 0.0)
                else:
                    e = loop_len_energy(interior, l1 + l2)
                if abs(target - (e + V[p][q])) < 1e-9:
                    trace_V(p, q)
                    return
        for k in range(i + 2, j - 1):
            if abs(target - (ml_closing + ml_branch + WM[i + 1][k - 1] + WM[k][j - 1])) < 1e-9:
                trace_WM(i + 1, k - 1)
                trace_WM(k, j - 1)
                return

    def trace_WM(i, j):
        target = WM[i][j]
        if abs(target - (V[i][j] + ml_branch)) < 1e-9:
            trace_V(i, j)
            return
        if i + 1 <= j and abs(target - (WM[i + 1][j] + ml_unpaired)) < 1e-9:
            trace_WM(i + 1, j)
            return
        if i <= j - 1 and abs(target - (WM[i][j - 1] + ml_unpaired)) < 1e-9:
            trace_WM(i, j - 1)
            return
        for k in range(i + 1, j):
            if abs(target - (WM[i][k] + WM[k + 1][j])) < 1e-9:
                trace_WM(i, k)
                trace_WM(k + 1, j)
                return

    j = n
    while j > 0:
        if choice[j] is None:
            j -= 1
        else:
            i = choice[j]
            trace_V(i, j - 1)
            j = i
    return W[n], "".join(db)


def simple_energy_eval(seq, db, stack, hairpin, bulge, interior, ml_closing=3.4, ml_branch=0.0, ml_unpaired=0.0):
    """Free energy of a given dot-bracket structure under the same reduced model as simple_energy_fold.
    Decomposes the structure into loops: every pair closes exactly one loop. Returns kcal/mol."""
    pt = {}
    stack_ = []
    for k, c in enumerate(db):
        if c == "(":
            stack_.append(k)
        elif c == ")":
            i = stack_.pop()
            pt[i], pt[k] = k, i

    def loop_len_energy(table, L):
        return table[L] if L < len(table) else table[-1] + 1.07856 * math.log(L / (len(table) - 1))

    total = 0.0
    for i in sorted(pt):
        j = pt[i]
        if j < i:
            continue
        inner, k = [], i + 1           # pairs directly enclosed by i.j
        while k < j:
            if k in pt and pt[k] > k:
                inner.append((k, pt[k]))
                k = pt[k] + 1
            else:
                k += 1
        if not inner:
            total += loop_len_energy(hairpin, j - i - 1)
        elif len(inner) == 1:
            p, q = inner[0]
            l1, l2 = p - i - 1, j - q - 1
            if l1 == 0 and l2 == 0:
                total += stack[(seq[i] + seq[j], seq[p] + seq[q])]
            elif l1 == 0 or l2 == 0:
                total += loop_len_energy(bulge, l1 + l2)
                if l1 + l2 == 1:
                    total += stack.get((seq[i] + seq[j], seq[p] + seq[q]), 0.0)
            else:
                total += loop_len_energy(interior, l1 + l2)
        else:
            unpaired = (j - i - 1) - sum(q - p + 1 for p, q in inner)
            total += ml_closing + ml_branch * (len(inner) + 1) + ml_unpaired * unpaired
    return total
