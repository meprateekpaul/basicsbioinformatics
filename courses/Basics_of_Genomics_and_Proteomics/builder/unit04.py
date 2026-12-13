"""
unit04.py - Unit 4, Global Expression Profiling.

Notebooks
  U04_C1_Fold_Change_and_Volcano_Plot   (GEO GDS5163 / GSE56133, Hpx- vs wild type)
  U04_C2_Clustering_and_Heat_Maps       (GEO GDS2427 / GSE4724, arginine repression series)
  U04_P_Expression_Profiling (+ solutions)
  U04_Q_Expression_Profiling (+ key)

The notebooks compute a Welch t-test with scipy and compare it with limma 3.68.5 results that
were produced by data/build_data.py (limma is the method GEO2R runs). They are labelled as such.
"""

import hashlib

import nbformat as nbf
import numpy as np
import pandas as pd
from scipy import stats

from .common import (DATA_DIR, NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice,
                     build_quiz, code, header_cell, md, save, setup_cell)

UNIT_DIR = NOTEBOOKS_DIR / UNITS[4][0]
SOL = UNIT_DIR / "solutions"
EXPR = DATA_DIR / "expression"

BH_CODE = '''
def bh_adjust(p):
    """Benjamini-Hochberg adjusted p-values (false discovery rate), same as p.adjust(method="BH") in R.
    Missing p-values (for example genes with zero variance) stay missing and are not counted as tests."""
    p = np.asarray(p, dtype=float)
    out = np.full(len(p), np.nan)
    ok = ~np.isnan(p)
    q = p[ok]
    n = len(q)
    order = np.argsort(q)
    ranked = q[order] * n / np.arange(1, n + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    adj = np.empty(n)
    adj[order] = np.minimum(ranked, 1.0)
    out[ok] = adj
    return out
'''


def _bh(p):
    ns = {"np": np}
    exec(BH_CODE, ns)
    return ns["bh_adjust"](p)


def _groups(gds):
    s = pd.read_csv(EXPR / f"{gds}_samples.tsv", sep="\t")
    return s


def facts():
    f = {}
    x = pd.read_csv(EXPR / "GDS5163_k12_genes.tsv", sep="\t")
    s = _groups("GDS5163")
    mut = s[s.groups.str.contains("Hpx-")]["sample"].tolist()
    wt = s[s.groups.str.contains("wild type")]["sample"].tolist()
    lfc = x[mut].mean(axis=1) - x[wt].mean(axis=1)
    t, p = stats.ttest_ind(x[mut], x[wt], axis=1, equal_var=False)
    q = _bh(p)
    f["c1_sig"] = int(((q < 0.05) & (lfc.abs() >= 1)).sum())
    f["c1_up"] = int(((q < 0.05) & (lfc >= 1)).sum())
    f["c1_down"] = int(((q < 0.05) & (lfc <= -1)).sum())
    i = x.index[x.gene == "katG"][0]
    f["katG_lfc"] = round(float(lfc[i]), 2)
    i = x.index[x.gene == "grxA"][0]
    f["grxA_fc"] = round(float(2 ** lfc[i]), 1)
    lim = pd.read_csv(DATA_DIR / "expected" / "limma_GDS5163_hpx_vs_wt.tsv", sep="\t")
    f["limma_sig5163"] = int(((lim["adj.P.Val"] < 0.05) & (lim.logFC.abs() >= 1)).sum())
    # GDS2427
    y = pd.read_csv(EXPR / "GDS2427_k12_genes.tsv", sep="\t")
    s2 = _groups("GDS2427")
    full = s2[s2.groups.str.contains("full repression")]["sample"].tolist()
    der = s2[s2.groups.str.contains("derepression")]["sample"].tolist()
    m = np.log2(y[full + der].clip(lower=1))
    keep = m.notna().all(axis=1)
    m = m[keep]
    yk = y[keep]
    lfc2 = m[der].mean(axis=1) - m[full].mean(axis=1)
    t2, p2 = stats.ttest_ind(m[der], m[full], axis=1, equal_var=False)
    q2 = _bh(p2)
    f["p_kept"] = int(keep.sum())
    f["p_sig"] = int(((q2 < 0.05) & (lfc2.abs() >= 1)).sum())
    f["p_top_up"] = yk.gene.values[np.argsort(-lfc2.values)][:1][0]
    arg_genes = ["argA", "argB", "argC", "argD", "argE", "argF", "argG", "argH", "argI", "artJ"]
    sub = lfc2[yk.gene.isin(arg_genes).values]
    f["p_arg_up"] = int((sub >= 1).sum())
    f["p_arg_n"] = int(len(sub))
    i = yk.index[yk.gene == "argC"][0]
    f["argC_lfc"] = round(float(lfc2[i]), 2)
    return f


