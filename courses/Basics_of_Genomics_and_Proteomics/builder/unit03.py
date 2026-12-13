"""
unit03.py - Unit 3, Genome Annotation and Gene Function.

Notebooks
  U03_C1_Finding_ORFs
  U03_C2_Evaluating_Gene_Predictions
  U03_C3_Function_from_BLAST_Hits
  U03_C4_Gene_Ontology_Annotations
  U03_C5_Comparing_Two_Genomes
  U03_P1_Gene_Finding (+ solutions)
  U03_P2_Function_and_Comparison (+ solutions)
  U03_Q1_Gene_Finding (+ key)
  U03_Q2_Function_and_Comparative_Genomics (+ key)

Every GLIMMER, Prodigal, getorf and BLAST result read here was produced by the real tool
(data/build_data.py --stage tools; versions in data/expected/tool_runs.tsv). The notebooks
parse and evaluate those outputs; they do not re-run the tools.
"""

import hashlib

import nbformat as nbf
import pandas as pd
from Bio import SeqIO
from Bio.Seq import Seq

from .common import (DATA_DIR, NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice,
                     build_quiz, code, header_cell, md, save)
from .common import setup_cell

UNIT_DIR = NOTEBOOKS_DIR / UNITS[3][0]
SOL = UNIT_DIR / "solutions"
EXP = DATA_DIR / "expected"

# ---------------------------------------------------------------------------
# helper code shared by notebooks (inserted into setup cells)
# ---------------------------------------------------------------------------
ORF_CODE = '''
STOPS = {"TAA", "TAG", "TGA"}

def find_orfs(seq, min_nt=300):
    """ATG-to-stop ORFs on both strands. Returns (start, end, strand, length_nt) in 1-based
    genome coordinates; length excludes the stop codon, as in EMBOSS getorf -find 1."""
    seq = str(seq).upper()
    n = len(seq)
    out = []
    for strand, s in (("+", seq), ("-", str(Seq(seq).reverse_complement()))):
        for frame in range(3):
            start = None
            for i in range(frame, n - 2, 3):
                codon = s[i:i + 3]
                if start is None and codon == "ATG":
                    start = i
                if codon in STOPS:
                    if start is not None and i - start >= min_nt:
                        a, b = start + 1, i + 3          # includes the stop codon
                        if strand == "-":
                            a, b = n - b + 1, n - a + 1
                        out.append((a, b, strand, i - start))
                    start = None
    return pd.DataFrame(out, columns=["start", "end", "strand", "length_nt"])
'''

PRED_CODE = '''
def read_glimmer(path):
    """GLIMMER3 .predict -> DataFrame(start, end, strand, score, stop)."""
    rows = []
    for line in open(path):
        if line.startswith(">") or not line.strip():
            continue
        orf, a, b, frame, score = line.split()[:5]
        a, b = int(a), int(b)
        strand = "+" if frame.startswith("+") else "-"
        start, end = (a, b) if strand == "+" else (b, a)
        rows.append({"id": orf, "start": start, "end": end, "strand": strand, "score": float(score)})
    d = pd.DataFrame(rows)
    d["stop"] = d["end"].where(d["strand"] == "+", d["start"])
    return d

def read_prodigal_gff(path):
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\\n").split("\\t")
        rows.append({"start": int(f[3]), "end": int(f[4]), "strand": f[6], "score": float(f[5])})
    d = pd.DataFrame(rows)
    d["stop"] = d["end"].where(d["strand"] == "+", d["start"])
    return d

def read_reference(path):
    """RefSeq feature table -> protein-coding, non-pseudo CDS with a stop column."""
    d = pd.read_csv(path, sep="\\t", keep_default_na=False)
    d = d[(d["type"] == "CDS") & (d["pseudo"] == "no")].copy()
    d["stop"] = d["end"].where(d["strand"] == "+", d["start"])
    return d

def evaluate(pred, ref):
    """A prediction is a true positive if its stop codon (3' end) and strand match a reference CDS."""
    P = set(zip(pred["strand"], pred["stop"]))
    R = set(zip(ref["strand"], ref["stop"]))
    tp = len(P & R)
    return {"predicted": len(P), "reference": len(R), "TP": tp, "FP": len(P) - tp, "FN": len(R) - tp,
            "sensitivity": round(tp / len(R), 3), "PPV": round(tp / len(P), 3)}
'''


def _exec(src, extra=None):
    ns = {"pd": pd, "Seq": Seq}
    if extra:
        ns.update(extra)
    exec(src, ns)
    return ns


H = _exec(ORF_CODE + PRED_CODE)


def _h(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def facts():
    f = {}
    lam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")
    orfs = H["find_orfs"](lam.seq, 90)
    f["lam_orfs"] = {m: int((orfs.length_nt >= m).sum()) for m in (90, 300, 600)}
    ref_l = H["read_reference"](DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv")
    f["lam_glim"] = H["evaluate"](H["read_glimmer"](EXP / "glimmer3_lambda.predict"), ref_l)
    f["lam_prod"] = H["evaluate"](H["read_prodigal_gff"](EXP / "prodigal_lambda.gff"), ref_l)
    ref_k = H["read_reference"](DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv")
    f["k12_glim"] = H["evaluate"](H["read_glimmer"](EXP / "glimmer3_ecoli_k12.predict"), ref_k)
    p = pd.read_csv(EXP / "prodigal_ecoli_k12.tsv", sep="\t")
    p["stop"] = p["end"].where(p["strand"] == "+", p["start"])
    f["k12_prod"] = H["evaluate"](p, ref_k)
    ref_c = H["read_reference"](DATA_DIR / "contigs" / "o157_lee_contig_refseq_cds.tsv")
    gl = H["read_glimmer"](EXP / "glimmer3_o157_lee_contig.predict")
    f["lee_glim"] = H["evaluate"](gl, ref_c)
    f["lee_prod"] = H["evaluate"](H["read_prodigal_gff"](EXP / "prodigal_o157_lee_contig.gff"), ref_c)
    missed = ref_c[~ref_c.set_index(["strand", "stop"]).index.isin(list(zip(gl.strand, gl.stop)))]
    f["lee_missed"] = sorted(missed["gene"].replace("", pd.NA).fillna(missed["locus_tag"]))
    contig = SeqIO.read(DATA_DIR / "contigs" / "o157_lee_contig_20kb.fasta", "fasta")
    s = str(contig.seq).upper()
    f["lee_gc"] = round(100 * (s.count("G") + s.count("C")) / len(s), 1)
    f["lee_orfs300"] = len(H["find_orfs"](s, 300))
    # BLAST region
    b = pd.read_csv(EXP / "blastp_k12_region_vs_swissprot_subset.tsv", sep="\t")
    pred_ids = [r.id for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_region_predicted_proteins.fasta", "fasta")]
    f["region_n"] = len(pred_ids)
    f["region_nohit"] = sorted(set(pred_ids) - set(b.qseqid))
    best = b.sort_values("bitscore", ascending=False).drop_duplicates("qseqid")
    f["region_strong"] = int(((best.pident >= 40) & (best.qcovs >= 70)).sum())
    # GO
    go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\t", keep_default_na=False)
    f["go_rows"] = len(go)
    f["go_genes"] = go.locus_tag.nunique()
    exp_codes = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
    f["go_iea_pct"] = round(100 * (go.evidence == "IEA").mean(), 1)
    f["go_exp_pct"] = round(100 * go.evidence.isin(exp_codes).mean(), 1)
    f["go_top_ev"] = go.evidence.value_counts().index[0]
    dnak = go[go.gene == "dnaK"]
    f["dnak_terms"] = dnak.go_id.nunique()
    f["dnak_bp_exp"] = dnak[(dnak.aspect == "P") & dnak.evidence.isin(exp_codes)].go_id.nunique()
    fold = go[(go.go_id == "GO:0006457")]
    f["folding_genes"] = fold.locus_tag.nunique()
    f["folding_exp_genes"] = fold[fold.evidence.isin(exp_codes)].locus_tag.nunique()
    kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\t")
    f["kegg_glyc"] = kegg[kegg.pathway_id == "eco00010"].locus_tag.nunique()
    f["kegg_gapA"] = kegg[kegg.gene == "gapA"].pathway_id.nunique()
    # comparative
    for a, bb, key in [("k12", "o157", "eco"), ("mgen", "mpneu", "myc")]:
        x = pd.read_csv(EXP / f"blastp_{a}_vs_{bb}_besthits.tsv", sep="\t")
        y = pd.read_csv(EXP / f"blastp_{bb}_vs_{a}_besthits.tsv", sep="\t")
        fy = dict(zip(y.qseqid, y.sseqid))
        rbh = x[[fy.get(s) == q for q, s in zip(x.qseqid, x.sseqid)]]
        f[key + "_rbh"] = len(rbh)
        f[key + "_rbh_pid"] = round(rbh.pident.mean(), 1)
        f[key + "_xhits"] = len(x)
        f[key + "_yhits"] = len(y)
    mg = H["read_reference"](DATA_DIR / "annotation" / "mgenitalium_NC_000908_features.tsv")
    mp = H["read_reference"](DATA_DIR / "annotation" / "mpneumoniae_NC_000912_features.tsv")
    f["mgen_prot"] = mg.protein_id.replace("", pd.NA).dropna().nunique()
    f["mpneu_prot"] = mp.protein_id.replace("", pd.NA).dropna().nunique()
    f["myc_frac"] = round(f["myc_rbh"] / f["mgen_prot"], 3)
    k1 = H["read_reference"](DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv")
    o1 = H["read_reference"](DATA_DIR / "annotation" / "ecoli_o157_NC_002695_features.tsv")
    f["k12_prot"] = k1.protein_id.replace("", pd.NA).dropna().nunique()
    f["o157_prot"] = o1.protein_id.replace("", pd.NA).dropna().nunique()
    bn = pd.read_csv(EXP / "blastn_k12_vs_o157_genome.tsv", sep="\t")
    f["blastn_n"] = len(bn)
    f["blastn_longest"] = int(bn.length.max())
    return f


F = facts()


# ---------------------------------------------------------------------------
# Course notebooks
# ---------------------------------------------------------------------------
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U03_C1", "Finding Open Reading Frames", 3, "Course", 35, "★☆☆",
                    "Lecture L17, Practical S03 (EMBOSS getorf, NCBI ORFfinder)"),
        md("""
        ## 1. What you will learn
        - **Find** every ATG-to-stop open reading frame (ORF) in the six reading frames of a genome [LO4].
        - **Explain** why a length cut-off is needed and what it costs [LO4].
        - **Check** your ORF finder against EMBOSS `getorf` run on the same sequence [LO4].
        """),
        md("""
        ## 2. Biological question
        Bacteriophage lambda (NC_001416.1, 48,502 bp) has 73 annotated protein-coding genes. If we knew nothing but the
        sequence, how many candidate genes would a simple ORF scan propose, and how many of them are real?
        """),
        setup_cell("U03_C1", "import pandas as pd\nimport matplotlib.pyplot as plt\nfrom Bio import SeqIO\nfrom Bio.Seq import Seq\n"
                   + ORF_CODE + PRED_CODE),
        md("""
        ## 3. Concept 1 — six reading frames
        A DNA sequence can be read in three frames on the given strand and three on the reverse complement. An ORF here is
        a stretch that starts with ATG and runs, codon by codon, to the first in-frame stop codon (TAA, TAG or TGA).
        """),
        code("""
        lam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")
        print(lam.id, len(lam.seq), "bp")
        for frame in range(3):
            prot = lam.seq[frame: frame + 60].translate(table=11)
            print(f"frame +{frame + 1}: {prot}")
        rc = lam.seq.reverse_complement()
        for frame in range(3):
            print(f"frame -{frame + 1}: {rc[frame: frame + 60].translate(table=11)}")
        """),
        md("""
        `*` marks a stop codon. Stops are frequent in random sequence (3 of 64 codons, about one every 21 codons), so a long
        stretch without stops is unlikely to arise by chance. That is the logic behind ORF finding.

        ## 4. Concept 2 — scanning the genome
        `find_orfs()` (in the setup cell) reports ATG-to-stop ORFs on both strands. Its length rule matches EMBOSS
        `getorf -find 1`, which measures the ORF without its stop codon.
        """),
        code("""
        orfs = find_orfs(lam.seq, min_nt=90)
        counts = {m: int((orfs.length_nt >= m).sum()) for m in (90, 300, 600)}
        print("ORFs at three cut-offs (nt):", counts)

        getorf = pd.read_csv(DATA_DIR / "expected" / "getorf_lambda_counts.tsv", sep="\\t")
        getorf
        """),
        md("""
        The counts should equal the `getorf` column exactly; if they do, our code implements the same rule as the tool.

        **Try it.** Change the start codon rule to also accept GTG and TTG (bacteria use them for about 10 % of genes).
        How much does the 90-nt count grow?

        **Common mistakes**
        - Using the standard genetic code start rule blindly: bacterial genes use table 11, where GTG and TTG can start translation.
        - Forgetting the reverse strand: about half of lambda's genes are on the minus strand.
        """),
        md("""
        ## 5. Concept 3 — length versus truth
        Compare the ORFs with the RefSeq annotation by their stop codon: two ORFs in the same frame that share a stop
        are the same gene with different possible starts.
        """),
        code("""
        ref = read_reference(DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv")
        orfs["stop"] = orfs["end"].where(orfs["strand"] == "+", orfs["start"])
        rows = []
        for m in (90, 150, 300, 450, 600, 900):
            o = orfs[orfs.length_nt >= m]
            rows.append({"min_nt": m, **evaluate(o, ref)})
        table = pd.DataFrame(rows)
        table
        """),
        code("""
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.plot(table.min_nt, table.sensitivity, "o-", label="sensitivity (real genes found)")
        ax.plot(table.min_nt, table.PPV, "s-", label="PPV (ORFs that are real genes)")
        ax.set_xlabel("minimum ORF length (nt)"); ax.set_ylabel("fraction"); ax.set_ylim(0, 1.05)
        ax.set_title("Lambda: ORF length cut-off"); ax.legend()
        plt.tight_layout(); plt.savefig(OUT_DIR / "orf_cutoff.png", dpi=110); plt.show()
        """),
        md("""
        A short cut-off finds nearly all genes but most ORFs are not genes (low PPV); a long cut-off is precise but misses
        short genes. Gene finders such as GLIMMER and Prodigal escape this trade-off by scoring codon usage instead of
        relying on length alone (U03_C2).

        **Try it.** Which lambda genes are shorter than 300 nt? Print `ref[ref.length_bp < 300][["gene", "length_bp", "product"]]`.

        ## 6. Compare with the tool
        In Practical S03 you run `getorf -sequence lambda_NC_001416.fasta -minsize 300 -find 1 -table 0` and paste the
        same genome into NCBI ORFfinder. The reference output is `data/expected/getorf_lambda_min300.fasta`.

        ## 7. Summary
        1. ORFs are found by translating all six frames and keeping ATG-to-stop stretches.
        2. Stops are common in random DNA, so long ORFs are likely genes.
        3. A length cut-off trades sensitivity against precision.
        4. Our scanner reproduces EMBOSS getorf exactly.

        | Function | What it did |
        |---|---|
        | `seq.translate(table=11)` | translate with the bacterial code |
        | `seq.reverse_complement()` | the other strand |
        | `find_orfs(seq, min_nt)` | six-frame ATG-to-stop scan |
        | `evaluate(pred, ref)` | stop-codon match against the annotation |

        ## 8. Next
        `U03_C2_Evaluating_Gene_Predictions`.
        """),
    ]
    return nb


def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U03_C2", "Evaluating Gene Predictions", 3, "Course", 40, "★★☆",
                    "Lectures L18–L19, Practicals S04–S05 (GLIMMER, Prodigal)", "U03_C1"),
        md("""
        ## 1. What you will learn
        - **Read** GLIMMER3 and Prodigal output files [LO4].
        - **Compute** sensitivity and positive predictive value of a gene prediction against a reference annotation [LO4].
        - **Explain** why start codons are harder to predict than stop codons [LO4].
        """),
        md("""
        ## 2. Biological question
        GLIMMER 3.02 and Prodigal 2.6.3 were run on lambda and on the complete *E. coli* K-12 MG1655 genome
        (NC_000913.3). Their outputs are in `data/expected/` (commands in `tool_runs.tsv`). How close do they come to the
        curated RefSeq annotation, and where do they disagree?
        """),
        setup_cell("U03_C2", "import pandas as pd\nimport matplotlib.pyplot as plt\n" + PRED_CODE),
        md("""
        ## 3. Concept 1 — reading the outputs
        A GLIMMER `.predict` line is `orfID start end frame score`. On the minus strand start > end. Prodigal writes GFF3
        (we also saved its K-12 result as a table).
        """),
        code("""
        print(open(DATA_DIR / "expected" / "glimmer3_lambda.predict").read()[:400])
        glim_l = read_glimmer(DATA_DIR / "expected" / "glimmer3_lambda.predict")
        prod_l = read_prodigal_gff(DATA_DIR / "expected" / "prodigal_lambda.gff")
        ref_l = read_reference(DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv")
        print(len(glim_l), "GLIMMER genes |", len(prod_l), "Prodigal genes |", len(ref_l), "RefSeq CDS")
        """),
        md("""
        Lambda has 73 CDS records but only 71 distinct stop codons: two pairs of genes share a stop (in-frame overlapping
        genes made from alternative start sites), so the reference set below has 71 members.

        ## 4. Concept 2 — sensitivity and PPV
        - **True positive (TP):** a predicted gene whose stop codon and strand match a reference CDS.
        - **Sensitivity** = TP / reference genes (how many real genes were found).
        - **PPV** (often called specificity in gene-finding papers) = TP / predicted genes (how many predictions are real).
        """),
        code("""
        res = pd.DataFrame([{"genome": "lambda", "tool": "GLIMMER 3.02", **evaluate(glim_l, ref_l)},
                            {"genome": "lambda", "tool": "Prodigal 2.6.3 (meta)", **evaluate(prod_l, ref_l)}])
        ref_k = read_reference(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv")
        glim_k = read_glimmer(DATA_DIR / "expected" / "glimmer3_ecoli_k12.predict")
        prod_k = pd.read_csv(DATA_DIR / "expected" / "prodigal_ecoli_k12.tsv", sep="\\t")
        prod_k["stop"] = prod_k["end"].where(prod_k["strand"] == "+", prod_k["start"])
        res = pd.concat([res, pd.DataFrame([{"genome": "E. coli K-12", "tool": "GLIMMER 3.02", **evaluate(glim_k, ref_k)},
                                             {"genome": "E. coli K-12", "tool": "Prodigal 2.6.3", **evaluate(prod_k, ref_k)}])])
        res
        """),
        md("""
        Both tools find more than nine in ten K-12 genes. Note the lambda case: a 48-kb phage is too short to train a
        codon model on, so GLIMMER (trained on the phage itself with `long-orfs`) does less well than Prodigal in metagenomic mode,
        which uses pre-trained models.

        **Common mistakes**
        - Counting a prediction as wrong because its start differs: by convention gene-level accuracy is judged on the stop.
        - Treating the RefSeq annotation as perfect truth: it is itself partly a prediction, so some "false positives" may be real genes.
        """),
        md("""
        ## 5. Concept 3 — start codons
        Among genes whose stop matches, how often does the predicted start agree too?
        """),
        code("""
        ref_k["ref_start"] = ref_k["start"].where(ref_k["strand"] == "+", ref_k["end"])
        for name, p in [("GLIMMER", glim_k), ("Prodigal", prod_k)]:
            p = p.copy()
            p["pred_start"] = p["start"].where(p["strand"] == "+", p["end"])
            m = p.merge(ref_k, on=["strand", "stop"])
            same = (m.pred_start == m.ref_start).sum()
            print(f"{name:9s}: start agrees for {same} of {len(m)} matched genes ({100 * same / len(m):.1f} %)")
        """),
        md("""
        Prodigal agrees with the reference start much more often, because it models the ribosome-binding site
        (Shine–Dalgarno motif) upstream of each candidate start. The RefSeq starts for K-12 have been checked by
        N-terminal protein sequencing for many genes, which makes them a good test.

        **Try it.** Plot the length distribution of GLIMMER false positives against true positives. Are the false positives shorter?

        ## 6. Compare with the tool
        In Practicals S04–S05 you run these exact commands (GLIMMER: `long-orfs`, `extract`, `build-icm`, `glimmer3 -o50 -g110 -t30`;
        Prodigal: `prodigal -i genome.fasta -f gff`). Your numbers should match this table.

        ## 7. Summary
        1. Gene predictions are compared with a reference by stop codon and strand.
        2. Sensitivity = TP/reference; PPV = TP/predicted.
        3. On *E. coli* K-12 both tools exceed 0.9 on both measures; small genomes are harder to train on.
        4. Start codon choice is the main source of disagreement; RBS modelling helps.

        | Function | What it did |
        |---|---|
        | `read_glimmer`, `read_prodigal_gff` | parse tool outputs |
        | `evaluate(pred, ref)` | TP, FP, FN, sensitivity, PPV |
        | `df.merge(other, on=[...])` | match predictions to reference genes |

        ## 8. Next
        `U03_C3_Function_from_BLAST_Hits`, then `U03_P1_Gene_Finding`.
        """),
    ]
    return nb


def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U03_C3", "Function from BLAST Hits", 3, "Course", 35, "★★☆",
                    "Lecture L20, Practical S06 (BLASTP)", "U03_C2"),
        md("""
        ## 1. What you will learn
        - **Read** BLAST tabular output (outfmt 6) [LO5].
        - **Apply** identity, coverage and E-value thresholds before transferring a function [LO5].
        - **Recognise** predictions that have no homolog and what that means [LO4, LO5].
        """),
        md("""
        ## 2. Biological question
        GLIMMER predicted genes in the first 15 kb of the *E. coli* K-12 genome. We translated them
        (`ecoli_k12_region_predicted_proteins.fasta`) and ran BLASTP 2.17.0 against reviewed Swiss-Prot proteins of
        *Salmonella* Typhimurium LT2 and *Bacillus subtilis* 168. Can we name these genes from their best hits?
        """),
        setup_cell("U03_C3", "import pandas as pd\nfrom Bio import SeqIO"),
        code("""
        cols = "qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs".split()
        hits = pd.read_csv(DATA_DIR / "expected" / "blastp_k12_region_vs_swissprot_subset.tsv", sep="\\t")
        print(hits.columns.tolist() == cols)
        preds = {r.id: r.description for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_region_predicted_proteins.fasta", "fasta")}
        print(len(preds), "predicted proteins;", hits.qseqid.nunique(), "have at least one hit (E <= 1e-5)")
        hits.head()
        """),
        md("""
        ## 3. Concept 1 — the best hit per query
        Sort by bit score (higher is better; it does not depend on database size) and keep the first hit of each query.
        """),
        code("""
        best = hits.sort_values("bitscore", ascending=False).drop_duplicates("qseqid").sort_values("qseqid")
        best["species"] = best.sseqid.str.split("_").str[-1]
        best[["qseqid", "sseqid", "species", "pident", "qcovs", "evalue", "bitscore"]]
        """),
        md("""
        Swiss-Prot entry names have the form `GENE_SPECIES`, so `KHSE_SALTY` is homoserine kinase of *Salmonella*
        Typhimurium and `THRC_BACSU` threonine synthase of *B. subtilis*.

        ## 4. Concept 2 — when is a hit good enough?
        A widely used rule of thumb for transferring function between bacterial proteins: identity ≥ 40 % over ≥ 70 % of
        the query, with E ≤ 1e-10. Below about 30 % identity the same fold may carry a different activity.
        """),
        code("""
        best["transfer"] = (best.pident >= 40) & (best.qcovs >= 70) & (best.evalue <= 1e-10)
        no_hit = sorted(set(preds) - set(best.qseqid))
        print("confident transfers:", int(best.transfer.sum()), "| weak hits:", int((~best.transfer).sum()), "| no hit:", no_hit)
        """),
        md("""
        ## 5. Concept 3 — check against the curated annotation
        The predicted genes sit in a region whose RefSeq annotation is known (thrLABC operon, dnaK and neighbours).
        Join by stop coordinate to see whether the BLAST names agree.
        """),
        code("""
        ref = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        ref = ref[(ref.type == "CDS") & (ref.end <= 15000)].copy()
        ref["stop"] = ref["end"].where(ref["strand"] == "+", ref["start"])
        rows = []
        for q, desc in preds.items():
            a, b = [int(x) for x in desc.split("prediction ")[1].split()[0].split("..")]
            strand = "+" if a < b else "-"
            stop = max(a, b) if strand == "+" else min(a, b)
            r = ref[(ref.stop == stop) & (ref.strand == strand)]
            h = best[best.qseqid == q]
            rows.append({"query": q, "refseq_gene": r.gene.iloc[0] if len(r) else "(none)",
                         "refseq_product": r["product"].iloc[0][:40] if len(r) else "",
                         "best_hit": h.sseqid.iloc[0].split("|")[-1] if len(h) else "(no hit)",
                         "pident": h.pident.iloc[0] if len(h) else None})
        pd.DataFrame(rows)
        """),
        md("""
        Most names agree. Look at the queries with no hit or weak hits:
        - A prediction on the strand opposite a real gene, with no hit, is probably a GLIMMER false positive (a "shadow" ORF).
        - `yaaW`-type genes of unknown function have no homolog in these two species; absence of a hit is not proof that a gene is
          not real.
        - `thrA` (aspartokinase–homoserine dehydrogenase) hits *B. subtilis* aspartokinases only over part of its length: it is a
          fused bifunctional protein, so coverage is low even though the hit is real.

        **Common mistakes**
        - Copying the description of the top hit without checking identity and coverage.
        - Transferring a function from a hit that is itself annotated "putative" or "uncharacterized" (annotation error propagation).

        ## 6. Compare with the tool
        Practical S06 runs the same search:
        `makeblastdb -in swissprot_subset_salmonella_bsubtilis.fasta -dbtype prot -out sp_subset -parse_seqids`, then
        `blastp -query ecoli_k12_region_predicted_proteins.fasta -db sp_subset -evalue 1e-5 -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs"`.
        Run one query on the NCBI BLAST web page against full Swiss-Prot and compare.

        ## 7. Summary
        1. outfmt 6 gives one line per hit; sort by bit score and keep one per query.
        2. Transfer function only with high identity over most of the protein.
        3. Proteins without hits may be false predictions or genuinely novel genes.
        4. Fusion and multidomain proteins give partial coverage.

        | Function | What it did |
        |---|---|
        | `drop_duplicates("qseqid")` | best hit per query after sorting |
        | `str.split("_").str[-1]` | species code from a Swiss-Prot name |

        ## 8. Next
        `U03_C4_Gene_Ontology_Annotations`.
        """),
    ]
    return nb