F = facts()


def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U04_C1", "Fold Change and the Volcano Plot", 4, "Course", 40, "★★☆",
                    "Lectures L27–L28, Practical S13 (GEO2R on GSE56133)"),
        md("""
        ## 1. What you will learn
        - **Compute** log2 fold changes between two groups of microarray samples [LO7].
        - **Test** each gene with a t-test and correct for multiple testing (Benjamini–Hochberg) [LO7].
        - **Draw and read** a volcano plot, and compare the result with limma (the method behind GEO2R) [LO7].
        """),
        md("""
        ## 2. Biological question
        *E. coli* scavenges hydrogen peroxide with catalases (KatG, KatE) and alkyl hydroperoxide reductase (AhpCF).
        The **Hpx⁻** strain lacks all three, so H₂O₂ made by its own metabolism accumulates. GEO dataset **GDS5163**
        (series GSE56133, Affymetrix *E. coli* Genome 2.0 arrays, three replicates per strain) compares Hpx⁻ with wild type.
        Which genes respond, and does the result fit what is known about the peroxide sensor OxyR?

        The values in `GDS5163_k12_genes.tsv` are the GEO DataSet values (already log2, RMA-normalised), restricted to
        probes that map to a K-12 gene.
        """),
        setup_cell("U04_C1", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom scipy import stats\n" + BH_CODE),
        code("""
        x = pd.read_csv(DATA_DIR / "expression" / "GDS5163_k12_genes.tsv", sep="\\t")
        samples = pd.read_csv(DATA_DIR / "expression" / "GDS5163_samples.tsv", sep="\\t")
        print(samples.to_string(index=False))
        mut = samples[samples.groups.str.contains("Hpx-")]["sample"].tolist()
        wt = samples[samples.groups.str.contains("wild type")]["sample"].tolist()
        print(x.shape, "| Hpx- :", mut, "| WT:", wt)
        x[mut + wt].describe().round(2)
        """),
        md("""
        ## 3. Concept 1 — is the data on a log scale?
        All six columns have similar medians (about 8.7) and a maximum near 15: these are log2 values, already normalised.
        On a log2 scale a difference of 1 is a two-fold change. A box plot is the quickest check that no array is an outlier.
        """),
        code("""
        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.boxplot([x[c] for c in mut + wt], tick_labels=mut + wt)
        ax.set_ylabel("log2 expression"); ax.tick_params(axis="x", rotation=45)
        ax.set_title("GDS5163: one box per array")
        plt.tight_layout(); plt.savefig(OUT_DIR / "boxplot.png", dpi=110); plt.show()
        """),
        md("""
        ## 4. Concept 2 — log2 fold change and the t-test
        log2FC = mean(log2 Hpx⁻) − mean(log2 WT). A positive value means higher in the mutant. With three replicates per group
        we use Welch's t-test (unequal variances) for each gene.
        """),
        code("""
        res = x[["probe_id", "gene", "locus_tag"]].copy()
        res["log2FC"] = x[mut].mean(axis=1) - x[wt].mean(axis=1)
        t, p = stats.ttest_ind(x[mut], x[wt], axis=1, equal_var=False)
        res["t"], res["p"] = t, p
        print((res.p < 0.05).sum(), "genes have p < 0.05 out of", len(res))
        print("expected by chance alone at p < 0.05:", round(0.05 * len(res)))
        """),
        md("""
        ## 5. Concept 3 — multiple testing
        With 4,208 tests, about 210 genes would pass p < 0.05 even if nothing changed. The Benjamini–Hochberg (BH) procedure
        controls the **false discovery rate** (FDR): among genes called significant at adjusted p (q) < 0.05, about 5 % are
        expected to be false.
        """),
        code("""
        res["q"] = bh_adjust(res.p)
        res["call"] = np.where((res.q < 0.05) & (res.log2FC >= 1), "up",
                       np.where((res.q < 0.05) & (res.log2FC <= -1), "down", "ns"))
        print(res.call.value_counts())
        res.sort_values("log2FC").head(8)[["gene", "log2FC", "q"]]
        """),
        md("""
        The strongest decreases include *katG*, *ahpC* and *ahpF*: these genes were deleted to make the Hpx⁻ strain, so a
        large negative change is a built-in positive control. Any analysis that misses them has a problem.
        """),
        code("""
        colours = {"up": "tab:red", "down": "tab:blue", "ns": "lightgrey"}
        fig, ax = plt.subplots(figsize=(6.5, 5))
        for c, d in res.groupby("call"):
            ax.scatter(d.log2FC, -np.log10(d.q), s=8, color=colours[c], label=f"{c} ({len(d)})")
        for g in ["katG", "ahpC", "ahpF", "grxA", "trxC", "hemH", "dps"]:
            r = res[res.gene == g].iloc[0]
            ax.annotate(g, (r.log2FC, -np.log10(r.q)), fontsize=8)
        ax.axvline(-1, ls="--", c="grey"); ax.axvline(1, ls="--", c="grey"); ax.axhline(-np.log10(0.05), ls="--", c="grey")
        ax.set_xlabel("log2 fold change (Hpx- / WT)"); ax.set_ylabel("-log10 BH-adjusted p")
        ax.set_title("GDS5163 volcano plot (Welch t-test)"); ax.legend(fontsize=8)
        plt.tight_layout(); plt.savefig(OUT_DIR / "volcano.png", dpi=120); plt.show()
        """),
        md("""
        Up-regulated genes include *grxA* (glutaredoxin 1), *trxC* (thioredoxin 2), *hemH* and *dps*: classic members of the
        **OxyR regulon**, which OxyR switches on when it is oxidised by H₂O₂. The data confirm that Hpx⁻ cells experience
        chronic peroxide stress.

        **Common mistakes**
        - Taking the log of data that are already log2 (check the range first).
        - Calling genes by p-value alone without multiple-testing correction.
        - Calling genes by fold change alone: with noisy replicates a large fold change can arise by chance.

        ## 6. Compare with the tool: limma
        GEO2R uses the **limma** package (linear model with empirical-Bayes moderated t-statistics). We ran limma 3.68.5
        on the same matrix (`data/expected/limma_GDS5163_hpx_vs_wt.tsv`, see `tool_runs.tsv`). Moderation borrows information
        across genes, which helps with only three replicates.
        """),
        code("""
        lim = pd.read_csv(DATA_DIR / "expected" / "limma_GDS5163_hpx_vs_wt.tsv", sep="\\t")
        both = res.merge(lim, on="probe_id", suffixes=("", "_limma"))
        print("correlation of log2FC:", round(np.corrcoef(both.log2FC, both.logFC)[0, 1], 4))
        lim_sig = set(lim[(lim["adj.P.Val"] < 0.05) & (lim.logFC.abs() >= 1)].probe_id)
        our_sig = set(res[res.call != "ns"].probe_id)
        print("limma:", len(lim_sig), "| Welch:", len(our_sig), "| both:", len(lim_sig & our_sig))
        """),
        md("""
        The fold changes are identical (both are differences of group means); the significance calls differ because limma's
        moderated t is more powerful with three replicates. In Practical S13 you run GEO2R on GSE56133 in the browser and compare its
        top table with `lim`.

        ## 7. Summary
        1. Check the scale and distribution of each array first.
        2. log2FC is a difference of group means on the log2 scale.
        3. Thousands of tests require FDR control (BH).
        4. A volcano plot shows effect size against significance.
        5. Deleted genes are built-in controls; known regulons check the biology.

        | Function | What it did |
        |---|---|
        | `stats.ttest_ind(a, b, axis=1, equal_var=False)` | Welch t-test for every row |
        | `bh_adjust(p)` | BH false discovery rate |
        | `np.where(cond, a, b)` | label up / down / ns |

        ## 8. Next
        `U04_C2_Clustering_and_Heat_Maps`.
        """),
    ]
    return nb