def c4():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U03_C4", "Gene Ontology Annotations", 3, "Course", 35, "★★☆",
                    "Lectures L21–L22, Practicals S07–S08 (InterPro, QuickGO, KEGG)", "U03_C3"),
        md("""
        ## 1. What you will learn
        - **Read** a Gene Ontology annotation table (from the EcoCyc GAF file) [LO5].
        - **Distinguish** the three GO aspects and experimental from electronic evidence codes [LO5].
        - **Look up** KEGG pathway membership for a gene [LO5].
        """),
        md("""
        ## 2. Biological question
        What is known about the function of the chaperone DnaK, and how much of what *E. coli* annotation databases say
        rests on experiments rather than computational inference?
        """),
        setup_cell("U03_C4", "import pandas as pd\nimport matplotlib.pyplot as plt"),
        code("""
        go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\\t", keep_default_na=False)
        names = pd.read_csv(DATA_DIR / "function" / "go_term_names.tsv", sep="\\t").set_index("go_id")
        print(open(DATA_DIR / "function" / "GO_SOURCE.txt").read())
        print(len(go), "annotations for", go.locus_tag.nunique(), "genes")
        go.head()
        """),
        md("""
        ## 3. Concept 1 — three aspects
        GO has three independent ontologies: **F** molecular function (what the protein does), **P** biological process (which
        larger process it contributes to) and **C** cellular component (where it acts).
        """),
        code("""
        dnak = go[go.gene == "dnaK"].copy()
        dnak["name"] = dnak.go_id.map(names["name"])
        print(dnak.aspect.value_counts().to_dict())
        dnak[["aspect", "go_id", "name", "evidence", "reference"]].sort_values(["aspect", "evidence"]).head(20)
        """),
        md("""
        ## 4. Concept 2 — evidence codes
        Every annotation carries an evidence code. Experimental codes (EXP, IDA, IPI, IMP, IGI, IEP) cite a paper describing
        an experiment; IEA (Inferred from Electronic Annotation) is assigned automatically, for example from InterPro domains,
        and is not reviewed by a curator.
        """),
        code("""
        EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
        ev = go.evidence.value_counts()
        print(ev.head(10))
        print(f"IEA: {100 * (go.evidence == 'IEA').mean():.1f} % | experimental: {100 * go.evidence.isin(EXPERIMENTAL).mean():.1f} %")
        fig, ax = plt.subplots(figsize=(7, 3.5))
        ev.head(12).plot.bar(ax=ax, color=["tab:red" if c in EXPERIMENTAL else "tab:grey" for c in ev.head(12).index])
        ax.set_ylabel("annotations"); ax.set_title("E. coli K-12 GO evidence codes (red = experimental)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "evidence_codes.png", dpi=110); plt.show()
        """),
        md("""
        *E. coli* K-12 is one of the best-studied organisms, yet a large share of its GO annotations is electronic. For a less
        studied bacterium almost everything would be IEA.

        **Try it.** Which genes have **only** IEA annotations? Count them with
        `go.groupby("locus_tag").evidence.apply(lambda s: set(s) == {"IEA"}).sum()`.

        **Common mistakes**
        - Reading a GO term as a fact without checking its evidence code.
        - Ignoring the qualifier column: `NOT` means the function was shown to be absent.

        ## 5. Concept 3 — genes for a process
        Find all genes annotated to *protein folding* (GO:0006457), and those supported by experiment.
        """),
        code("""
        fold = go[go.go_id == "GO:0006457"]
        print(names.loc["GO:0006457", "name"], "->", fold.locus_tag.nunique(), "genes;",
              fold[fold.evidence.isin(EXPERIMENTAL)].locus_tag.nunique(), "with experimental evidence")
        sorted(fold[fold.evidence.isin(EXPERIMENTAL)].gene.unique())
        """),
        md("""
        Annotations are usually made to the most specific term; a full search would also collect genes annotated to the
        child terms of GO:0006457 (QuickGO does this when you tick "include descendants").

        ## 6. Concept 4 — KEGG pathways
        KEGG groups genes into pathway maps. `ecoli_k12_kegg_pathways.tsv` was taken from the KEGG REST API (`link/pathway/eco`).
        """),
        code("""
        kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\\t")
        print(kegg[kegg.gene == "gapA"][["pathway_id", "pathway_name"]].to_string(index=False))
        per = kegg.groupby(["pathway_id", "pathway_name"]).locus_tag.nunique().sort_values(ascending=False)
        per.head(10)
        """),
        md("""
        ## 7. Compare with the tool
        Practicals S07–S08: search `dnaK` (UniProt P0A6Y8) in QuickGO and AmiGO 2 and compare the term list with `dnak`;
        open the KEGG map `eco00010` and colour the genes present in K-12.

        ## 8. Summary
        1. GO annotations link a gene to function, process and component terms.
        2. Evidence codes separate experiments from electronic inference.
        3. Even for *E. coli* a large fraction of annotations is IEA.
        4. KEGG places genes in pathway maps; one gene can be in many maps.

        | Function | What it did |
        |---|---|
        | `series.map(names["name"])` | attach term names |
        | `isin(EXPERIMENTAL)` | filter by evidence |
        | `groupby(...).nunique()` | genes per pathway |

        ## 9. Next
        `U03_C5_Comparing_Two_Genomes`.
        """),
    ]
    return nb


def c5():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U03_C5", "Comparing Two Genomes", 3, "Course", 40, "★★☆",
                    "Lecture L23, Practicals S10–S11 (comparative genomics)", "U03_C3"),
        md("""
        ## 1. What you will learn
        - **Identify** orthologs between two genomes as reciprocal best BLAST hits (RBH) [LO6].
        - **Draw** a genome-to-genome dot plot from BLASTN alignments [LO6].
        - **List** strain-specific genes and interpret them [LO6].
        """),
        md("""
        ## 2. Biological question
        *E. coli* K-12 MG1655 is a harmless laboratory strain (4.64 Mb); O157:H7 Sakai is a food-borne pathogen (5.50 Mb).
        Where do the extra 0.86 Mb come from, and which genes make Sakai a pathogen?
        """),
        setup_cell("U03_C5", "import pandas as pd\nimport matplotlib.pyplot as plt"),
        code("""
        kv = pd.read_csv(DATA_DIR / "expected" / "blastp_k12_vs_o157_besthits.tsv", sep="\\t")
        ov = pd.read_csv(DATA_DIR / "expected" / "blastp_o157_vs_k12_besthits.tsv", sep="\\t")
        feat_k = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        feat_o = pd.read_csv(DATA_DIR / "annotation" / "ecoli_o157_NC_002695_features.tsv", sep="\\t", keep_default_na=False)
        prot_k = set(feat_k.protein_id) - {""}
        prot_o = set(feat_o.protein_id) - {""}
        print(len(prot_k), "K-12 proteins;", len(prot_o), "Sakai proteins")
        print(len(kv), "K-12 proteins have a Sakai hit;", len(ov), "Sakai proteins have a K-12 hit")
        """),
        md("""
        ## 3. Concept 1 — reciprocal best hits
        Protein *a* in genome A and *b* in genome B are taken as orthologs if *b* is *a*'s best hit **and** *a* is *b*'s best
        hit. One-way best hits can pair a gene with a paralog.
        """),
        code("""
        back = dict(zip(ov.qseqid, ov.sseqid))
        kv["rbh"] = [back.get(s) == q for q, s in zip(kv.qseqid, kv.sseqid)]
        rbh = kv[kv.rbh]
        print("RBH pairs:", len(rbh), "| mean identity:", round(rbh.pident.mean(), 1), "%")
        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.hist(rbh.pident, bins=50, color="tab:blue")
        ax.set_xlabel("% identity of RBH pair"); ax.set_ylabel("pairs"); ax.set_yscale("log")
        ax.set_title("K-12 vs Sakai orthologs")
        plt.tight_layout(); plt.savefig(OUT_DIR / "rbh_identity.png", dpi=110); plt.show()
        """),
        md("""
        Most orthologs are more than 98 % identical: the two strains shared an ancestor recently. The variation lies mainly in
        which genes are present.

        ## 4. Concept 2 — dot plot of the two chromosomes
        `blastn_k12_vs_o157_genome.tsv` keeps BLASTN alignments ≥ 1 kb between the two complete chromosomes.
        """),
        code("""
        bn = pd.read_csv(DATA_DIR / "expected" / "blastn_k12_vs_o157_genome.tsv", sep="\\t")
        fig, ax = plt.subplots(figsize=(6, 6))
        for _, r in bn.iterrows():
            colour = "tab:blue" if r.o157_end > r.o157_start else "tab:red"
            ax.plot([r.k12_start / 1e6, r.k12_end / 1e6], [r.o157_start / 1e6, r.o157_end / 1e6], color=colour, lw=1.5)
        ax.set_xlabel("E. coli K-12 (Mb)"); ax.set_ylabel("E. coli O157:H7 Sakai (Mb)")
        ax.set_title("BLASTN alignments >= 1 kb (blue: same strand, red: inverted)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "dotplot.png", dpi=110); plt.show()
        covered = sum(bn.length)
        print(len(bn), "alignments; K-12 bases in alignments (overlaps counted twice):", covered)
        """),
        md("""
        The near-diagonal line shows conserved gene order (synteny). The gaps in it are insertions: Sakai carries
        prophages and genomic islands absent from K-12, and K-12 has a few islands of its own.

        ## 5. Concept 3 — strain-specific genes
        """),
        code("""
        rbh_o = set(rbh.sseqid)
        only_o = feat_o[(feat_o.type == "CDS") & (feat_o.protein_id != "") & ~feat_o.protein_id.isin(rbh_o)]
        print(len(only_o), "Sakai proteins have no K-12 ortholog (no RBH)")
        keywords = ["Shiga", "T3SS", "intimin", "type III", "phage", "transposase", "hemolysin"]
        for k in keywords:
            print(f"{k:12s}", only_o["product"].str.contains(k, case=False).sum())
        only_o[only_o["product"].str.contains("Shiga|intimin", case=False)][["locus_tag", "gene", "product"]]
        """),
        md("""
        The Sakai-specific set is rich in phage genes (Shiga toxin genes *stx1* and *stx2* are carried by prophages) and in
        the type III secretion system of the LEE island, which you analyse in U03_P1.

        **Common mistakes**
        - Counting a gene as absent because its RBH failed: it may be present as a fragment or a pseudogene.
        - Forgetting plasmids: pO157 (NC_002128) is not in this comparison.

        ## 6. Compare with the tool
        Practicals S10–S11 view the same comparison in a genome browser (NCBI Genome Data Viewer) and in KEGG (`eco` vs `ecs`).

        ## 7. Summary
        1. Reciprocal best hits are a simple, widely used ortholog definition.
        2. K-12 and Sakai share most genes at > 98 % identity, in the same order.
        3. Sakai-specific DNA is mostly prophages and islands carrying virulence genes.

        | Function | What it did |
        |---|---|
        | `dict(zip(...))` | reverse best-hit lookup |
        | `ax.plot([x1, x2], [y1, y2])` | one alignment segment in the dot plot |

        ## 8. Next
        `U03_P2_Function_and_Comparison`.
        """),
    ]
    return nb