def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U04_C2", "Clustering and Heat Maps", 4, "Course", 40, "★★☆",
                    "Lectures L28–L29, Practical S13", "U04_C1"),
        md("""
        ## 1. What you will learn
        - **Transform and filter** an unlogged expression matrix [LO7].
        - **Cluster** samples and genes hierarchically and draw a heat map [LO7].
        - **Summarise** samples with principal component analysis (PCA) [LO7].
        """),
        md("""
        ## 2. Biological question
        Arginine biosynthesis genes in *E. coli* are repressed by ArgR when arginine is present. GEO dataset **GDS2427**
        (GSE4724, Affymetrix *E. coli* Genome 2.0, MAS5 values) has nine arrays in three states:
        wild type without arginine (partial repression), wild type with arginine (full repression) and an *argR* mutant with
        arginine (derepression). Do the samples group by state, and which genes drive the grouping?
        """),
        setup_cell("U04_C2", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\n"
                   "from scipy.cluster.hierarchy import linkage, dendrogram, leaves_list, fcluster"),
        code("""
        y = pd.read_csv(DATA_DIR / "expression" / "GDS2427_k12_genes.tsv", sep="\\t")
        samples = pd.read_csv(DATA_DIR / "expression" / "GDS2427_samples.tsv", sep="\\t")
        samples["state"] = samples.groups.str.extract(r"other:([^;]+)")[0]
        cols = samples["sample"].tolist()
        print(samples[["sample", "state"]].to_string(index=False))
        print(y[cols].describe().round(1).loc[["min", "50%", "max"]])
        print("missing values:", int(y[cols].isna().sum().sum()))
        """),
        md("""
        ## 3. Concept 1 — log transform and filtering
        MAS5 values are unlogged (median about 90, maximum about 10,000). We clip values below 1, take log2, drop probes with
        missing values and keep the 300 genes that vary most across the nine arrays. Filtering removes flat genes that would add
        only noise to clustering.
        """),
        code("""
        m = np.log2(y.set_index("gene")[cols].clip(lower=1)).dropna()
        m = m[~m.index.duplicated()]
        top = m.loc[m.var(axis=1).sort_values(ascending=False).index[:300]]
        z = top.sub(top.mean(axis=1), axis=0).div(top.std(axis=1), axis=0)   # z-score each gene
        print(m.shape, "->", top.shape)
        """),
        md("""
        ## 4. Concept 2 — sample correlation and hierarchical clustering
        Correlation between arrays (over the 300 genes) measures how alike two samples are. Average-linkage clustering on
        1 − correlation builds a tree.
        """),
        code("""
        corr = top.corr()
        Ls = linkage(top.T, method="average", metric="correlation")
        fig, ax = plt.subplots(figsize=(6, 3))
        dendrogram(Ls, labels=[f"{s}\\n{st}" for s, st in zip(samples["sample"], samples.state)], ax=ax, leaf_font_size=7)
        ax.set_title("Samples clustered on the 300 most variable genes")
        plt.tight_layout(); plt.savefig(OUT_DIR / "sample_tree.png", dpi=110); plt.show()
        print(fcluster(Ls, 3, criterion="maxclust"), "<- cluster of each sample (3 clusters)")
        """),
        md("""
        The three *argR* mutant arrays (derepression) form their own cluster. The six wild-type arrays, with and without
        arginine, are mixed, and one of them stands apart: in the wild type the arginine effect is small compared with
        array-to-array variation. Clustering shows the strongest signal in the data, which is not always the one you designed for.

        **Try it.** Change `method="average"` to `"complete"` or `"single"`. Does the sample tree change? Real structure should be
        robust to the linkage method.

        ## 5. Concept 3 — the heat map
        Order genes by their own clustering and samples by the sample tree, then colour z-scores.
        """),
        code("""
        Lg = linkage(z, method="average", metric="correlation")
        zz = z.iloc[leaves_list(Lg), leaves_list(Ls)]
        fig, ax = plt.subplots(figsize=(6, 7))
        im = ax.imshow(zz, aspect="auto", cmap="RdBu_r", vmin=-2.5, vmax=2.5)
        state_of = dict(zip(samples["sample"], samples.state))
        ax.set_xticks(range(zz.shape[1]), [state_of[c][:12] for c in zz.columns], rotation=90, fontsize=7)
        ax.set_yticks([]); ax.set_ylabel("300 genes (clustered)")
        plt.colorbar(im, ax=ax, label="z-score")
        ax.set_title("GDS2427 heat map")
        plt.tight_layout(); plt.savefig(OUT_DIR / "heatmap.png", dpi=110); plt.show()
        gene_cl = pd.Series(fcluster(Lg, 6, criterion="maxclust"), index=z.index)
        arg = [g for g in z.index if g.startswith(("arg", "art"))]
        print("arg/art genes among the 300:", arg)
        print("their gene clusters:", gene_cl[arg].to_dict())
        """),
        md("""
        The *arg* and *art* genes fall together in one block that is high in the *argR* mutant: they are co-regulated
        because they share the ArgR repressor. Clustering found a regulon without being told about it.

        **Common mistakes**
        - Clustering raw (unlogged) values: a few very bright probes then dominate.
        - Forgetting to z-score genes before drawing a heat map, so highly expressed genes swamp the colour scale.
        - Reading a dendrogram's left-to-right order as meaningful (branches can be rotated freely).

        ## 6. Concept 4 — PCA
        """),
        code("""
        X = top.T - top.T.mean()
        U, S, Vt = np.linalg.svd(X, full_matrices=False)
        pcs = U * S
        var = S ** 2 / (S ** 2).sum()
        fig, ax = plt.subplots(figsize=(5, 4))
        for st, colour in zip(samples.state.unique(), ["tab:blue", "tab:green", "tab:red"]):
            idx = (samples.state == st).values
            ax.scatter(pcs[idx, 0], pcs[idx, 1], color=colour, label=st, s=40)
        ax.set_xlabel(f"PC1 ({100 * var[0]:.0f} %)"); ax.set_ylabel(f"PC2 ({100 * var[1]:.0f} %)")
        ax.legend(fontsize=8); ax.set_title("PCA of nine arrays")
        plt.tight_layout(); plt.savefig(OUT_DIR / "pca.png", dpi=110); plt.show()
        """),
        md("""
        ## 7. Compare with the tool
        GEO2R draws the same diagnostics (box plot, UMAP or PCA, volcano). The GEO DataSet browser for GDS2427 also offers a
        cluster heat map. In Practical S13 compare their pictures with yours.

        ## 8. Summary
        1. Log-transform unlogged data and filter low-variance genes before clustering.
        2. Hierarchical clustering on correlation distance groups replicates and co-regulated genes.
        3. Heat maps show z-scored genes ordered by the clustering.
        4. PCA gives a low-dimensional view of sample similarity.

        | Function | What it did |
        |---|---|
        | `linkage(data, "average", "correlation")` | hierarchical clustering |
        | `dendrogram`, `leaves_list`, `fcluster` | draw, order and cut the tree |
        | `np.linalg.svd` | PCA |

        ## 9. Next
        `U04_P_Expression_Profiling`.
        """),
    ]
    return nb