# ---------------------------------------------------------------------------
# Practice notebooks
# ---------------------------------------------------------------------------
def p1():
    intro = """
    ## How to use this notebook
    The contig `data/contigs/o157_lee_contig_20kb.fasta` is a 20-kb piece of the *E. coli* O157:H7 Sakai chromosome
    (NC_002695.2:4,586,583–4,606,582) containing the LEE pathogenicity island. GLIMMER 3.02 and Prodigal 2.6.3 predictions
    for it are in `data/expected/`; RefSeq CDS are in `data/contigs/o157_lee_contig_refseq_cds.tsv`.
    The setup cell defines `find_orfs`, `read_glimmer`, `read_prodigal_gff`, `read_reference` and `evaluate` (as in U03_C1–C2).
    """
    setup = "import pandas as pd\nimport hashlib\nfrom Bio import SeqIO\nfrom Bio.Seq import Seq\n" + ORF_CODE + PRED_CODE
    lp = F["lee_prod"]
    lg = F["lee_glim"]
    missed_hash = _h("U03_P1" + ",".join(F["lee_missed"]))
    ex = [
        Exercise("Ex 3.1", "★", "GC content of the contig",
                 "Genomic islands acquired by horizontal transfer often differ in GC from the host chromosome (50.5 % for Sakai).",
                 "Load the contig and compute its GC percentage as `gc` (1 decimal).",
                 "a value clearly below 50.5.",
                 """
                 contig = SeqIO.read(DATA_DIR / "contigs" / "o157_lee_contig_20kb.fasta", "fasta")
                 s = str(contig.seq).upper()
                 gc = ...
                 gc
                 """,
                 """
                 contig = SeqIO.read(DATA_DIR / "contigs" / "o157_lee_contig_20kb.fasta", "fasta")
                 s = str(contig.seq).upper()
                 gc = round(100 * (s.count("G") + s.count("C")) / len(s), 1)
                 gc
                 """,
                 f"""
                 assert abs(gc - {F['lee_gc']}) < 0.05, f"{{gc}} is not right: count G and C, divide by the length, times 100"
                 print("Ex 3.1 passed")
                 """, section="## Warm-up ★"),
        Exercise("Ex 3.2", "★", "ORFs of at least 300 nt",
                 "An ORF scan gives the upper bound of candidate genes.",
                 "Use `find_orfs` to count ORFs of at least 300 nt in the contig; store the count in `n_orfs`.",
                 "a few dozen.",
                 """
                 orfs = ...
                 n_orfs = ...
                 n_orfs
                 """,
                 """
                 orfs = find_orfs(s, min_nt=300)
                 n_orfs = len(orfs)
                 n_orfs
                 """,
                 f"""
                 assert n_orfs == {F['lee_orfs300']}, f"{{n_orfs}}: call find_orfs(s, min_nt=300)"
                 print("Ex 3.2 passed")
                 """),
        Exercise("Ex 3.3", "★★", "Evaluate GLIMMER on the contig",
                 "GLIMMER was trained on the whole Sakai genome, then its predictions inside the contig were kept.",
                 "Read the GLIMMER predictions and the RefSeq CDS; store `evaluate(...)` in `res_g`.",
                 "a dictionary with TP, FP, FN, sensitivity and PPV.",
                 """
                 glim = read_glimmer(DATA_DIR / "expected" / "glimmer3_o157_lee_contig.predict")
                 ref = ...
                 res_g = ...
                 res_g
                 """,
                 """
                 glim = read_glimmer(DATA_DIR / "expected" / "glimmer3_o157_lee_contig.predict")
                 ref = read_reference(DATA_DIR / "contigs" / "o157_lee_contig_refseq_cds.tsv")
                 res_g = evaluate(glim, ref)
                 res_g
                 """,
                 f"""
                 assert res_g["TP"] == {lg['TP']} and res_g["reference"] == {lg['reference']}, "use evaluate(glim, ref)"
                 print("Ex 3.3 passed: sensitivity", res_g["sensitivity"], "PPV", res_g["PPV"])
                 """, section="## Core ★★"),
        Exercise("Ex 3.4", "★★", "Which genes did GLIMMER miss?",
                 "Missed genes tell you what the model finds hard.",
                 "Make `missed`, a sorted list of the gene names (or locus tags where the gene name is empty) of RefSeq CDS whose stop is not predicted by GLIMMER.",
                 "a short list.",
                 """
                 pred_keys = set(zip(glim.strand, glim.stop))
                 m = ref[[ (st, sp) not in pred_keys for st, sp in zip(ref.strand, ref.stop) ]]
                 missed = sorted(...)
                 missed
                 """,
                 """
                 pred_keys = set(zip(glim.strand, glim.stop))
                 m = ref[[ (st, sp) not in pred_keys for st, sp in zip(ref.strand, ref.stop) ]]
                 missed = sorted(m.gene.where(m.gene != "", m.locus_tag))
                 missed
                 """,
                 f"""
                 assert hashlib.sha256(("U03_P1" + ",".join(missed)).encode()).hexdigest()[:12] == "{missed_hash}", \\
                     "not the right genes: use the gene name, or the locus tag when the name is empty"
                 print("Ex 3.4 passed")
                 """),
        Exercise("Ex 3.5", "★★", "Prodigal on the same contig",
                 "Prodigal (metagenomic mode) was run on the 20-kb contig alone.",
                 "Evaluate `prodigal_o157_lee_contig.gff` against `ref` and store the result in `res_p`.",
                 "sensitivity and PPV to compare with GLIMMER.",
                 """
                 prod = ...
                 res_p = ...
                 res_p
                 """,
                 """
                 prod = read_prodigal_gff(DATA_DIR / "expected" / "prodigal_o157_lee_contig.gff")
                 res_p = evaluate(prod, ref)
                 res_p
                 """,
                 f"""
                 assert res_p["TP"] == {lp['TP']} and res_p["predicted"] == {lp['predicted']}
                 print("Ex 3.5 passed")
                 """),
        Exercise("Ex 3.6", "★★★", "Low-scoring predictions",
                 "GLIMMER's score reflects how gene-like the codon usage is.",
                 "Merge `glim` with `ref` on strand and stop; compute the mean GLIMMER score of true positives (`tp_mean`) and of false positives (`fp_mean`).",
                 "false positives should score lower on average (if there are any).",
                 """
                 tp_keys = set(zip(ref.strand, ref.stop))
                 glim["TP"] = [(st, sp) in tp_keys for st, sp in zip(glim.strand, glim.stop)]
                 tp_mean = ...
                 fp_mean = ...
                 tp_mean, fp_mean
                 """,
                 """
                 tp_keys = set(zip(ref.strand, ref.stop))
                 glim["TP"] = [(st, sp) in tp_keys for st, sp in zip(glim.strand, glim.stop)]
                 tp_mean = glim[glim.TP].score.mean()
                 fp_mean = glim[~glim.TP].score.mean()
                 tp_mean, fp_mean
                 """,
                 """
                 assert abs(tp_mean - glim[glim.TP].score.mean()) < 1e-9
                 print("Ex 3.6 passed")
                 """, section="## Challenge ★★★ (optional)"),
    ]
    reflection = """
    ## Reflection
    1. The LEE island has a lower GC content than the rest of the chromosome. Why might that make it harder for a gene
       finder trained on the whole genome?
    2. GLIMMER's best-scoring prediction on this contig is the IS transposase at the left end. What does an insertion
       sequence next to a pathogenicity island suggest about how the island arrived?
    3. Would you trust a gene prediction with no BLAST hit and a GLIMMER score below 1? What extra evidence would you look for?
    """
    answers = """
    1. Gene finders learn codon usage from the genome. Horizontally acquired genes keep the codon usage of their donor, so
       they score lower and some are missed (as in Ex 3.4), even though they are real.
    2. Mobile elements such as IS elements and phage integrases often flank islands; they point to acquisition by horizontal
       transfer and can mediate insertion or loss of the island.
    3. Not on its own. Look for a ribosome-binding site, conservation in related genomes, a protein-domain match, or
       expression evidence (RNA-seq reads or peptides).
    """
    return build_practice("U03_P1", "Gene Finding", 3, 50, "Lectures L17–L19, Practicals S03–S05", "U03_C1, U03_C2",
                          intro, ex, reflection, extra_setup=setup, reflection_answers=answers)


def p2():
    intro = """
    ## How to use this notebook
    *Mycoplasma genitalium* (NC_000908.2, 580 kb) and *M. pneumoniae* (NC_000912.1, 816 kb) are related wall-less bacteria
    with very small genomes. Their proteomes were compared with BLASTP 2.17.0 in both directions (best hit per query,
    E ≤ 1e-5). The second half of the notebook uses the *E. coli* K-12 GO and KEGG tables from U03_C4.
    """
    setup = "import pandas as pd\nimport hashlib"
    ex = [
        Exercise("Ex 3.7", "★", "Proteome sizes",
                 "A minimal genome encodes few proteins.",
                 "Count distinct non-empty `protein_id` values in the two feature tables as `n_mg` and `n_mp`.",
                 "a few hundred each.",
                 """
                 mg = pd.read_csv(DATA_DIR / "annotation" / "mgenitalium_NC_000908_features.tsv", sep="\\t", keep_default_na=False)
                 mp = pd.read_csv(DATA_DIR / "annotation" / "mpneumoniae_NC_000912_features.tsv", sep="\\t", keep_default_na=False)
                 n_mg = ...
                 n_mp = ...
                 n_mg, n_mp
                 """,
                 """
                 mg = pd.read_csv(DATA_DIR / "annotation" / "mgenitalium_NC_000908_features.tsv", sep="\\t", keep_default_na=False)
                 mp = pd.read_csv(DATA_DIR / "annotation" / "mpneumoniae_NC_000912_features.tsv", sep="\\t", keep_default_na=False)
                 n_mg = mg.loc[mg.protein_id != "", "protein_id"].nunique()
                 n_mp = mp.loc[mp.protein_id != "", "protein_id"].nunique()
                 n_mg, n_mp
                 """,
                 f"""
                 assert (n_mg, n_mp) == ({F['mgen_prot']}, {F['mpneu_prot']}), "count distinct non-empty protein_id values"
                 print("Ex 3.7 passed")
                 """, section="## Warm-up ★"),
        Exercise("Ex 3.8", "★★", "Reciprocal best hits",
                 "Orthologs between the two species.",
                 "Load both best-hit tables and build `rbh`, the rows of the *M. genitalium* → *M. pneumoniae* table that are reciprocal.",
                 "several hundred pairs.",
                 """
                 a = pd.read_csv(DATA_DIR / "expected" / "blastp_mgen_vs_mpneu_besthits.tsv", sep="\\t")
                 b = pd.read_csv(DATA_DIR / "expected" / "blastp_mpneu_vs_mgen_besthits.tsv", sep="\\t")
                 back = ...
                 rbh = a[[ ... for q, s in zip(a.qseqid, a.sseqid)]]
                 len(rbh)
                 """,
                 """
                 a = pd.read_csv(DATA_DIR / "expected" / "blastp_mgen_vs_mpneu_besthits.tsv", sep="\\t")
                 b = pd.read_csv(DATA_DIR / "expected" / "blastp_mpneu_vs_mgen_besthits.tsv", sep="\\t")
                 back = dict(zip(b.qseqid, b.sseqid))
                 rbh = a[[back.get(s) == q for q, s in zip(a.qseqid, a.sseqid)]]
                 len(rbh)
                 """,
                 f"""
                 assert len(rbh) == {F['myc_rbh']}, f"{{len(rbh)}}: a pair is reciprocal when back[s] == q"
                 print("Ex 3.8 passed")
                 """, section="## Core ★★"),
        Exercise("Ex 3.9", "★★", "How much of M. genitalium is shared?",
                 "*M. genitalium* is often described as a near-minimal subset of *M. pneumoniae*.",
                 "Compute `frac`, the fraction of *M. genitalium* proteins with an RBH partner (3 decimals), and `mean_pid`, the mean identity of the RBH pairs (1 decimal).",
                 "most proteins shared, at moderate identity.",
                 """
                 frac = round(..., 3)
                 mean_pid = round(..., 1)
                 frac, mean_pid
                 """,
                 """
                 frac = round(len(rbh) / n_mg, 3)
                 mean_pid = round(rbh.pident.mean(), 1)
                 frac, mean_pid
                 """,
                 f"""
                 assert abs(frac - {F['myc_frac']}) < 0.0015, "divide the RBH count by n_mg"
                 assert abs(mean_pid - {F['myc_rbh_pid']}) < 0.05
                 print("Ex 3.9 passed")
                 """),
        Exercise("Ex 3.10", "★★", "Experimental evidence for E. coli DnaK",
                 "How many biological-process terms for DnaK are backed by experiments?",
                 "From `ecoli_k12_go_annotations.tsv`, count distinct GO IDs for gene `dnaK` with aspect `P` and an experimental evidence code; store as `n_bp_exp`.",
                 "a small integer.",
                 """
                 go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\\t", keep_default_na=False)
                 EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
                 d = go[go.gene == "dnaK"]
                 n_bp_exp = ...
                 n_bp_exp
                 """,
                 """
                 go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\\t", keep_default_na=False)
                 EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
                 d = go[go.gene == "dnaK"]
                 n_bp_exp = d[(d.aspect == "P") & d.evidence.isin(EXPERIMENTAL)].go_id.nunique()
                 n_bp_exp
                 """,
                 f"""
                 assert n_bp_exp == {F['dnak_bp_exp']}, f"{{n_bp_exp}}: filter aspect == 'P' and evidence in EXPERIMENTAL, then count distinct go_id"
                 print("Ex 3.10 passed")
                 """),
        Exercise("Ex 3.11", "★★★", "Glycolysis genes in KEGG",
                 "KEGG map eco00010 is Glycolysis / Gluconeogenesis.",
                 "Count distinct K-12 locus tags in pathway `eco00010` as `n_glyc`, and list the KEGG pathway IDs that contain `gapA` as `gapa_maps`.",
                 "a few dozen genes; gapA is in several maps.",
                 """
                 kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\\t")
                 n_glyc = ...
                 gapa_maps = sorted(...)
                 n_glyc, gapa_maps
                 """,
                 """
                 kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\\t")
                 n_glyc = kegg[kegg.pathway_id == "eco00010"].locus_tag.nunique()
                 gapa_maps = sorted(kegg[kegg.gene == "gapA"].pathway_id.unique())
                 n_glyc, gapa_maps
                 """,
                 f"""
                 assert n_glyc == {F['kegg_glyc']}
                 assert len(gapa_maps) == {F['kegg_gapA']}
                 print("Ex 3.11 passed")
                 """, section="## Challenge ★★★ (optional)"),
    ]
    reflection = """
    ## Reflection
    1. Which *M. pneumoniae* proteins have no partner in *M. genitalium*, and what might the extra 236 kb of *M. pneumoniae*
       encode?
    2. Why is a reciprocal best hit a stricter ortholog test than a one-way best hit?
    3. You annotate a new bacterium and find that 70 % of its GO terms are IEA. What does that tell a user of your annotation?
    """
    answers = """
    1. Look at the products of `mp` proteins whose protein_id is not in `rbh.sseqid`: many are lipoproteins, hypothetical
       proteins and members of expanded families (for example adhesin-related and repeat-containing proteins). Extra genes
       for metabolism and multigene families account for much of the larger genome.
    2. A one-way best hit can link a gene to a paralog when the true ortholog was lost; requiring the hit to be best in both
       directions removes many such pairs.
    3. Most functions were transferred automatically from sequence similarity or domains and have not been checked by experiment
       or by a curator; they are hypotheses, and errors may have been propagated from other databases.
    """
    return build_practice("U03_P2", "Function and Comparison", 3, 50, "Lectures L20–L23, Practicals S06–S11",
                          "U03_C3, U03_C4, U03_C5", intro, ex, reflection, extra_setup=setup, reflection_answers=answers)