def practice():
    intro = """
    ## How to use this notebook
    You analyse GEO dataset **GDS2427** (GSE4724): *argR* mutant with arginine (**derepression**) against wild type with
    arginine (**full repression**), three arrays each. Values are MAS5 (unlogged). The setup cell defines `bh_adjust()`.
    """
    setup = "import pandas as pd\nimport numpy as np\nfrom scipy import stats\nimport hashlib\n" + BH_CODE
    top_hash = hashlib.sha256(("U04_P" + F["p_top_up"]).encode()).hexdigest()[:12]
    ex = [
        Exercise("Ex 4.1", "★", "Pick the two groups",
                 "GEO sample annotations tell you which array is which.",
                 "Make lists `full` and `der` of the sample IDs whose `groups` contain `full repression` and `derepression`.",
                 "three samples each.",
                 """
                 y = pd.read_csv(DATA_DIR / "expression" / "GDS2427_k12_genes.tsv", sep="\\t")
                 s = pd.read_csv(DATA_DIR / "expression" / "GDS2427_samples.tsv", sep="\\t")
                 full = ...
                 der = ...
                 full, der
                 """,
                 """
                 y = pd.read_csv(DATA_DIR / "expression" / "GDS2427_k12_genes.tsv", sep="\\t")
                 s = pd.read_csv(DATA_DIR / "expression" / "GDS2427_samples.tsv", sep="\\t")
                 full = s[s.groups.str.contains("full repression")]["sample"].tolist()
                 der = s[s.groups.str.contains("derepression")]["sample"].tolist()
                 full, der
                 """,
                 """
                 assert sorted(full) == ["GSM106753", "GSM106755", "GSM106756"], "check the 'full repression' samples"
                 assert sorted(der) == ["GSM106757", "GSM106758", "GSM106759"], "check the 'derepression' samples"
                 print("Ex 4.1 passed")
                 """, section="## Warm-up ★"),
        Exercise("Ex 4.2", "★", "Log-transform",
                 "MAS5 values are unlogged; a few cells are missing.",
                 "Build `m`: log2 of the six columns after clipping values below 1, keeping only rows with no missing value. Keep `yk = y.loc[m.index]`.",
                 "about 4,200 rows.",
                 """
                 m = np.log2(y[full + der].clip(lower=1))
                 m = ...
                 yk = y.loc[m.index]
                 m.shape
                 """,
                 """
                 m = np.log2(y[full + der].clip(lower=1))
                 m = m.dropna()
                 yk = y.loc[m.index]
                 m.shape
                 """,
                 f"""
                 assert len(m) == {F['p_kept']}, f"{{len(m)}} rows: drop rows with any missing value"
                 assert m.values.max() < 20, "take log2"
                 print("Ex 4.2 passed")
                 """),
        Exercise("Ex 4.3", "★★", "Fold change and test",
                 "log2FC = mean(derepression) − mean(full repression).",
                 "Make a DataFrame `res` with columns `gene`, `log2FC`, `p` (Welch t-test) and `q` (BH).",
                 "one row per probe.",
                 """
                 res = yk[["gene", "locus_tag"]].copy()
                 res["log2FC"] = ...
                 t, p = stats.ttest_ind(..., ..., axis=1, equal_var=False)
                 res["p"] = p
                 res["q"] = ...
                 res.sort_values("q").head()
                 """,
                 """
                 res = yk[["gene", "locus_tag"]].copy()
                 res["log2FC"] = m[der].mean(axis=1) - m[full].mean(axis=1)
                 t, p = stats.ttest_ind(m[der], m[full], axis=1, equal_var=False)
                 res["p"] = p
                 res["q"] = bh_adjust(p)
                 res.sort_values("q").head()
                 """,
                 f"""
                 r = res.set_index("gene")
                 assert abs(r.loc["argC", "log2FC"] - {F['argC_lfc']}) < 0.01, "log2FC sign or groups are wrong (der minus full)"
                 ok = res.p.notna()
                 assert (res.q[ok] >= res.p[ok] - 1e-12).all(), "q values must not be smaller than p values: use bh_adjust(p)"
                 print("Ex 4.3 passed")
                 """, section="## Core ★★"),
        Exercise("Ex 4.4", "★★", "How many genes change?",
                 "A common threshold: q < 0.05 and |log2FC| ≥ 1.",
                 "Store the number of genes passing both thresholds in `n_sig`.",
                 "tens of genes.",
                 """
                 n_sig = ...
                 n_sig
                 """,
                 """
                 n_sig = int(((res.q < 0.05) & (res.log2FC.abs() >= 1)).sum())
                 n_sig
                 """,
                 f"""
                 assert n_sig == {F['p_sig']}, f"{{n_sig}}: use q < 0.05 and abs(log2FC) >= 1"
                 print("Ex 4.4 passed")
                 """),
        Exercise("Ex 4.5", "★★", "The arginine regulon",
                 "ArgR represses the *arg* biosynthetic genes and the *art* arginine transport genes.",
                 "Select the probes for argA, argB, argC, argD, argE, argF, argG, argH, argI and artJ (some genes have more than one probe set on the array). Count how many probes have log2FC ≥ 1; store as `n_arg_up`.",
                 "most of the probes.",
                 """
                 arg_genes = ["argA", "argB", "argC", "argD", "argE", "argF", "argG", "argH", "argI", "artJ"]
                 sub = res[res.gene.isin(arg_genes)]
                 n_arg_up = ...
                 sub[["gene", "log2FC", "q"]], n_arg_up
                 """,
                 """
                 arg_genes = ["argA", "argB", "argC", "argD", "argE", "argF", "argG", "argH", "argI", "artJ"]
                 sub = res[res.gene.isin(arg_genes)]
                 n_arg_up = int((sub.log2FC >= 1).sum())
                 sub[["gene", "log2FC", "q"]], n_arg_up
                 """,
                 f"""
                 assert n_arg_up == {F['p_arg_up']}, f"{{n_arg_up}}: count rows of sub with log2FC >= 1"
                 print("Ex 4.5 passed:", n_arg_up, "of", len(sub), "probes")
                 """),
        Exercise("Ex 4.6", "★★★", "Largest increase, and a surprise",
                 "Not every big change is in the regulon you expect.",
                 "Store the gene with the largest log2FC as `top_gene`. Then compare your top 20 genes by q with the limma table `limma_GDS2427_argR_vs_wt.tsv` (column `gene`) and store the overlap size as `overlap`.",
                 "a gene name and an overlap of about half.",
                 """
                 top_gene = ...
                 lim = pd.read_csv(DATA_DIR / "expected" / "limma_GDS2427_argR_vs_wt.tsv", sep="\\t")
                 overlap = len(set(res.sort_values("q").gene.head(20)) & set(lim.gene.head(20)))
                 top_gene, overlap
                 """,
                 """
                 top_gene = res.sort_values("log2FC", ascending=False).gene.iloc[0]
                 lim = pd.read_csv(DATA_DIR / "expected" / "limma_GDS2427_argR_vs_wt.tsv", sep="\\t")
                 overlap = len(set(res.sort_values("q").gene.head(20)) & set(lim.gene.head(20)))
                 top_gene, overlap
                 """,
                 f"""
                 assert hashlib.sha256(("U04_P" + top_gene).encode()).hexdigest()[:12] == "{top_hash}", "sort by log2FC, descending"
                 print("Ex 4.6 passed; overlap with limma top 20 =", overlap)
                 """, section="## Challenge ★★★ (optional)"),
    ]
    reflection = """
    ## Reflection
    1. Some of the largest changes (for example *tpx*, *tyrR* and their neighbours near 1.38 Mb) are not ArgR targets. Give
       one explanation that has nothing to do with arginine.
    2. Why is a Welch t-test with three replicates per group less powerful than limma?
    3. Which comparison in GDS2427 would you use to find genes that respond to arginine in the presence of a working ArgR?
    """
    answers = """
    1. The mutant and the wild type may differ elsewhere in the genome (strain background, a linked mutation or deletion
       introduced with the *argR* allele), so neighbouring genes change together. Check the strain construction before
       interpreting such clusters biologically.
    2. With n = 3 the variance of each gene is estimated from very few values; limma shrinks each gene's variance toward a
       common value estimated from all genes (empirical Bayes), which stabilises the test statistic.
    3. Wild type without arginine (partial repression) against wild type with arginine (full repression).
    """
    return build_practice("U04_P", "Expression Profiling", 4, 50, "Lectures L25–L30, Practical S13", "U04_C1, U04_C2",
                          intro, ex, reflection, extra_setup=setup, reflection_answers=answers)