# ---------------------------------------------------------------------------
# Quizzes
# ---------------------------------------------------------------------------
def q1():
    intro = """
    ## How to use this quiz
    Ten questions, about 15 minutes. Type your answer between the quotes and run the cell. This is a self-test.
    """
    k = F["k12_glim"]
    qs = [
        Question("q1", "A", "An open reading frame (as found by `getorf -find 1`) is a stretch of sequence …", "c", "U03_C1 §3", "LO4",
                 ["(a) between two promoters", "(b) that is transcribed into mRNA", "(c) from a start codon to the next in-frame stop codon",
                  "(d) that contains no introns"]),
        Question("q2", "A", "In random sequence with equal base frequencies, how often is a stop codon expected?", "a", "U03_C1 §3", "LO4",
                 ["(a) about once every 21 codons", "(b) about once every 64 codons", "(c) about once every 3 codons", "(d) about once every 300 codons"]),
        Question("q3", "A", "GLIMMER builds its model with `build-icm`. What does the ICM capture?", "d", "Lecture L18", "LO4",
                 ["(a) the positions of promoters", "(b) the 3D structure of proteins", "(c) BLAST hits to a database",
                  "(d) codon and oligonucleotide composition of coding sequence, with variable context length"]),
        Question("q4", "A", "Why is a short ORF length cut-off (for example 90 nt) a poor gene finder on its own?", "b", "U03_C1 §5", "LO4",
                 ["(a) it misses most long genes", "(b) most short ORFs are not genes, so precision is low",
                  "(c) it cannot find genes on the minus strand", "(d) it ignores stop codons"]),
        Question("q5", "A", "Eukaryotic gene prediction is harder than bacterial mainly because …", "c", "Lecture L19", "LO4",
                 ["(a) eukaryotes use a different genetic code", "(b) eukaryotic genomes have no stop codons",
                  "(c) genes are split into exons by introns and coding density is low", "(d) eukaryotic genes are always on one strand"]),
        Question("q6", "B", f"""
                 GLIMMER 3.02 on *E. coli* K-12 (stop-codon match against RefSeq):

                 | predicted | reference | TP |
                 |---|---|---|
                 | {k['predicted']} | {k['reference']} | {k['TP']} |

                 Which statement is correct?
                 """, "a", "U03_C2 §4", "LO4",
                 [f"(a) sensitivity = {k['TP']}/{k['reference']}, PPV = {k['TP']}/{k['predicted']}",
                  f"(b) sensitivity = {k['TP']}/{k['predicted']}, PPV = {k['TP']}/{k['reference']}",
                  "(c) the number of false negatives is predicted − reference", "(d) PPV cannot be computed without the false negatives"]),
        Question("q7", "B", """
                 A GLIMMER line reads `orf00006      5537      5310  -3     2.20`. Which statement is correct?
                 """, "b", "U03_C2 §3", "LO4",
                 ["(a) the gene is on the plus strand and starts at 5537", "(b) the gene is on the minus strand; its start codon is at 5537",
                  "(c) the gene is 5537 bp long", "(d) the score 2.20 is an E-value"]),
        Question("q8", "B", f"""
                 On the 20-kb LEE contig GLIMMER found {F['lee_glim']['TP']} of {F['lee_glim']['reference']} RefSeq genes and Prodigal
                 {F['lee_prod']['TP']} of {F['lee_prod']['reference']}, but Prodigal made {F['lee_prod']['predicted']} predictions.
                 Which is the best summary?
                 """, "d", "U03_P1 Ex 3.5", "LO4",
                 ["(a) GLIMMER is both more sensitive and more precise", "(b) both tools have perfect PPV",
                  "(c) Prodigal has lower sensitivity", "(d) Prodigal is more sensitive here but less precise"]),
        Question("q9", "C", """
                 Run `find_orfs` on lambda and count ATG-to-stop ORFs of **at least 300 nt**. Give the integer.
                 """, F["lam_orfs"][300], "U03_C1 §4", "LO4",
                 code_before=ORF_CODE.replace("\n", "\n", 1) + '\nfrom Bio import SeqIO\nlam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")',
                 student_line='n = None   # count rows of find_orfs(lam.seq, 300)\ncheck("q9", n if n is not None else "")',
                 key_line='n = len(find_orfs(lam.seq, 300))\ncheck("q9", n)'),
        Question("q10", "C", f"""
                 Prodigal predicted {F['k12_prod']['predicted']} genes on K-12, of which {F['k12_prod']['TP']} match a RefSeq stop
                 (RefSeq has {F['k12_prod']['reference']} protein-coding CDS). Compute the PPV to three decimals.
                 """, F["k12_prod"]["PPV"], "U03_C2 §4", "LO4",
                 student_line='ppv = None\ncheck("q10", round(ppv, 3) if ppv is not None else "")',
                 key_line=f'ppv = {F["k12_prod"]["TP"]} / {F["k12_prod"]["predicted"]}\ncheck("q10", round(ppv, 3))'),
    ]
    return build_quiz("U03_Q1", "Gene Finding", 3, 15, "Lectures L17–L19, Practicals S03–S05", "U03_C1, U03_C2, U03_P1", intro, qs,
                      extra_setup="import pandas as pd\nfrom Bio.Seq import Seq")


def q2():
    intro = """
    ## How to use this quiz
    Ten questions, about 15 minutes. Type your answer between the quotes and run the cell. This is a self-test.
    """
    qs = [
        Question("q1", "A", "Which GO evidence code means the annotation was assigned automatically without curator review?", "b", "U03_C4 §4", "LO5",
                 ["(a) IDA", "(b) IEA", "(c) IMP", "(d) TAS"]),
        Question("q2", "A", "\"ATP binding\" belongs to which GO aspect?", "a", "U03_C4 §3", "LO5",
                 ["(a) molecular function", "(b) biological process", "(c) cellular component", "(d) it is a KEGG term, not GO"]),
        Question("q3", "A", "Two genes are reciprocal best hits. They are most likely …", "c", "U03_C5 §3", "LO6",
                 ["(a) paralogs created by a recent duplication", "(b) unrelated genes of similar length",
                  "(c) orthologs", "(d) pseudogenes"]),
        Question("q4", "A", "Why is the bit score preferred to the raw score for ranking BLAST hits?", "d", "U03_C3 §3", "LO5",
                 ["(a) it is always below 1", "(b) it ignores gaps", "(c) it measures percent identity",
                  "(d) it is normalised for the scoring system, so it is comparable across searches"]),
        Question("q5", "A", "A predicted protein has 28 % identity over 35 % of its length to an enzyme. The safest annotation is …", "c", "U03_C3 §4", "LO5",
                 ["(a) the enzyme name", "(b) 'pseudogene'", "(c) 'hypothetical protein' or a domain-level description",
                  "(d) the name of the second-best hit"]),
        Question("q6", "B", """
                 BLASTP best hit for a predicted K-12 protein: `sp|P65226|KHSE_SALTY  pident 93.5  qcovs 99  evalue 0.0`.
                 What do you conclude?
                 """, "b", "U03_C3 §4", "LO5",
                 ["(a) the protein is from *Salmonella*", "(b) it is homoserine kinase; transfer the function",
                  "(c) the hit is too weak to use", "(d) it is a *B. subtilis* protein"]),
        Question("q7", "B", f"""
                 BLASTP of K-12 against Sakai proteins and back gave {F['eco_xhits']} and {F['eco_yhits']} queries with hits, and
                 {F['eco_rbh']} reciprocal best hits (mean identity {F['eco_rbh_pid']} %). Sakai has {F['o157_prot']} proteins.
                 Which statement is supported?
                 """, "a", "U03_C5 §3", "LO6",
                 ["(a) over a thousand Sakai proteins have no K-12 ortholog", "(b) the two strains share fewer than half their genes",
                  "(c) orthologs typically differ at 20 % of positions", "(d) K-12 has more proteins than Sakai"]),
        Question("q8", "B", """
                 A dot plot of K-12 against Sakai shows one long diagonal broken by gaps. The gaps mostly correspond to …
                 """, "d", "U03_C5 §4", "LO6",
                 ["(a) sequencing errors", "(b) rRNA operons", "(c) genes with low expression", "(d) strain-specific islands and prophages"]),
        Question("q9", "C", """
                 Using `ecoli_k12_go_annotations.tsv`, what percentage of all annotation rows have evidence code IEA? One decimal place.
                 """, F["go_iea_pct"], "U03_C4 §4", "LO5",
                 code_before='go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\\t", keep_default_na=False)',
                 student_line='pct = None\ncheck("q9", round(pct, 1) if pct is not None else "")',
                 key_line='pct = 100 * (go.evidence == "IEA").mean()\ncheck("q9", round(pct, 1))'),
        Question("q10", "C", """
                 How many *M. genitalium* → *M. pneumoniae* best hits are reciprocal? Give the integer.
                 """, F["myc_rbh"], "U03_P2 Ex 3.8", "LO6",
                 code_before='a = pd.read_csv(DATA_DIR / "expected" / "blastp_mgen_vs_mpneu_besthits.tsv", sep="\\t")\n'
                             'b = pd.read_csv(DATA_DIR / "expected" / "blastp_mpneu_vs_mgen_besthits.tsv", sep="\\t")',
                 student_line='n = None\ncheck("q10", n if n is not None else "")',
                 key_line='back = dict(zip(b.qseqid, b.sseqid))\nn = sum(back.get(s) == q for q, s in zip(a.qseqid, a.sseqid))\ncheck("q10", n)'),
    ]
    return build_quiz("U03_Q2", "Function and Comparative Genomics", 3, 15, "Lectures L20–L23, Practicals S06–S11",
                      "U03_C3, U03_C4, U03_C5, U03_P2", intro, qs, extra_setup="import pandas as pd")


def generate():
    paths = []
    for nb, name in [(c1(), "U03_C1_Finding_ORFs.ipynb"), (c2(), "U03_C2_Evaluating_Gene_Predictions.ipynb"),
                     (c3(), "U03_C3_Function_from_BLAST_Hits.ipynb"), (c4(), "U03_C4_Gene_Ontology_Annotations.ipynb"),
                     (c5(), "U03_C5_Comparing_Two_Genomes.ipynb")]:
        save(nb, UNIT_DIR / name)
        paths.append(UNIT_DIR / name)
    for fn, name in [(p1, "U03_P1_Gene_Finding"), (p2, "U03_P2_Function_and_Comparison")]:
        stu, sol = fn()
        save(stu, UNIT_DIR / f"{name}.ipynb")
        save(sol, SOL / f"{name}_Solutions.ipynb")
        paths += [UNIT_DIR / f"{name}.ipynb", SOL / f"{name}_Solutions.ipynb"]
    for fn, name in [(q1, "U03_Q1_Gene_Finding"), (q2, "U03_Q2_Function_and_Comparative_Genomics")]:
        q, k = fn()
        save(q, UNIT_DIR / f"{name}.ipynb")
        save(k, SOL / f"{name}_Key.ipynb")
        paths += [UNIT_DIR / f"{name}.ipynb", SOL / f"{name}_Key.ipynb"]
    return paths