def quiz():
    intro = """
    ## How to use this quiz
    Ten questions, about 15 minutes. Type your answer between the quotes and run the cell. This is a self-test.
    """
    qs = [
        Question("q1", "A", "A gene has log2 fold change −2 between mutant and wild type. Its expression in the mutant is …", "c", "U04_C1 §4", "LO7",
                 ["(a) two times higher", "(b) half", "(c) one quarter", "(d) two units lower on a linear scale"]),
        Question("q2", "A", "Why is the Benjamini–Hochberg correction applied in a microarray experiment?", "a", "U04_C1 §5", "LO7",
                 ["(a) thousands of genes are tested, so many small p-values arise by chance", "(b) to normalise the arrays",
                  "(c) to convert intensities to log2", "(d) to remove genes with missing values"]),
        Question("q3", "A", "Which method does GEO2R use to find differentially expressed genes?", "d", "U04_C1 §6", "LO7",
                 ["(a) k-means clustering", "(b) BLAST", "(c) a chi-square test on counts", "(d) limma (linear models with moderated t-statistics)"]),
        Question("q4", "A", "Compared with microarrays, RNA-seq …", "b", "Lecture L29", "LO7",
                 ["(a) requires probes designed for each gene", "(b) counts reads and can detect transcripts not known in advance",
                  "(c) cannot measure low-abundance transcripts", "(d) gives only presence/absence calls"]),
        Question("q5", "A", "SAGE measures expression by …", "c", "Lecture L26", "LO7",
                 ["(a) hybridising cDNA to spotted probes", "(b) mass spectrometry of peptides",
                  "(c) counting short sequence tags from each transcript", "(d) measuring fluorescence of GFP fusions"]),
        Question("q6", "B", """
                 A volcano plot point sits at log2FC = 0.3 and −log10(q) = 6. What does it represent?
                 """, "b", "U04_C1 §5", "LO7",
                 ["(a) a large change that is not significant", "(b) a very consistent but small change",
                  "(c) a gene that is not expressed", "(d) a plotting error, since such points are impossible"]),
        Question("q7", "B", """
                 In a heat map of z-scored genes the three *argR* mutant columns are red for the whole *arg* block and blue elsewhere.
                 Which conclusion is justified?
                 """, "a", "U04_C2 §5", "LO7",
                 ["(a) the arg genes are higher in the mutant than in the other samples", "(b) the arg genes are the most highly expressed genes in the cell",
                  "(c) the mutant has more RNA overall", "(d) the colour shows absolute intensity"]),
        Question("q8", "B", """
                 In the sample dendrogram the three *argR* mutant arrays join each other before joining any other array. This means …
                 """, "d", "U04_C2 §4", "LO7",
                 ["(a) they are the arrays with the highest intensity", "(b) the experiment failed",
                  "(c) these arrays are technical duplicates of one RNA", "(d) replicates of one state are more alike than arrays from different states"]),
        Question("q9", "C", """
                 In GDS5163 compute log2FC (Hpx⁻ − WT) for *katG*. Two decimal places.
                 """, F["katG_lfc"], "U04_C1 §4", "LO7",
                 code_before='x = pd.read_csv(DATA_DIR / "expression" / "GDS5163_k12_genes.tsv", sep="\\t")\n'
                             'mut = ["GSM1356349", "GSM1356350", "GSM1356351"]\nwt = ["GSM1356325", "GSM1356326", "GSM1356327"]\n'
                             'row = x[x.gene == "katG"].iloc[0]',
                 student_line='lfc = None\ncheck("q9", round(lfc, 2) if lfc is not None else "")',
                 key_line='lfc = row[mut].mean() - row[wt].mean()\ncheck("q9", round(lfc, 2))'),
        Question("q10", "C", """
                 In GDS5163, by what linear factor is *grxA* higher in Hpx⁻ than in WT? Compute 2 to the power of log2FC; one decimal place.
                 """, F["grxA_fc"], "U04_C1 §4", "LO7",
                 code_before='row = x[x.gene == "grxA"].iloc[0]',
                 student_line='fc = None\ncheck("q10", round(fc, 1) if fc is not None else "")',
                 key_line='fc = 2 ** (row[mut].mean() - row[wt].mean())\ncheck("q10", round(fc, 1))'),
    ]
    return build_quiz("U04_Q", "Expression Profiling", 4, 15, "Lectures L25–L30, Practical S13", "U04_C1, U04_C2, U04_P", intro, qs,
                      extra_setup="import pandas as pd")


def generate():
    paths = []
    for nb, name in [(c1(), "U04_C1_Fold_Change_and_Volcano_Plot.ipynb"), (c2(), "U04_C2_Clustering_and_Heat_Maps.ipynb")]:
        save(nb, UNIT_DIR / name)
        paths.append(UNIT_DIR / name)
    stu, sol = practice()
    save(stu, UNIT_DIR / "U04_P_Expression_Profiling.ipynb")
    save(sol, SOL / "U04_P_Expression_Profiling_Solutions.ipynb")
    q, k = quiz()
    save(q, UNIT_DIR / "U04_Q_Expression_Profiling.ipynb")
    save(k, SOL / "U04_Q_Expression_Profiling_Key.ipynb")
    return paths + [UNIT_DIR / "U04_P_Expression_Profiling.ipynb", SOL / "U04_P_Expression_Profiling_Solutions.ipynb",
                    UNIT_DIR / "U04_Q_Expression_Profiling.ipynb", SOL / "U04_Q_Expression_Profiling_Key.ipynb"]
