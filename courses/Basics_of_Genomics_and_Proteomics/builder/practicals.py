"""
practicals.py - tutorial notebooks for the 15 practical sessions (S01-S15).

Each session gets practicals/Sxx_<Topic>/Sxx_Tutorial.ipynb (student copy, outputs cleared,
tasks marked # TODO) and Sxx_Tutorial_Solutions.ipynb (completed, with outputs).

Web-server and command-line steps are written as guided walkthroughs with exact accessions
and commands. The notebook then loads the saved real output of the same command from
data/expected/ (produced by data/build_data.py, versions in data/expected/tool_runs.tsv),
so every tutorial also works offline.

    python builder/practicals.py          # generate + execute all
"""

import sys
from pathlib import Path

import nbformat as nbf
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COURSE_ROOT))

from builder.common import COURSE_NAME, DATA_DIR, code, dedent, md, save, setup_cell  # noqa: E402

PRACT_DIR = COURSE_ROOT / "practicals"
EXP = DATA_DIR / "expected"


# ---------------------------------------------------------------------------
# tiny DSL: M = markdown, C = code, T = task (student/solution), K = check, O = observation
# ---------------------------------------------------------------------------
def M(text):
    return ("M", text)


def C(src):
    return ("C", src)


def T(student, solution):
    return ("T", student, solution)


def K(src):
    return ("K", src)


def O(prompt, model):
    return ("O", prompt, model)


def build(sid, folder, title, session, week, lo, minutes, goes_with, items, extra_imports=""):
    def header(kind):
        return md(f"""
        # {sid} — {title}{' — Solutions' if kind == 'sol' else ''}
        **Course:** {COURSE_NAME} · **Practical session {session}** (teaching week {week}) · **Learning outcome:** {lo}
        **Type:** Tutorial notebook{' (solutions)' if kind == 'sol' else ''} · **Time:** {minutes} min
        **Goes with:** {goes_with}

        Work from top to bottom. Text cells explain *why* each step is done; code cells do it.
        Cells marked `# TODO` are yours to complete; the `# Check` cell after each one tells you if your answer is right.
        Write what you see in the **Your observations** cells: they form your practical record.
        """)
    stu, sol = nbf.v4.new_notebook(), nbf.v4.new_notebook()
    for nb, kind in ((stu, "stu"), (sol, "sol")):
        nb.cells.append(header(kind))
        nb.cells.append(setup_cell(sid, "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\n" + extra_imports))
    for it in items:
        if it[0] == "M":
            stu.cells.append(md(it[1]))
            sol.cells.append(md(it[1]))
        elif it[0] == "C":
            stu.cells.append(code(it[1]))
            sol.cells.append(code(it[1]))
        elif it[0] == "T":
            stu.cells.append(code("# TODO: replace each ... with your code\n" + dedent(it[1])))
            sol.cells.append(code(it[2]))
        elif it[0] == "K":
            stu.cells.append(code("# Check — do not edit\n" + dedent(it[1])))
            sol.cells.append(code("# Check — do not edit\n" + dedent(it[1])))
        elif it[0] == "O":
            stu.cells.append(md(f"**Your observations — {dedent(it[1]).strip()}**\n\n_Write here._"))
            sol.cells.append(md(f"**Your observations — {dedent(it[1]).strip()}**\n\n*Model answer:* {dedent(it[2]).strip()}"))
    d = PRACT_DIR / folder
    save(stu, d / f"{sid}_Tutorial.ipynb")
    save(sol, d / f"{sid}_Tutorial_Solutions.ipynb")
    return [d / f"{sid}_Tutorial.ipynb", d / f"{sid}_Tutorial_Solutions.ipynb"]


def closing(mistakes, summary):
    return [M("## Common mistakes\n" + dedent(mistakes)), M("## Summary\n" + dedent(summary))]


# ---------------------------------------------------------------------------
# build-time facts used in checks
# ---------------------------------------------------------------------------
def _feat(name):
    return pd.read_csv(DATA_DIR / "annotation" / name, sep="\t", keep_default_na=False)


def _cf(feat, length):
    import numpy as np
    cds = feat[(feat.type == "CDS") & (feat.pseudo == "no")]
    mask = np.zeros(length + 1, dtype=bool)
    for a, b in zip(cds.start, cds.end):
        mask[a:b + 1] = True
    return round(mask.sum() / length, 3)


FACTS = {}
FACTS["k12_cf"] = _cf(_feat("ecoli_k12_NC_000913_features.tsv"), 4641652)
FACTS["lam_cf"] = _cf(_feat("lambda_NC_001416_features.tsv"), 48502)
_sk = pd.read_csv(DATA_DIR / "genome_stats" / "ecoli_k12_gc_skew_10kb.tsv", sep="\t")
FACTS["ori"] = int(_sk.loc[_sk.cumulative_skew.idxmin(), "window_start"])
FACTS["ter"] = int(_sk.loc[_sk.cumulative_skew.idxmax(), "window_start"])
_g = [l for l in open(EXP / "glimmer3_ecoli_k12.predict") if not l.startswith(">")]
FACTS["k12_glim_n"] = len(_g)
FACTS["k12_glim_minus"] = sum(1 for l in _g if l.split()[3].startswith("-"))
_min300 = [l for l in open(EXP / "getorf_lambda_min300.fasta") if l.startswith(">")]
FACTS["min300_rev"] = sum(1 for l in _min300 if "REVERSE SENSE" in l)
_bn = pd.read_csv(EXP / "blastn_k12_vs_o157_genome.tsv", sep="\t")
FACTS["inv"] = int((_bn.o157_end < _bn.o157_start).sum())
_kg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\t")
FACTS["glyc"] = _kg[_kg.pathway_id == "eco00010"].locus_tag.nunique()


# ---------------------------------------------------------------------------
# Sessions
# ---------------------------------------------------------------------------
def s01():
    items = [
        M("""
        ## Aim
        Describe a genome with four numbers: size, GC content, number of genes and coding density. You will get them for
        phage lambda and *E. coli* K-12 from NCBI and EMBOSS, then compare with yeast and human.

        ## The biological question
        Lecture L02 claimed that bacteria pack about one gene per kilobase while human DNA is mostly non-coding.
        Does the data support that, and by how much?

        ## Part A — Walkthrough: get the records (web and command line)
        1. Open https://www.ncbi.nlm.nih.gov/nuccore/NC_001416.1 . **What you should see:** "Escherichia phage lambda, complete genome",
           48,502 bp linear DNA. Click *Send to → File → FASTA* to download the sequence.
        2. Repeat for **NC_000913.3** (*E. coli* K-12 MG1655, 4,641,652 bp, circular).
        3. On the command line the same downloads are:
           ```
           efetch -db nuccore -id NC_001416.1 -format fasta > lambda.fasta
           efetch -db nuccore -id NC_000913.3 -format fasta > ecoli_k12.fasta
           ```
           (`efetch` is part of NCBI EDirect.) The course folder already holds the lambda file as
           `data/genomes/lambda_NC_001416.fasta`; `data/download_full_genomes.sh` fetches the *E. coli* genomes.
        4. Run EMBOSS on lambda:
           ```
           infoseq -sequence lambda.fasta -outfile lambda.infoseq
           geecee  -sequence lambda.fasta -outfile lambda.geecee
           compseq -sequence lambda.fasta -word 2 -outfile lambda.compseq
           ```
           `infoseq` reports length and %GC, `geecee` the GC fraction, `compseq -word 2` the counts of the 16 dinucleotides
           with observed/expected ratios.

        If you cannot run EMBOSS, the saved outputs of exactly these commands (EMBOSS 6.6.0.0) are in `data/expected/`.
        """),
        C("""
        for f in ["emboss_infoseq_lambda.txt", "emboss_geecee_lambda.txt"]:
            print(f"--- {f}")
            print(open(DATA_DIR / "expected" / f).read())
        """),
        O("what length and %GC does infoseq report for lambda? Does geecee agree?",
          "Length 48,502 bp and 49.86 % GC; geecee rounds the same value to 0.50."),
        M("""
        ## Part B — Check the numbers yourself
        A FASTA file is a header line starting with `>` followed by sequence lines. Biopython's `SeqIO.read` returns one record;
        `record.seq` behaves like a string.
        """),
        T("""
        from Bio import SeqIO
        lam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")
        s = str(lam.seq).upper()
        length = ...
        gc = ...          # percent, two decimals
        length, gc
        """, """
        from Bio import SeqIO
        lam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")
        s = str(lam.seq).upper()
        length = len(s)
        gc = round(100 * (s.count("G") + s.count("C")) / length, 2)
        length, gc
        """),
        K("""
        assert length == 48502, "length is len(s)"
        assert abs(gc - 49.86) < 0.01, "GC % = 100 * (G + C) / length"
        print("Part B passed")
        """),
        M("""
        ## Part C — Dinucleotides
        `compseq` compares the observed frequency of each dinucleotide with the frequency expected if bases were independent
        (here simply 1/16). In vertebrate DNA CG is strongly under-represented (methylated C mutates to T); bacteria and
        their phages do not show this.
        """),
        C("""
        rows = []
        for line in open(DATA_DIR / "expected" / "emboss_compseq_lambda_word2.txt"):
            f = line.split()
            if len(f) == 5 and len(f[0]) == 2 and f[0].isalpha():
                rows.append({"word": f[0], "count": int(f[1]), "obs/exp": float(f[4])})
        di = pd.DataFrame(rows).sort_values("obs/exp")
        di
        """),
        O("which dinucleotides are most under- and over-represented in lambda? Is CG depleted?",
          "TA is the most under-represented (obs/exp 0.72) and TG/AA the most over-represented (1.25, 1.22). CG is not depleted (1.03), as expected for a phage of a bacterium without CpG methylation."),
        M("""
        ## Part D — Genes and coding density
        The RefSeq feature tables in `data/annotation/` list every CDS with its start and end. Coding fraction = bases inside
        at least one non-pseudo CDS ÷ genome length (overlapping genes are counted once).
        """),
        C("""
        def coding_fraction(feat, length):
            cds = feat[(feat.type == "CDS") & (feat.pseudo == "no")]
            mask = np.zeros(length + 1, dtype=bool)
            for a, b in zip(cds.start, cds.end):
                mask[a:b + 1] = True
            return round(mask.sum() / length, 3)

        lam_feat = pd.read_csv(DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv", sep="\\t", keep_default_na=False)
        print("lambda CDS:", (lam_feat.type == "CDS").sum(), "| coding fraction:", coding_fraction(lam_feat, 48502))
        """),
        T("""
        k12 = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        k12_cf = ...
        k12_cf
        """, """
        k12 = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        k12_cf = coding_fraction(k12, 4641652)
        k12_cf
        """),
        K(f"""
        assert abs(k12_cf - {FACTS['k12_cf']}) < 0.001, "use coding_fraction(k12, 4641652)"
        print("Part D passed")
        """),
        M("""
        ## Part E — The comparison table
        `genome_sizes.tsv` was built from NCBI Datasets (assembly length and RefSeq gene counts). Gene density = protein-coding
        genes per Mb.
        """),
        C("""
        gs = pd.read_csv(DATA_DIR / "genome_stats" / "genome_sizes.tsv", sep="\\t")
        pick = gs[gs.organism.str.contains("lambda|K-12|cerevisiae|sapiens")].copy()
        pick["size_Mb"] = (pick.genome_bp / 1e6).round(3)
        pick["genes_per_Mb"] = (pick.protein_coding_genes / pick.size_Mb).round(1)
        pick[["organism", "size_Mb", "gc_percent", "protein_coding_genes", "genes_per_Mb"]]
        """),
        O("fill the record table: size, GC %, gene count and genes per Mb for the four organisms. Which is the outlier and why?",
          "lambda 0.049 Mb, 49.9 %, 73 genes, ~1,505/Mb; E. coli 4.64 Mb, 51 %, 4,290, ~924/Mb; yeast 12.07 Mb, 38.5 %, 6,021, ~499/Mb; human 3,099 Mb, 41 %, 20,054, ~6.5/Mb. Human is the outlier: most of its DNA is introns, repeats and intergenic sequence (C-value paradox)."),
        M("""
        ## Interpretation questions
        1. Why is the gene density of lambda higher than that of *E. coli*?
        2. Human has about 3.3 times as many protein-coding genes as yeast but a genome about 257 times larger. What fills the difference?
        3. Why must overlapping CDS be counted once when computing coding fraction?

        ## Extension
        Repeat Part D for *Mycobacterium leprae* (`mleprae_NC_002677_features.tsv`, 3,268,203 bp). Explain the result.
        """),
        *closing("""
        - Forgetting `.upper()`: soft-masked (lower-case) bases are then not counted.
        - Summing CDS lengths for the coding fraction: overlapping genes are double-counted.
        - Mixing total genes (including RNA genes and pseudogenes) with protein-coding genes when computing density.
        """, """
        1. A genome is summarised by size, GC %, gene count and coding density.
        2. EMBOSS `infoseq`, `geecee` and `compseq` give the first numbers; feature tables give the genes.
        3. Phages and bacteria are dense (~1 gene/kb); human is ~150 times sparser.
        """),
    ]
    return build("S01", "S01_Genome_Records_and_Statistics", "Genome Records and Statistics", 1, 1, "LO1", 100,
                 "Lectures L01–L02; notebook U01_C1", items)


def s02():
    items = [
        M("""
        ## Aim
        Find repeats in lambda with EMBOSS, locate the replication origin of *E. coli* from GC skew, and draw the
        exon–intron structure of two human genes.

        ## The biological question
        Can sequence composition alone tell us where replication starts, and how different are eukaryotic genes from bacterial ones?

        ## Part A — Walkthrough: repeats with EMBOSS
        ```
        etandem   -sequence lambda.fasta -minrepeat 6 -maxrepeat 60 -threshold 20 -outfile lambda.etandem
        einverted -sequence lambda.fasta -gap 12 -threshold 50 -match 3 -mismatch -4 -outfile lambda.einverted
        ```
        `etandem` looks for tandem repeats (units repeated head to tail) with unit sizes 6–60 bp; `einverted` looks for inverted
        repeats (a sequence followed by its reverse complement, which can form hairpins).
        **What you should see:** three tandem arrays in `etandem`; an empty report from `einverted` with these settings.
        """),
        C("""
        print(open(DATA_DIR / "expected" / "emboss_etandem_lambda.txt").read())
        """),
        T("""
        rows = []
        for line in open(DATA_DIR / "expected" / "emboss_etandem_lambda.txt"):
            f = line.split()
            if len(f) >= 8 and f[0].isdigit():
                rows.append({"start": int(f[0]), "end": int(f[1]), "unit": int(f[4]), "copies": int(f[5]), "identity": float(f[6])})
        tandem = pd.DataFrame(rows)
        longest_array_bp = ...      # end - start + 1 of the longest array
        tandem, longest_array_bp
        """, """
        rows = []
        for line in open(DATA_DIR / "expected" / "emboss_etandem_lambda.txt"):
            f = line.split()
            if len(f) >= 8 and f[0].isdigit():
                rows.append({"start": int(f[0]), "end": int(f[1]), "unit": int(f[4]), "copies": int(f[5]), "identity": float(f[6])})
        tandem = pd.DataFrame(rows)
        longest_array_bp = int((tandem.end - tandem.start + 1).max())
        tandem, longest_array_bp
        """),
        K("""
        assert longest_array_bp == 462, "the 42-bp unit array runs 20099-20560"
        print("Part A passed")
        """),
        O("which lambda genes contain the tandem arrays? (look up 20,099–21,893 in `data/annotation/lambda_NC_001416_features.tsv`)",
          "They fall in the tail-fibre region: orf-401 (19,650–20,855) and orf-314 (21,029–21,973), both annotated as tail fibre proteins."),
        M("""
        ## Part B — GC skew and the origin of replication
        GC skew = (G − C)/(G + C) in windows. The leading strand of replication is slightly G-rich, so the **cumulative**
        skew falls until the origin and rises until the terminus. The table `ecoli_k12_gc_skew_10kb.tsv` was computed from
        NC_000913.3 in 10-kb windows by `data/build_data.py`.
        """),
        C("""
        sk = pd.read_csv(DATA_DIR / "genome_stats" / "ecoli_k12_gc_skew_10kb.tsv", sep="\\t")
        fig, ax = plt.subplots(1, 2, figsize=(10, 3.5))
        ax[0].plot(sk.window_start / 1e6, sk.gc_skew); ax[0].axhline(0, c="grey")
        ax[0].set_xlabel("position (Mb)"); ax[0].set_ylabel("GC skew")
        ax[1].plot(sk.window_start / 1e6, sk.cumulative_skew)
        ax[1].set_xlabel("position (Mb)"); ax[1].set_ylabel("cumulative GC skew")
        plt.tight_layout(); plt.savefig(OUT_DIR / "k12_gc_skew.png", dpi=110); plt.show()
        """),
        T("""
        ori_window = ...     # window_start with the minimum cumulative skew
        ter_window = ...     # window_start with the maximum
        ori_window, ter_window
        """, """
        ori_window = int(sk.loc[sk.cumulative_skew.idxmin(), "window_start"])
        ter_window = int(sk.loc[sk.cumulative_skew.idxmax(), "window_start"])
        ori_window, ter_window
        """),
        K(f"""
        assert ori_window == {FACTS['ori']} and ter_window == {FACTS['ter']}, "use idxmin / idxmax of cumulative_skew"
        print("Part B passed; annotated oriC is at 3,925,744-3,925,975")
        """),
        O("how far is your predicted origin from the annotated oriC, and are ori and ter roughly opposite on the circle?",
          "The minimum window starts at 3,930,000, about 4 kb from oriC. The maximum is at 1,550,000: 2.38 Mb one way round and 2.26 Mb the other, so roughly opposite."),
        M("""
        ## Part C — Walkthrough: gene structure in NCBI Gene
        1. Open https://www.ncbi.nlm.nih.gov/gene/3043 (*HBB*) and https://www.ncbi.nlm.nih.gov/gene/7157 (*TP53*).
        2. In "Genomic regions, transcripts, and products" note the number of exons of the MANE Select transcript
           (NM_000518.5 for *HBB*, NM_000546.6 for *TP53*).
        3. The course holds the RefSeqGene records NG_059281.1 (*HBB*) and NG_017013.2 (*TP53*) in `data/human_genes/`.

        Below we read the *HBB* mRNA feature and compute exon and intron lengths.
        """),
        C("""
        from Bio import SeqIO
        rec = SeqIO.read(DATA_DIR / "human_genes" / "hbb_human_NG_059281.gb", "genbank")
        mrna = next(f for f in rec.features if f.type == "mRNA" and f.qualifiers.get("gene") == ["HBB"])
        exons = sorted((int(p.start) + 1, int(p.end)) for p in mrna.location.parts)
        print("exons:", exons)
        """),
        T("""
        exon_lengths = [b - a + 1 for a, b in exons]
        intron_lengths = ...      # gap between the end of one exon and the start of the next
        exon_lengths, intron_lengths
        """, """
        exon_lengths = [b - a + 1 for a, b in exons]
        intron_lengths = [exons[i + 1][0] - exons[i][1] - 1 for i in range(len(exons) - 1)]
        exon_lengths, intron_lengths
        """),
        K("""
        assert exon_lengths == [142, 223, 263], exon_lengths
        assert intron_lengths == [130, 850], "intron = next exon start - this exon end - 1"
        print("Part C passed")
        """),
        O("draw the HBB and TP53 structures to scale (boxes for exons, lines for introns). What fraction of each gene is coding?",
          "HBB: 3 exons, introns 130 and 850 bp, coding fraction 444/1,608 = 0.28. TP53 (NM_000546.5 in NG_017013.2): 11 exons, intron 1 is 10,754 bp, coding fraction 1,182/19,149 = 0.06 (notebook U01_C3)."),
        M("""
        ## Interpretation questions
        1. Why does GC skew change sign at the origin and terminus?
        2. Would you expect a GC-skew signal in lambda? Why or why not?
        3. Why are introns a problem for ORF-based gene finding?

        ## Extension
        Repeat Part B with `ecoli_o157_gc_skew_10kb.tsv` and compare with K-12.
        """),
        *closing("""
        - Reading the minimum of the raw skew instead of the cumulative skew: the raw signal is noisy.
        - Using 0-based Biopython coordinates as if they were GenBank 1-based coordinates (add 1 to `start`).
        - Taking exons from the gene feature (which spans introns) instead of the mRNA or CDS feature.
        """, """
        1. EMBOSS etandem/einverted find tandem and inverted repeats; lambda has three imperfect tandem arrays.
        2. The cumulative GC skew minimum marks the replication origin of *E. coli* within one window.
        3. Human genes are split: *HBB* is 28 % coding, *TP53* 6 %.
        """),
    ]
    return build("S02", "S02_Repeats_GC_Skew_and_Gene_Structure", "Repeats, GC Skew and Gene Structure", 2, 2, "LO1", 100,
                 "Lectures L04–L07; notebooks U01_C2, U01_C3", items)


def s03():
    items = [
        M("""
        ## Aim
        Find the open reading frames of lambda with NCBI ORFfinder and EMBOSS `getorf`, and compare their number with the
        73 annotated genes.

        ## The biological question
        If an ORF is "a stretch without stop codons", how many of them are real genes?

        ## Part A — Walkthrough: NCBI ORFfinder
        1. Open https://www.ncbi.nlm.nih.gov/orffinder/ and enter the accession **NC_001416.1**.
        2. Settings: minimal ORF length **300** nt, genetic code **11** (bacterial), start codon "ATG only".
        3. Submit. **What you should see:** a six-frame graphic with ORFs as green bars on both strands and a table of ORFs.
        4. Record the number of ORFs reported.

        ## Part B — Walkthrough: EMBOSS getorf
        ```
        getorf -sequence lambda.fasta -minsize 90  -find 1 -table 0 -outseq lambda_orf90.fa
        getorf -sequence lambda.fasta -minsize 300 -find 1 -table 0 -outseq lambda_orf300.fa
        getorf -sequence lambda.fasta -minsize 600 -find 1 -table 0 -outseq lambda_orf600.fa
        grep -c ">" lambda_orf*.fa
        ```
        `-find 1` reports translations between a START and a STOP codon; `-minsize` is the minimum length in nucleotides;
        `grep -c ">"` counts the FASTA headers, one per ORF.
        """),
        C("""
        counts = pd.read_csv(DATA_DIR / "expected" / "getorf_lambda_counts.tsv", sep="\\t")
        print(counts)
        print(open(DATA_DIR / "expected" / "getorf_lambda_min300.fasta").read()[:400])
        """),
        O("how many ORFs did getorf report at 90, 300 and 600 nt? Does ORFfinder at 300 nt agree?",
          "319, 67 and 30 ORFs (EMBOSS 6.6.0.0). ORFfinder with ATG-only starts gives a similar number at 300 nt; small differences come from how each tool counts the stop codon and nested ORFs."),
        M("""
        ## Part C — Read the getorf FASTA headers
        A header looks like `>NC_001416.1_1 [191 - 733] ...`. For the reverse strand getorf writes the coordinates the other
        way round and adds `(REVERSE SENSE)`.
        """),
        T("""
        heads = [l for l in open(DATA_DIR / "expected" / "getorf_lambda_min300.fasta") if l.startswith(">")]
        n_reverse = ...      # headers containing "REVERSE SENSE"
        n_forward = len(heads) - n_reverse
        n_forward, n_reverse
        """, """
        heads = [l for l in open(DATA_DIR / "expected" / "getorf_lambda_min300.fasta") if l.startswith(">")]
        n_reverse = sum(1 for h in heads if "REVERSE SENSE" in h)
        n_forward = len(heads) - n_reverse
        n_forward, n_reverse
        """),
        K(f"""
        assert n_reverse == {FACTS['min300_rev']}, "count headers that contain 'REVERSE SENSE'"
        print("Part C passed")
        """),
        M("""
        ## Part D — How many ORFs are genes?
        An ORF and an annotated gene are the same if they end at the same stop codon on the same strand. We parse the
        coordinates, compute the stop position and compare with the RefSeq CDS.
        """),
        C("""
        import re
        orfs = []
        for h in heads:
            a, b = map(int, re.search(r"\\[(\\d+) - (\\d+)\\]", h).groups())
            if "REVERSE SENSE" in h:
                orfs.append(("-", b - 3))     # getorf excludes the stop codon: on - strand the stop lies 3 bp beyond
            else:
                orfs.append(("+", b + 3))
        ref = pd.read_csv(DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv", sep="\\t", keep_default_na=False)
        ref = ref[ref.type == "CDS"]
        ref_stops = set(zip(ref.strand, ref.end.where(ref.strand == "+", ref.start)))
        tp = len(set(orfs) & ref_stops)
        print(f"{len(orfs)} ORFs >= 300 nt; {tp} end at an annotated stop; {len(ref_stops)} distinct annotated stops")
        """),
        O("what fraction of ≥300-nt ORFs are annotated genes, and what fraction of genes did the cut-off find?",
          "48 of 67 ORFs (PPV 0.72) end at an annotated stop, finding 48 of 71 distinct gene stops (sensitivity 0.68), the same as notebook U03_C1. Short genes are missed and some long ORFs lie on the strand opposite real genes."),
        M("""
        ## Interpretation questions
        1. Why does the number of ORFs drop so steeply as the minimum length rises?
        2. Give two kinds of real gene that a 300-nt cut-off misses.
        3. Why are many long non-gene ORFs found on the strand opposite a real gene?

        ## Extension
        Run getorf with `-find 0` (stop to stop). How does the count change?
        """),
        *closing("""
        - Using the standard code (table 1) for a bacterial genome: use table 11 in ORFfinder.
        - Forgetting that getorf's `-minsize` is in nucleotides, not codons.
        - Comparing ORFs with genes by start codon: starts are ambiguous; compare stops.
        """, """
        1. ORF scanning finds candidate genes in six frames.
        2. Lambda: 319, 67 and 30 ORFs at 90, 300 and 600 nt versus 73 annotated CDS.
        3. Length alone trades sensitivity for precision; gene finders (S04) do better.
        """),
    ]
    return build("S03", "S03_ORF_Detection", "ORF Detection", 3, 3, "LO4", 100, "Lecture L17; notebook U03_C1", items,
                 "import re")


def s04():
    items = [
        M("""
        ## Aim
        Run GLIMMER3 on lambda and on *E. coli* K-12 and read its predictions.

        ## The biological question
        Can a program that learns codon statistics from the genome itself find genes better than ORF length (S03)?

        ## Part A — Walkthrough: the GLIMMER3 pipeline
        Run in a terminal (GLIMMER 3.02, installed on the lab image; `conda install -c bioconda glimmer` elsewhere):
        ```
        long-orfs -n -t 1.15 lambda.fasta lambda.longorfs
        extract -t lambda.fasta lambda.longorfs > lambda.train
        build-icm -r lambda.icm < lambda.train
        glimmer3 -o50 -g110 -t30 lambda.fasta lambda.icm lambda
        ```
        | Step | What it does |
        |---|---|
        | `long-orfs -n -t 1.15` | finds long, non-overlapping ORFs to use as a training set (`-t` entropy threshold) |
        | `extract -t` | writes the sequences of those ORFs |
        | `build-icm -r` | trains the interpolated context model on them (both orientations) |
        | `glimmer3 -o50 -g110 -t30` | scores all ORFs; max overlap 50 bp, min gene 110 bp, score threshold 30 |

        **What you should see:** `lambda.predict` with one header line and one line per gene. Repeat with the K-12 genome
        (`ecoli_k12.fasta`, about a minute).
        """),
        C("""
        print(open(DATA_DIR / "expected" / "glimmer3_lambda.predict").read()[:600])
        """),
        M("""
        ## Part B — Load the predictions
        Each line: `orfID start end frame score`. A negative frame means the minus strand, where start > end.
        """),
        C("""
        def read_glimmer(path):
            rows = []
            for line in open(path):
                if line.startswith(">") or not line.strip():
                    continue
                orf, a, b, frame, score = line.split()[:5]
                a, b = int(a), int(b)
                strand = "+" if frame.startswith("+") else "-"
                rows.append({"id": orf, "start": min(a, b), "end": max(a, b), "strand": strand,
                             "length": abs(b - a) + 1, "score": float(score)})
            return pd.DataFrame(rows)

        glam = read_glimmer(DATA_DIR / "expected" / "glimmer3_lambda.predict")
        gk = read_glimmer(DATA_DIR / "expected" / "glimmer3_ecoli_k12.predict")
        print(len(glam), "lambda genes;", len(gk), "K-12 genes")
        gk.head()
        """),
        T("""
        n_minus = ...            # K-12 predictions on the minus strand
        longest = ...            # the row of gk with the longest gene
        n_minus, longest
        """, """
        n_minus = int((gk.strand == "-").sum())
        longest = gk.loc[gk.length.idxmax()]
        n_minus, longest
        """),
        K(f"""
        assert n_minus == {FACTS['k12_glim_minus']}, "count rows with strand == '-'"
        print("Part B passed; longest prediction:", longest["start"], longest["end"], longest["length"], "bp")
        """),
        C("""
        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.hist(gk.length / 3, bins=60, color="tab:blue")
        ax.set_xlabel("predicted protein length (codons)"); ax.set_ylabel("genes")
        ax.set_title("GLIMMER3 predictions, E. coli K-12")
        plt.tight_layout(); plt.savefig(OUT_DIR / "glimmer_lengths.png", dpi=110); plt.show()
        """),
        O("how many genes did GLIMMER predict for lambda and K-12? How do these compare with the RefSeq counts (73 and 4,290)?",
          "64 for lambda (fewer than 73) and 4,397 for K-12 (slightly more than 4,290). The strand split is close to even."),
        M("""
        ## Interpretation questions
        1. Why does GLIMMER need a training step, and where do the training genes come from?
        2. Why might GLIMMER do worse on lambda (48 kb) than on *E. coli* (4.6 Mb)?
        3. What do the `-g110` and `-o50` options prevent?

        ## Extension
        Run Prodigal on the same genomes (`prodigal -i ecoli_k12.fasta -f gff -o k12.gff`; for lambda add `-p meta`) and
        compare the counts with `data/expected/prodigal_ecoli_k12.tsv` and `prodigal_lambda.gff`.
        """),
        *closing("""
        - Running `glimmer3` without first building the ICM from the same genome.
        - Reading minus-strand lines with start < end: GLIMMER writes the start coordinate first, so start > end there.
        - Paths with spaces break the GLIMMER scripts; work in a folder without spaces.
        """, """
        1. GLIMMER3 trains a codon-statistics model on long ORFs of the genome itself.
        2. Four commands: long-orfs, extract, build-icm, glimmer3.
        3. It predicted 64 lambda and 4,397 K-12 genes; S05 evaluates them.
        """),
    ]
    return build("S04", "S04_Gene_Finding_GLIMMER_I", "Gene Finding with GLIMMER (I)", 4, 4, "LO4", 100,
                 "Lecture L18; notebook U03_C2", items)


def s05():
    items = [
        M("""
        ## Aim
        Measure how good the GLIMMER and Prodigal predictions are, and examine the genes they miss.

        ## The biological question
        Which genes do gene finders get wrong, and is there a pattern?

        ## Part A — Matching predictions to the reference
        A prediction is a **true positive** when its stop codon and strand match a RefSeq CDS. Sensitivity = TP / reference
        genes; specificity (PPV) = TP / predictions.
        """),
        C("""
        def read_glimmer(path):
            rows = []
            for line in open(path):
                if line.startswith(">") or not line.strip():
                    continue
                orf, a, b, frame, score = line.split()[:5]
                a, b = int(a), int(b)
                rows.append({"id": orf, "a": a, "b": b, "strand": "+" if frame.startswith("+") else "-", "score": float(score)})
            d = pd.DataFrame(rows)
            d["stop"] = d.b
            return d

        ref = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        ref = ref[(ref.type == "CDS") & (ref.pseudo == "no")].copy()
        ref["stop"] = ref.end.where(ref.strand == "+", ref.start)
        glim = read_glimmer(DATA_DIR / "expected" / "glimmer3_ecoli_k12.predict")
        prod = pd.read_csv(DATA_DIR / "expected" / "prodigal_ecoli_k12.tsv", sep="\\t")
        prod["stop"] = prod.end.where(prod.strand == "+", prod.start)
        R = set(zip(ref.strand, ref.stop))
        print(len(R), "distinct reference stops")
        """),
        T("""
        def evaluate(pred):
            P = set(zip(pred.strand, pred.stop))
            tp = len(P & R)
            return {"predicted": len(P), "TP": tp, "sensitivity": round(tp / len(R), 3), "specificity": ...}

        pd.DataFrame([{"tool": "GLIMMER 3.02", **evaluate(glim)}, {"tool": "Prodigal 2.6.3", **evaluate(prod)}])
        """, """
        def evaluate(pred):
            P = set(zip(pred.strand, pred.stop))
            tp = len(P & R)
            return {"predicted": len(P), "TP": tp, "sensitivity": round(tp / len(R), 3), "specificity": round(tp / len(P), 3)}

        pd.DataFrame([{"tool": "GLIMMER 3.02", **evaluate(glim)}, {"tool": "Prodigal 2.6.3", **evaluate(prod)}])
        """),
        K("""
        assert evaluate(glim)["specificity"] == 0.922 and evaluate(prod)["specificity"] == 0.954, "specificity = TP / predicted"
        print("Part A passed")
        """),
        M("""
        ## Part B — Five missed genes
        Which reference genes did GLIMMER miss? Look at their length and product.
        """),
        C("""
        P = set(zip(glim.strand, glim.stop))
        missed = ref[[(s, p) not in P for s, p in zip(ref.strand, ref.stop)]].copy()
        print(len(missed), "missed genes; median length", int(missed.length_bp.median()), "bp vs", int(ref.length_bp.median()), "bp overall")
        missed.sort_values("length_bp")[["locus_tag", "gene", "start", "end", "strand", "length_bp", "product"]].head(5)
        """),
        O("record five missed genes in your table (locus tag, length, product). What do they have in common?",
          "The five shortest misses (baxL, yhgP, evgL, ybgV, ykfO) are 27–33 bp genes for small proteins, far below the 110-bp minimum set by -g110, so GLIMMER could never predict them. Missed genes have a median length of 141 bp against 825 bp overall; longer misses are often phage, IS or other atypical genes."),
        M("""
        ## Part C — Start codons
        Among true positives, how often is the start also right?
        """),
        C("""
        ref["ref_start"] = ref.start.where(ref.strand == "+", ref.end)
        glim["pred_start"] = glim.a
        prod["pred_start"] = prod.start.where(prod.strand == "+", prod.end)
        for name, p in [("GLIMMER", glim), ("Prodigal", prod)]:
            m = p.merge(ref, on=["strand", "stop"])
            print(f"{name:9s} start agrees: {(m.pred_start == m.ref_start).mean() * 100:.1f} % of {len(m)} matched genes")
        """),
        O("which tool predicts starts better, and why?",
          "Prodigal (about 94 % versus 75 % for GLIMMER), because it models the ribosome-binding site and start-codon usage."),
        M("""
        ## Interpretation questions
        1. Why is gene-level accuracy judged on the stop codon rather than the start?
        2. Some "false positives" may be real genes. How would you test one?
        3. Which tool would you use to annotate a new bacterial genome, and why?

        ## Extension
        Plot GLIMMER scores of true and false positives as two histograms.
        """),
        *closing("""
        - Matching by start coordinate and counting every start disagreement as a wrong gene.
        - Forgetting that the reference contains pseudogenes: exclude them (`pseudo == "no"`).
        - Confusing gene-finding "specificity" (TP/predicted) with statistical specificity (TN/(TN+FP)).
        """, """
        1. On K-12, GLIMMER reaches sensitivity 0.945 and specificity 0.922; Prodigal 0.960 and 0.954.
        2. Missed genes are mostly short or atypical.
        3. Start codons are the main weakness; RBS modelling helps.
        """),
    ]
    return build("S05", "S05_Gene_Finding_GLIMMER_II", "Gene Finding with GLIMMER (II): Evaluating Predictions", 5, 5, "LO4", 100,
                 "Lectures L18–L19; notebook U03_C2", items)


def s06():
    items = [
        M("""
        ## Aim
        Assign functions to genes predicted in the first 15 kb of *E. coli* K-12 by BLASTP against a Swiss-Prot subset.

        ## The biological question
        How much can we say about a predicted protein from its best database hit, and how sure can we be?

        ## Part A — Walkthrough: local BLAST+
        Files: `data/proteins/ecoli_k12_region_predicted_proteins.fasta` (12 GLIMMER proteins) and
        `data/proteins/swissprot_subset_salmonella_bsubtilis.fasta` (6,024 reviewed proteins of *Salmonella* Typhimurium LT2
        and *Bacillus subtilis* 168 from UniProt).
        ```
        makeblastdb -in swissprot_subset_salmonella_bsubtilis.fasta -dbtype prot -out sp_subset -parse_seqids
        blastp -query ecoli_k12_region_predicted_proteins.fasta -db sp_subset -evalue 1e-5 \\
               -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs" \\
               -out region_vs_sp.tsv
        ```
        `makeblastdb` indexes the database once; `blastp` searches each query; `-outfmt 6` writes one tab-separated line per hit
        with the columns listed. (BLAST+ cannot handle spaces in database paths.)
        **What you should see:** 24 lines for 9 of the 12 queries.
        """),
        C("""
        hits = pd.read_csv(DATA_DIR / "expected" / "blastp_k12_region_vs_swissprot_subset.tsv", sep="\\t")
        print(len(hits), "hits for", hits.qseqid.nunique(), "queries")
        hits.head()
        """),
        M("""
        ## Part B — Best hit per query
        Sort by bit score (descending) and keep the first line of each query.
        """),
        T("""
        best = hits.sort_values(...).drop_duplicates(...)
        best[["qseqid", "sseqid", "pident", "qcovs", "evalue", "bitscore"]]
        """, """
        best = hits.sort_values("bitscore", ascending=False).drop_duplicates("qseqid")
        best[["qseqid", "sseqid", "pident", "qcovs", "evalue", "bitscore"]]
        """),
        K("""
        assert len(best) == 9 and best.qseqid.is_unique, "one row per query"
        print("Part B passed")
        """),
        M("""
        ## Part C — Decide what to transfer
        Rule used in this course: transfer the name if identity ≥ 40 %, query coverage ≥ 70 % and E ≤ 1e-10; otherwise report
        family-level similarity only.
        """),
        T("""
        best["confident"] = ...
        n_confident = int(best.confident.sum())
        n_confident
        """, """
        best["confident"] = (best.pident >= 40) & (best.qcovs >= 70) & (best.evalue <= 1e-10)
        n_confident = int(best.confident.sum())
        n_confident
        """),
        K("""
        assert n_confident == 6, "apply all three conditions with &"
        print("Part C passed")
        """),
        O("fill the 10-gene table: query, best hit, identity, coverage, E-value, your annotation. Which genes have no hit?",
          "Confident: thrB (KHSE_SALTY), yaaA, yaaJ (ALST_BACSU 43 %), talB, yaaI, dnaK. Weak: thrA (fused protein, partial hit to B. subtilis aspartokinases), thrC (26 %), mog (33 %, 49 % coverage). No hit: orf00006 (a likely false prediction opposite yaaX), satP and yaaW."),
        M("""
        ## Interpretation questions
        1. Why is `thrA` covered only 56 % by its best hit?
        2. `satP` is a real, characterised gene. Why does it have no hit here?
        3. Why is the bit score, not the E-value, used to choose the best hit?

        ## Extension
        Paste orf00011 into NCBI BLASTP against Swiss-Prot on the web (https://blast.ncbi.nlm.nih.gov/) and compare.
        """),
        *closing("""
        - Taking the first line of the BLAST file as the best hit without sorting.
        - Transferring a name from a hit with high identity over a short stretch.
        - Concluding "no gene" from "no hit": the database may simply lack a homolog.
        """, """
        1. `makeblastdb` + `blastp -outfmt 6` give a table of hits.
        2. Best hit per query, then identity, coverage and E-value decide the annotation.
        3. Six of twelve predictions get a confident name; three have no hit in this database.
        """),
    ]
    return build("S06", "S06_BLAST_Function_Assignment", "Finding Similar Sequences with BLAST", 6, 6, "LO5", 100,
                 "Lecture L20; notebook U03_C3", items)


def s07():
    genes = ["thrA", "thrB", "thrC", "yaaA", "yaaJ", "talB", "mog", "satP", "yaaW", "dnaK"]
    items = [
        M(f"""
        ## Aim
        Add domain and Gene Ontology evidence to the ten genes of S06 ({", ".join(genes)}).

        ## The biological question
        Do domain databases and GO agree with the BLAST names, and how strong is the evidence behind each term?

        ## Part A — Walkthrough: InterProScan on the web
        1. Open https://www.ebi.ac.uk/interpro/search/sequence/ .
        2. Paste the protein `orf00001` (thrA) from `data/proteins/ecoli_k12_region_predicted_proteins.fasta` and search.
        3. **What you should see:** several domain entries along the protein (aspartokinase, ACT domains, homoserine
           dehydrogenase), each with an IPR accession and links to GO terms.
        4. Repeat for `orf00011` (mog) and `orf00014` (yaaW). Note the domains in your observations.

        ## Part B — Walkthrough: QuickGO
        1. Open https://www.ebi.ac.uk/QuickGO/ and search the UniProt accession of DnaK, **P0A6Y8**.
        2. Choose *Annotations*; filter by evidence "experimental". Note the terms.

        Offline, the same GO annotations for all K-12 genes are in `data/function/ecoli_k12_go_annotations.tsv`
        (EcoCyc GAF, GO release 2026-07-26).
        """),
        O("which domains did InterPro report for thrA, mog and yaaW?",
          "thrA: aspartokinase, two ACT domains and homoserine dehydrogenase (NAD-binding and catalytic) domains, consistent with a fused bifunctional enzyme. mog: MoaB/MogA molybdopterin-binding domain. yaaW: few or no well-characterised domains (DUF/uncharacterised family), so its function stays putative."),
        C(f"""
        go = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_go_annotations.tsv", sep="\\t", keep_default_na=False)
        names = pd.read_csv(DATA_DIR / "function" / "go_term_names.tsv", sep="\\t").set_index("go_id")
        genes = {genes!r}
        sub = go[go.gene.isin(genes)].copy()
        sub["name"] = sub.go_id.map(names["name"])
        print(len(sub), "annotations for", sub.gene.nunique(), "of the 10 genes")
        """),
        M("""
        ## Part C — Evidence per gene
        Experimental codes: EXP, IDA, IPI, IMP, IGI, IEP. IEA = electronic, not reviewed.
        """),
        T("""
        EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
        sub["experimental"] = ...
        table = sub.groupby("gene").agg(terms=("go_id", "nunique"), experimental_rows=("experimental", "sum"),
                                         iea_rows=("evidence", lambda s: (s == "IEA").sum()))
        table
        """, """
        EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP"}
        sub["experimental"] = sub.evidence.isin(EXPERIMENTAL)
        table = sub.groupby("gene").agg(terms=("go_id", "nunique"), experimental_rows=("experimental", "sum"),
                                         iea_rows=("evidence", lambda s: (s == "IEA").sum()))
        table
        """),
        K("""
        assert table.loc["dnaK", "terms"] == 24, "count distinct go_id per gene"
        assert table.loc["dnaK", "experimental_rows"] > table.loc["dnaK", "iea_rows"]
        print("Part C passed")
        """),
        C("""
        sub[sub.gene == "thrB"][["aspect", "go_id", "name", "evidence"]]
        """),
        O("for each of the ten genes, record its best GO molecular-function term and the evidence code. Where do BLAST, InterPro and GO disagree?",
          "Well-studied genes (dnaK, thrA, thrB, thrC, talB) have experimental terms that agree with their BLAST names. yaaJ relies mostly on IEA terms, mog has only three non-experimental terms, and yaaW has no GO annotation at all in the EcoCyc file. satP has experimental GO terms although BLAST found no homolog in the subset, showing that database choice limits similarity evidence."),
        M("""
        ## Interpretation questions
        1. Why is an IEA annotation weaker than an IDA annotation?
        2. A gene has a domain hit but no BLAST hit above 30 % identity. What can you annotate?
        3. Which GO aspect would "cytosol" belong to?

        ## Extension
        In QuickGO, compare the annotations of *E. coli* DnaK (P0A6Y8) and human HSPA9 (P38646).
        """),
        *closing("""
        - Counting rows instead of distinct GO terms (one term can be annotated twice with different evidence).
        - Ignoring the qualifier column (`NOT` reverses the meaning).
        - Treating InterPro2GO (IEA) terms as experimental.
        """, """
        1. InterPro explains partial BLAST hits through domain architecture.
        2. GO terms carry evidence codes; separate experiment from inference.
        3. Your running results table now has name, domains and GO terms with evidence for ten genes.
        """),
    ]
    return build("S07", "S07_Domains_and_Gene_Ontology", "Function from Domains and Gene Ontology", 7, 7, "LO5", 100,
                 "Lectures L21–L22; notebook U03_C4", items)


def s08():
    items = [
        M("""
        ## Aim
        Explore KEGG pathways for *E. coli* K-12 (organism code `eco`) and O157:H7 Sakai (`ecs`), and find pathway genes present
        in one strain only.

        ## The biological question
        Do the two strains share their central metabolism? Where do they differ?

        ## Part A — Walkthrough: KEGG PATHWAY
        1. Open https://www.kegg.jp/pathway/eco00010 (Glycolysis / Gluconeogenesis in K-12).
           **What you should see:** the reference map with enzymes present in K-12 coloured green.
        2. Open https://www.kegg.jp/pathway/ecs00010 for Sakai and compare.
        3. Open the K-12 gene list for the map: https://rest.kegg.jp/link/eco/eco00010
        4. Pick a second pathway (for example **eco00220**, arginine biosynthesis) and repeat.
        5. KEGG Mapper (https://www.kegg.jp/kegg/mapper/color.html) colours a map from a list of genes; try it with your S07 genes.

        The table `data/function/ecoli_k12_kegg_pathways.tsv` was downloaded from the KEGG REST API (`/link/pathway/eco`,
        `/list/pathway/eco`; KEGG data are free for academic use).
        """),
        C("""
        kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\\t")
        print(kegg.pathway_id.nunique(), "K-12 pathways;", kegg.locus_tag.nunique(), "genes in at least one")
        kegg[kegg.pathway_id == "eco00010"].head()
        """),
        T("""
        glyc = kegg[kegg.pathway_id == "eco00010"]
        n_glyc = ...
        n_glyc
        """, """
        glyc = kegg[kegg.pathway_id == "eco00010"]
        n_glyc = glyc.locus_tag.nunique()
        n_glyc
        """),
        K(f"""
        assert n_glyc == {FACTS['glyc']}, "count distinct locus tags"
        print("Part A passed")
        """),
        M("""
        ## Part B — Which glycolysis genes have an ortholog in Sakai?
        We use the reciprocal best BLAST hits from S11 (computed from the saved BLASTP tables). K-12 feature tables link locus
        tags (b-numbers) to protein IDs used in the BLAST files.
        """),
        C("""
        kv = pd.read_csv(DATA_DIR / "expected" / "blastp_k12_vs_o157_besthits.tsv", sep="\\t")
        ov = pd.read_csv(DATA_DIR / "expected" / "blastp_o157_vs_k12_besthits.tsv", sep="\\t")
        back = dict(zip(ov.qseqid, ov.sseqid))
        rbh_k12 = {q for q, s in zip(kv.qseqid, kv.sseqid) if back.get(s) == q}
        feat = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        prot_of = dict(zip(feat.locus_tag, feat.protein_id))
        glyc = glyc.assign(in_sakai=[prot_of.get(lt, "") in rbh_k12 for lt in glyc.locus_tag])
        print(glyc.in_sakai.value_counts())
        glyc[~glyc.in_sakai]
        """),
        O("what fraction of K-12 glycolysis genes have a Sakai ortholog? Name any that do not, and check them on the ecs00010 map.",
          "45 of 46 K-12 glycolysis/gluconeogenesis genes have an RBH ortholog in Sakai: central metabolism is shared. The exception is bglB (a phospho-beta-glucosidase); check it on the ecs00010 map and in the BLAST tables before concluding that Sakai lacks it, because a paralog can break the reciprocal test."),
        M("""
        ## Part C — Pathways with most genes
        """),
        C("""
        top = kegg.groupby(["pathway_id", "pathway_name"]).locus_tag.nunique().sort_values(ascending=False)
        top.head(12)
        """),
        M("""
        ## Interpretation questions
        1. Why do the "global" maps (eco01100, eco01110) contain so many genes?
        2. Why can one gene (for example *gapA*) appear in several pathways?
        3. If a pathway gene is missing in one strain, what other explanations must you rule out before saying the strain lacks the function?

        ## Extension
        Compare eco00220 and ecs00220 gene lists with the REST API (`https://rest.kegg.jp/link/ecs/ecs00220`).
        """),
        *closing("""
        - Mixing organism codes: `eco` is K-12 MG1655, `ecs` is O157:H7 Sakai, `ece` is O157:H7 EDL933.
        - Counting table rows instead of distinct genes.
        - Reading a white (uncoloured) box as "absent" without checking for an isozyme elsewhere in the map.
        """, """
        1. KEGG maps place genes in pathways; organism codes select the strain.
        2. K-12 glycolysis/gluconeogenesis has a few dozen genes, almost all shared with Sakai.
        3. Strain differences lie mostly outside central metabolism (S11).
        """),
    ]
    return build("S08", "S08_Exploring_KEGG", "Exploring KEGG", 8, 8, "LO5, LO6", 100, "Lecture L22; notebook U03_C4", items)


def s09():
    items = [
        M("""
        ## Aim
        Align the DnaK/Hsp70 chaperone from eight organisms with ClustalW and Clustal Omega, and find conserved residues.

        ## The biological question
        DnaK is found in bacteria and (as mitochondrial Hsp70) in eukaryotes. Which parts are conserved across 2 billion years,
        and what does conservation tell us about function?

        ## Part A — The sequences
        `data/msa/dnak_orthologs.fasta` holds eight reviewed UniProt entries: *E. coli* (P0A6Y8), *Salmonella* (Q56073),
        *B. subtilis* (P17820), *M. tuberculosis* (P9WMJ9), *M. genitalium* (P47547), *M. pneumoniae* (P75344),
        human mitochondrial HSPA9 (P38646) and yeast mitochondrial Ssc1 (P0CS90).
        """),
        C("""
        from Bio import SeqIO
        seqs = list(SeqIO.parse(DATA_DIR / "msa" / "dnak_orthologs.fasta", "fasta"))
        for r in seqs:
            print(f"{r.id:28s} {len(r.seq):4d} aa")
        """),
        M("""
        ## Part B — Walkthrough: align on the web
        1. **ClustalW** (for the practical record): https://www.genome.jp/tools-bin/clustalw — paste the FASTA file, keep the
           default settings, run.
        2. **Clustal Omega**: https://www.ebi.ac.uk/jdispatcher/msa/clustalo — paste, output format "ClustalW with character counts".
        3. Command-line version (Clustal Omega 1.2.4):
           ```
           clustalo -i dnak_orthologs.fasta --outfmt=clu -o dnak.aln
           ```
        4. Open the alignment in Jalview (https://www.jalview.org/) and colour by "Percentage identity".

        **What you should see:** the mitochondrial proteins carry an extra N-terminal stretch (the mitochondrial targeting
        presequence) aligned against gaps; the rest aligns across its full length with long runs of `*` (identical columns).
        The saved Clustal Omega result is `data/expected/clustalo_dnak_orthologs.aln`.
        """),
        C("""
        from Bio import AlignIO
        aln = AlignIO.read(DATA_DIR / "expected" / "clustalo_dnak_orthologs.aln", "clustal")
        print(aln.get_alignment_length(), "columns,", len(aln), "sequences")
        print(aln[:, 50:110])
        """),
        T("""
        L = aln.get_alignment_length()
        identical = [i for i in range(L) if len(set(aln[:, i])) == 1 and aln[0, i] != "-"]
        n_identical = ...
        pct = round(100 * n_identical / L, 1)
        n_identical, pct
        """, """
        L = aln.get_alignment_length()
        identical = [i for i in range(L) if len(set(aln[:, i])) == 1 and aln[0, i] != "-"]
        n_identical = len(identical)
        pct = round(100 * n_identical / L, 1)
        n_identical, pct
        """),
        K("""
        assert n_identical == len([i for i in range(aln.get_alignment_length()) if len(set(aln[:, i])) == 1 and aln[0, i] != "-"])
        print("Part B passed:", n_identical, "fully conserved columns")
        """),
        M("""
        ## Part C — Where is conservation highest?
        Hsp70 proteins have an N-terminal nucleotide-binding domain (NBD, about residues 1–385 of *E. coli* DnaK) and a
        C-terminal substrate-binding domain (SBD). We compute identity in windows along the *E. coli* sequence.
        """),
        C("""
        ecoli_row = aln[0]
        pos, cons = [], []
        k = 0
        for i in range(aln.get_alignment_length()):
            if ecoli_row[i] != "-":
                k += 1
                pos.append(k)
                cons.append(len(set(aln[:, i])) == 1)
        s = pd.Series(cons, index=pos).rolling(25, center=True).mean() * 100
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.plot(s.index, s.values); ax.axvline(385, ls="--", c="grey")
        ax.set_xlabel("E. coli DnaK residue"); ax.set_ylabel("% identical columns (25-aa window)")
        ax.text(150, 95, "NBD", ha="center"); ax.text(500, 95, "SBD / lid", ha="center"); ax.set_ylim(0, 100)
        plt.tight_layout(); plt.savefig(OUT_DIR / "dnak_conservation.png", dpi=110); plt.show()
        """),
        O("which domain is more conserved? Find the longest run of identical columns and give its E. coli residue numbers.",
          "193 of 713 columns (27 %) are identical in all eight proteins. The nucleotide-binding domain is more conserved than the C-terminal lid, which varies most. The longest identical run is NEPTAAALAYG (E. coli residues 170–180), inside the nucleotide-binding domain, consistent with ATP binding and hydrolysis being the shared core function."),
        M("""
        ## Interpretation questions
        1. Why do the human and yeast proteins align best to the bacterial ones (and not to cytosolic Hsp70s)?
        2. Why are fully conserved columns concentrated in the ATP-binding domain?
        3. How would you use this alignment to judge whether a new Hsp70-like protein is a functional DnaK?

        ## Extension
        Build a neighbour-joining tree from the alignment (Clustal Omega web output "Phylogenetic tree" tab) and check whether
        the two *Mycoplasma* sequences group together.
        """),
        *closing("""
        - Aligning DNA instead of protein for distant homologs (protein alignments are far more sensitive).
        - Reading `*` as "important" without checking the domain: termini are often trimmed or variable.
        - Forgetting that targeting presequences make the eukaryotic proteins longer at the N-terminus.
        """, """
        1. Clustal Omega and ClustalW align eight DnaK/Hsp70 proteins from bacteria and mitochondria.
        2. Conservation is highest in the ATP-binding domain.
        3. Conserved functional residues support function assignment (Lecture L21).
        """),
    ]
    return build("S09", "S09_Multiple_Sequence_Alignment_ClustalW", "Comparative Analysis with Multiple Sequence Alignment",
                 9, 9, "LO5, LO6", 100, "Lectures L20–L21", items)


def s10():
    items = [
        M("""
        ## Aim
        Compare the complete chromosomes of *E. coli* K-12 and O157:H7 Sakai with BLASTN and draw a synteny dot plot.

        ## The biological question
        Is gene order conserved between the lab strain and the pathogen, and where are the extra 0.86 Mb of Sakai?

        ## Part A — Walkthrough
        1. Download both genomes (`data/download_full_genomes.sh` or `efetch -db nuccore -id NC_000913.3 / NC_002695.2 -format fasta`).
        2. Run:
           ```
           blastn -query NC_000913.3.fasta -subject NC_002695.2.fasta -evalue 1e-50 \\
                  -outfmt "6 qstart qend sstart send pident length evalue bitscore" > k12_vs_sakai.tsv
           ```
           `-subject` aligns two sequences directly without building a database. The run takes a few minutes.
        3. Optional viewers: ACT (Artemis Comparison Tool) or Mauve show the same comparison graphically.

        The saved result (BLAST+ 2.17.0, alignments ≥ 1 kb kept) is `data/expected/blastn_k12_vs_o157_genome.tsv`.
        """),
        C("""
        bn = pd.read_csv(DATA_DIR / "expected" / "blastn_k12_vs_o157_genome.tsv", sep="\\t")
        print(len(bn), "alignments >= 1 kb")
        bn.sort_values("length", ascending=False).head()
        """),
        M("""
        ## Part B — Dot plot
        Each alignment becomes a line from (K-12 start, Sakai start) to (K-12 end, Sakai end). If the Sakai end is smaller than
        its start, the region is inverted.
        """),
        C("""
        fig, ax = plt.subplots(figsize=(6, 6))
        for _, r in bn.iterrows():
            c = "tab:blue" if r.o157_end > r.o157_start else "tab:red"
            ax.plot([r.k12_start / 1e6, r.k12_end / 1e6], [r.o157_start / 1e6, r.o157_end / 1e6], c=c, lw=1.5)
        ax.set_xlabel("K-12 (Mb)"); ax.set_ylabel("Sakai (Mb)")
        plt.tight_layout(); plt.savefig(OUT_DIR / "dotplot.png", dpi=110); plt.show()
        """),
        T("""
        n_inverted = ...       # alignments with o157_end < o157_start
        n_inverted
        """, """
        n_inverted = int((bn.o157_end < bn.o157_start).sum())
        n_inverted
        """),
        K(f"""
        assert n_inverted == {FACTS['inv']}
        print("Part B passed")
        """),
        M("""
        ## Part C — Where are the gaps in Sakai?
        Mark every Sakai base covered by an alignment, then list uncovered stretches longer than 20 kb: these are Sakai-specific
        insertions (islands, prophages).
        """),
        C("""
        L = 5498578
        cov = np.zeros(L + 1, dtype=bool)
        for a, b in zip(bn.o157_start, bn.o157_end):
            cov[min(a, b):max(a, b) + 1] = True
        gaps, start = [], None
        for i in range(1, L + 1):
            if not cov[i] and start is None:
                start = i
            elif cov[i] and start is not None:
                if i - start > 20000:
                    gaps.append((start, i - 1, i - start))
                start = None
        gaps = pd.DataFrame(gaps, columns=["start", "end", "length"])
        print(len(gaps), "Sakai regions > 20 kb without a K-12 alignment; total", gaps.length.sum(), "bp")
        gaps.sort_values("length", ascending=False).head(8)
        """),
        C("""
        feat = pd.read_csv(DATA_DIR / "annotation" / "ecoli_o157_NC_002695_features.tsv", sep="\\t", keep_default_na=False)
        g = gaps.sort_values("length", ascending=False).iloc[0]
        inside = feat[(feat.type == "CDS") & (feat.start >= g.start) & (feat.end <= g.end)]
        inside["product"].value_counts().head(10)
        """),
        O("mark the inversions and the three largest Sakai-specific regions on your plot. What do the genes in the largest region encode?",
          "Most alignments lie on one diagonal; red segments mark inverted regions. Twenty Sakai regions longer than 20 kb (786 kb in total) have no K-12 alignment. The largest (1,370,612–1,444,226) holds transposases, urease genes and many hypothetical proteins, a genomic island; others are prophages (several carry phage integrases and the stx genes), and the LEE lies near 4.6 Mb."),
        M("""
        ## Interpretation questions
        1. What does a red (negative-slope) segment mean biologically?
        2. Why does the dot plot not show small differences such as SNPs?
        3. Sakai is 0.86 Mb larger than K-12. Is all of that in the uncovered regions you found? Why might the numbers differ?

        ## Extension
        Repeat Part C for K-12 (`k12_start`, `k12_end`, length 4,641,652) to find K-12-specific regions.
        """),
        *closing("""
        - Plotting only alignment start points: you lose the orientation.
        - Using a very relaxed E-value: repeats (IS elements, rRNA operons) then fill the plot with off-diagonal lines.
        - Forgetting that the chromosome is circular: an alignment can wrap around position 1.
        """, """
        1. BLASTN of whole chromosomes shows long collinear blocks (synteny).
        2. Inversions appear as negative slopes; insertions as gaps in the diagonal.
        3. Sakai-specific DNA is mostly prophages and islands.
        """),
    ]
    return build("S10", "S10_Whole_Genome_Comparison", "Comparative Genomics I: Whole-Genome Comparison", 10, 10, "LO6", 100,
                 "Lecture L23; notebook U03_C5", items)


def s11():
    items = [
        M("""
        ## Aim
        Count the genes shared by and unique to *E. coli* K-12 and O157:H7 Sakai using reciprocal best BLAST hits, and
        describe ten Sakai-specific genes.

        ## The biological question
        Which genes make Sakai a pathogen?

        ## Part A — Walkthrough: all-against-all BLASTP
        ```
        makeblastdb -in sakai.faa -dbtype prot -out sakai
        makeblastdb -in k12.faa   -dbtype prot -out k12
        blastp -query k12.faa   -db sakai -evalue 1e-5 -max_target_seqs 5 -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs" > k12_vs_sakai.tsv
        blastp -query sakai.faa -db k12   -evalue 1e-5 -max_target_seqs 5 -outfmt "6 ..." > sakai_vs_k12.tsv
        ```
        The proteomes come from the RefSeq records (*Send to → Coding sequences → FASTA protein*). The saved tables in
        `data/expected/` keep the best hit (highest bit score) per query.
        """),
        C("""
        kv = pd.read_csv(DATA_DIR / "expected" / "blastp_k12_vs_o157_besthits.tsv", sep="\\t")
        ov = pd.read_csv(DATA_DIR / "expected" / "blastp_o157_vs_k12_besthits.tsv", sep="\\t")
        fk = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t", keep_default_na=False)
        fo = pd.read_csv(DATA_DIR / "annotation" / "ecoli_o157_NC_002695_features.tsv", sep="\\t", keep_default_na=False)
        n_k12 = fk.loc[fk.protein_id != "", "protein_id"].nunique()
        n_o157 = fo.loc[fo.protein_id != "", "protein_id"].nunique()
        print(n_k12, "K-12 proteins;", n_o157, "Sakai proteins")
        """),
        T("""
        back = dict(zip(ov.qseqid, ov.sseqid))
        rbh = kv[[back.get(s) == q for q, s in zip(kv.qseqid, kv.sseqid)]]
        shared = len(rbh)
        k12_only = ...
        o157_only = ...
        shared, k12_only, o157_only
        """, """
        back = dict(zip(ov.qseqid, ov.sseqid))
        rbh = kv[[back.get(s) == q for q, s in zip(kv.qseqid, kv.sseqid)]]
        shared = len(rbh)
        k12_only = n_k12 - shared
        o157_only = n_o157 - shared
        shared, k12_only, o157_only
        """),
        K("""
        assert (shared, k12_only, o157_only) == (3675, 625, 1392), "subtract the RBH count from each proteome size"
        print("Part A passed")
        """),
        M("""
        ## Part B — What are the Sakai-specific genes?
        """),
        C("""
        only = fo[(fo.type == "CDS") & (fo.protein_id != "") & ~fo.protein_id.isin(set(rbh.sseqid))]
        for k in ["phage", "transposase", "T3SS", "Shiga", "fimbri", "hypothetical"]:
            print(f"{k:13s}", only["product"].str.contains(k, case=False).sum())
        only[only["product"].str.contains("Shiga|intimin|Tir|T3SS", case=False)][["locus_tag", "gene", "product"]].head(10)
        """),
        O("list ten Sakai-specific genes with their products and say how each could contribute to disease.",
          "stx1A/stx1B and stx2A/stx2B (Shiga toxins, on prophages: kill endothelial cells, cause haemolytic uraemic syndrome); eae (intimin) and tir (its receptor) for intimate attachment; T3SS structural genes (escC, escD, escV...) and secreted effectors (espA, espB, espD, espF) of the LEE that inject proteins into host cells."),
        M("""
        ## Interpretation questions
        1. Why use reciprocal best hits rather than any hit with E ≤ 1e-5?
        2. About a quarter of Sakai proteins have no K-12 ortholog. Where are their genes located (see S10)?
        3. Why might some "K-12-only" genes still be present in Sakai?

        ## Extension
        Compute the identity distribution of RBH pairs and list pairs below 90 % identity.
        """),
        *closing("""
        - Counting proteins from the BLAST table instead of the proteome (queries without hits are absent from the table).
        - Treating a missing RBH as proof that the gene is absent.
        - Mixing protein IDs and locus tags when joining tables.
        """, """
        1. 3,675 RBH pairs; 625 K-12-only and 1,392 Sakai-only proteins.
        2. Sakai-specific genes are rich in phage, transposase and T3SS genes.
        3. Shiga toxins and the LEE explain the pathogen's virulence.
        """),
    ]
    return build("S11", "S11_Shared_and_Unique_Genes", "Comparative Genomics II: Shared and Unique Genes", 11, 11, "LO6", 100,
                 "Lecture L23; notebooks U03_C5, U03_P2", items)


def s12():
    items = [
        M("""
        ## Aim
        Predict where ten *E. coli* proteins would run on a 2D gel, and identify a protein from a peptide mass fingerprint.

        ## The biological question
        Can sequence alone tell us a protein's position on a gel and its tryptic peptide masses, and can those masses identify it?

        > The peak lists in `data/proteomics/` are **synthetic teaching data** (in-silico digests of real *E. coli* proteins with
        > noise added), not measured spectra.

        ## Part A — Walkthrough: Expasy Compute pI/Mw
        1. Open https://web.expasy.org/compute_pi/ .
        2. Paste the GroEL sequence (b4143) from `data/proteins/ecoli_k12_landmark_proteins.fasta`; choose "Average" mass.
        3. **What you should see:** theoretical pI about 4.85, Mw about 57,300 Da. Repeat for ten landmark proteins.
        """),
        C("""
        from Bio import SeqIO
        from Bio.SeqUtils.ProtParam import ProteinAnalysis
        rows = []
        for r in SeqIO.parse(DATA_DIR / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta"):
            pa = ProteinAnalysis(str(r.seq))
            rows.append({"gene": r.description.split("gene=")[1].split()[0], "pI": round(pa.isoelectric_point(), 2),
                         "MW_kDa": round(pa.molecular_weight() / 1000, 1)})
        land = pd.DataFrame(rows)
        land
        """),
        T("""
        on_gel = ...      # genes with 4 <= pI <= 7 and 10 <= MW_kDa <= 200, as a sorted list
        on_gel
        """, """
        on_gel = sorted(land[land.pI.between(4, 7) & land.MW_kDa.between(10, 200)].gene)
        on_gel
        """),
        K("""
        assert "crp" not in on_gel and "groL" in on_gel and len(on_gel) == 11
        print("Part A passed")
        """),
        O("draw the ten proteins on a blank gel (pI 3–10 across, log mass down). Compare Expasy values with the table.",
          "Expasy and Biopython agree within about 0.05 pH unit and 0.1 kDa. All landmarks except CRP (pI 8.4) fall on a pH 4–7 gel; RpoB (150.6 kDa) and LacZ (116.5 kDa) sit near the top, RplL (12.3 kDa) and H-NS (15.5 kDa) near the bottom."),
        M("""
        ## Part B — Walkthrough: Expasy PeptideMass
        1. Open https://web.expasy.org/peptide_mass/ , paste GapA (b1779), choose: [M+H]+, monoisotopic, trypsin, 0 missed
           cleavages, cysteines unmodified.
        2. **What you should see:** a list of peptides, among them VGINGFGR at 819.447.

        ## Part C — Walkthrough: Mascot PMF (free web search)
        1. Open https://www.matrixscience.com/cgi/search_form.pl?FORMVER=2&SEARCH=PMF .
        2. Database SwissProt, taxonomy *Escherichia coli*, enzyme trypsin, 1 missed cleavage, peptide tolerance ±0.1 Da,
           mass values MH+, monoisotopic.
        3. Paste the m/z column of `data/proteomics/pmf_peaklist_demo.tsv` and search.
        4. **What you should see:** a ranked list with a score histogram; record the top protein and its score.

        Offline we do the same search against the 212 course proteins.
        """),
        C("""
        MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768,
                "C": 103.00919, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
                "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
                "Y": 163.06333, "W": 186.07931, "U": 150.95364}

        def tryptic(seq):
            out, cur = [], ""
            for i, aa in enumerate(seq):
                cur += aa
                if aa in "KR" and (i + 1 == len(seq) or seq[i + 1] != "P"):
                    out.append(cur); cur = ""
            return out + ([cur] if cur else [])

        def mh(p):
            return sum(MONO[a] for a in p) + 18.01056 + 1.00728

        db = {}
        for f in ["ecoli_k12_200_proteins.fasta", "ecoli_k12_landmark_proteins.fasta"]:
            for r in SeqIO.parse(DATA_DIR / "proteins" / f, "fasta"):
                db[r.id] = (r.description.split("gene=")[1].split()[0], str(r.seq).replace("*", ""))
        peaks = pd.read_csv(DATA_DIR / "proteomics" / "pmf_peaklist_demo.tsv", sep="\\t", comment="#")
        print(len(db), "proteins;", len(peaks), "peaks")
        """),
        T("""
        rows = []
        for acc, (gene, seq) in db.items():
            masses = np.array([mh(p) for p in tryptic(seq) if 700 <= mh(p) <= 3500])
            n = sum(1 for m in peaks.mz if np.any(np.abs(masses - m) <= 0.1))
            rows.append({"locus_tag": acc, "gene": gene, "matched": n})
        res = pd.DataFrame(rows).sort_values("matched", ascending=False).reset_index(drop=True)
        top_gene = ...
        res.head(5), top_gene
        """, """
        rows = []
        for acc, (gene, seq) in db.items():
            masses = np.array([mh(p) for p in tryptic(seq) if 700 <= mh(p) <= 3500])
            n = sum(1 for m in peaks.mz if np.any(np.abs(masses - m) <= 0.1))
            rows.append({"locus_tag": acc, "gene": gene, "matched": n})
        res = pd.DataFrame(rows).sort_values("matched", ascending=False).reset_index(drop=True)
        top_gene = res.loc[0, "gene"]
        res.head(5), top_gene
        """),
        K("""
        assert top_gene == "gapA", "take the gene of row 0 after sorting by matched peaks"
        print("Part C passed")
        """),
        O("which protein did Mascot and the offline search identify, with what score or number of matched peaks? Which peaks were not matched?",
          "GapA (glyceraldehyde-3-phosphate dehydrogenase A): 12 matched peaks offline, far ahead of the next protein (1 peak). Mascot also ranks GapA first. Unmatched peaks are the trypsin autolysis masses 842.51, 1045.56 and 2211.10 and three noise peaks."),
        M("""
        ## Interpretation questions
        1. Why do OmpA and OmpF run lower on a real gel than their computed mass?
        2. Why does Mascot report a lower score than the size of our toy gap suggests?
        3. What would happen to the identification if the tolerance were ±1 Da?

        ## Extension
        Identify `pmf_unknown_1.tsv` and `pmf_unknown_2.tsv` (practice notebook U02_P does this with checks).
        """),
        *closing("""
        - Using average masses for peptides (MALDI peptide peaks are monoisotopic).
        - Choosing [M] instead of [M+H]+ in PeptideMass or Mascot.
        - Forgetting to ignore trypsin autolysis peaks.
        """, """
        1. pI and mass from sequence place proteins on a virtual 2D gel; basic proteins such as CRP fall off a pH 4–7 gel.
        2. Tryptic [M+H]+ masses form a fingerprint.
        3. The demo peak list identifies GapA with a large score gap.
        """),
    ]
    return build("S12", "S12_Proteomics_in_Silico", "Proteomics in Silico", 12, 12, "LO2, LO3", 100,
                 "Lectures L10–L14; notebooks U02_C1, U02_C2", items)


def s13():
    items = [
        M("""
        ## Aim
        Query a public *E. coli* expression dataset with GEO2R, list the top differentially expressed genes and map them to
        KEGG pathways.

        ## The biological question
        *E. coli* Hpx⁻ cells lack the main H₂O₂-scavenging enzymes (KatG, KatE, AhpCF). Which genes respond to the internal
        peroxide that accumulates?

        ## Part A — Walkthrough: GEO2R
        1. Open https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE56133 and click **Analyze with GEO2R**.
        2. Define groups: "WT" for GSM1356325–GSM1356327 and "Hpx" for GSM1356349–GSM1356351 (the samples of GDS5163).
        3. Keep the defaults (Benjamini–Hochberg adjustment, auto-detect log transformation) and click **Analyze**.
        4. **What you should see:** a volcano plot, a box plot of the six arrays and a top table. Download the full table.

        GEO2R runs the R package **limma**. We ran limma 3.68.5 on the GDS5163 value matrix with the same contrast
        (`data/expected/limma_GDS5163_hpx_vs_wt.tsv`; command in `tool_runs.tsv`), so this notebook works offline. Its numbers
        should match your GEO2R table closely (GEO2R may use the GSE series matrix rather than the GDS values).
        """),
        C("""
        lim = pd.read_csv(DATA_DIR / "expected" / "limma_GDS5163_hpx_vs_wt.tsv", sep="\\t")
        print(len(lim), "probes")
        lim.head(10)
        """),
        T("""
        sig = lim[(lim["adj.P.Val"] < 0.05) & (lim.logFC.abs() >= 1)]
        n_up = ...
        n_down = ...
        n_up, n_down
        """, """
        sig = lim[(lim["adj.P.Val"] < 0.05) & (lim.logFC.abs() >= 1)]
        n_up = int((sig.logFC > 0).sum())
        n_down = int((sig.logFC < 0).sum())
        n_up, n_down
        """),
        K("""
        assert n_up + n_down == 551, "use adj.P.Val < 0.05 and |logFC| >= 1"
        print("Part A passed")
        """),
        C("""
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.scatter(lim.logFC, -np.log10(lim["adj.P.Val"]), s=6, c="lightgrey")
        ax.scatter(sig.logFC, -np.log10(sig["adj.P.Val"]), s=8, c=np.where(sig.logFC > 0, "tab:red", "tab:blue"))
        for g in ["katG", "ahpC", "grxA", "trxC", "hemH", "dps"]:
            r = lim[lim.gene == g].iloc[0]
            ax.annotate(g, (r.logFC, -np.log10(r["adj.P.Val"])), fontsize=8)
        ax.set_xlabel("log2 fold change (Hpx- / WT)"); ax.set_ylabel("-log10 adjusted p")
        plt.tight_layout(); plt.savefig(OUT_DIR / "volcano_limma.png", dpi=110); plt.show()
        """),
        M("""
        ## Part B — Top 20 genes and their pathways
        Join the top genes with the KEGG table from S08 (by locus tag).
        """),
        C("""
        top20 = lim.sort_values("adj.P.Val").drop_duplicates("gene").head(20)
        kegg = pd.read_csv(DATA_DIR / "function" / "ecoli_k12_kegg_pathways.tsv", sep="\\t")
        kegg = kegg[~kegg.pathway_id.isin(["eco01100", "eco01110", "eco01120", "eco01230", "eco01200", "eco01240"])]   # drop global maps
        paths = kegg.groupby("locus_tag").pathway_name.apply(lambda s: "; ".join(sorted(set(s)))[:70])
        top20 = top20.assign(pathways=top20.locus_tag.map(paths).fillna("(none)"))
        top20[["gene", "logFC", "adj.P.Val", "pathways"]]
        """),
        O("record the top 20 genes, their fold changes and pathways. Which known regulon do the up-regulated genes belong to? Why are katG and ahpC at the top?",
          "Up: grxA, trxC, hemH, dps and others of the OxyR regulon (peroxide defence, haem biosynthesis). katG and ahpC/ahpF are the most strongly decreased because they were deleted to make the Hpx- strain: a positive control. Down-regulated genes include anaerobic respiration (nap, dms) and chemotaxis (tar, tap)."),
        M("""
        ## Interpretation questions
        1. Why must the adjusted p-value, not the raw p-value, be used to call genes?
        2. Why do deleted genes still give a (low) signal on the array?
        3. Name one method to confirm three of these genes independently.

        ## Extension
        Repeat with GDS2427 / GSE4724 (argR mutant vs wild type with arginine): `limma_GDS2427_argR_vs_wt.tsv`.
        """),
        *closing("""
        - Assigning samples to the wrong group in GEO2R (check the GSM titles).
        - Log-transforming data that are already log2.
        - Reading the top table without the adjusted p-value column.
        """, """
        1. GEO2R (limma) compares groups of GEO samples in the browser.
        2. In Hpx- cells 551 genes change at adjusted p < 0.05 and ≥ 2-fold.
        3. The OxyR regulon is induced; the deleted genes are the strongest decreases.
        """),
    ]
    return build("S13", "S13_Expression_from_GEO", "Expression Profiling from Public Data (GEO2R)", 13, 13, "LO7", 100,
                 "Lectures L27–L28; notebooks U04_C1, U04_C2", items)


def s14():
    items = [
        M("""
        ## Aim
        Work session for the mini-project (see `assessments/mini_project/`). This notebook gives a starting analysis that you
        adapt to your own genome pair.

        ## Steps for your group
        1. Pick a pair from `assessments/mini_project/genome_pairs.md` and download both genomes and proteomes from NCBI.
        2. Make feature tables (as in `data/annotation/`) and run all-against-all BLASTP both ways (S11 commands).
        3. Compute size, GC, gene count, coding fraction, RBH counts and lists of unique genes.
        4. Choose **one** biological difference and explain it from the gene content.

        Below, the same analysis on the course pair *M. genitalium* / *M. pneumoniae* shows the expected output.
        """),
        C("""
        mg = pd.read_csv(DATA_DIR / "annotation" / "mgenitalium_NC_000908_features.tsv", sep="\\t", keep_default_na=False)
        mp = pd.read_csv(DATA_DIR / "annotation" / "mpneumoniae_NC_000912_features.tsv", sep="\\t", keep_default_na=False)
        a = pd.read_csv(DATA_DIR / "expected" / "blastp_mgen_vs_mpneu_besthits.tsv", sep="\\t")
        b = pd.read_csv(DATA_DIR / "expected" / "blastp_mpneu_vs_mgen_besthits.tsv", sep="\\t")
        back = dict(zip(b.qseqid, b.sseqid))
        rbh = a[[back.get(s) == q for q, s in zip(a.qseqid, a.sseqid)]]
        summary = pd.DataFrame({
            "genome_bp": [580076, 816394],
            "proteins": [mg.loc[mg.protein_id != "", "protein_id"].nunique(), mp.loc[mp.protein_id != "", "protein_id"].nunique()],
            "with_RBH": [len(rbh), len(rbh)]}, index=["M. genitalium", "M. pneumoniae"])
        summary["unique"] = summary.proteins - summary.with_RBH
        summary
        """),
        T("""
        mp_only = mp[(mp.protein_id != "") & ~mp.protein_id.isin(set(rbh.sseqid))]
        top_products = ...     # the 10 most common products among mp_only (value_counts)
        top_products
        """, """
        mp_only = mp[(mp.protein_id != "") & ~mp.protein_id.isin(set(rbh.sseqid))]
        top_products = mp_only["product"].value_counts().head(10)
        top_products
        """),
        K("""
        assert len(top_products) == 10
        print("Template step passed")
        """),
        O("write the one-paragraph biological explanation your report will develop.",
          "Example: M. pneumoniae has 194 more proteins than M. genitalium without a reciprocal partner, many of them lipoproteins and hypothetical proteins from expanded multigene families; this larger repertoire, rather than new core functions, accounts for most of its extra 236 kb."),
        *closing("""
        - Comparing a draft assembly with a complete genome without noting it.
        - Using different annotation sources for the two genomes (counts are then not comparable).
        """, """
        1. Reuse the S01, S10 and S11 code on your pair.
        2. Report one difference with evidence (genes, identities, products).
        """),
    ]
    return build("S14", "S14_Mini_Project_Work_Session", "Mini-Project Work Session", 14, 14, "all", 120,
                 "Mini-project brief; notebooks U03_P2, U03_C5", items)


def s15():
    items = [
        M("""
        ## Practical examination and viva

        **Format.** Each student draws one task from section A (gene finding or BLAST) and one from section B (database task)
        of `assessments/exams/practical_exam_pool.md`. 90 minutes, open notes, no internet except the named web servers.
        Viva: 10 minutes on your practical record.

        **Marking.** Correct commands and parameters 40 %; correct result 30 %; interpretation 30 %.

        Below is a worked example of one section A task so you know what a complete answer looks like.

        ### Example task A3
        "Run GLIMMER3 on phage lambda, report the number of predictions and the sensitivity and specificity against RefSeq."
        """),
        C("""
        def read_glimmer(path):
            rows = []
            for line in open(path):
                if line.startswith(">") or not line.strip():
                    continue
                orf, a, b, frame, score = line.split()[:5]
                rows.append({"strand": "+" if frame.startswith("+") else "-", "stop": int(b)})
            return pd.DataFrame(rows)

        g = read_glimmer(DATA_DIR / "expected" / "glimmer3_lambda.predict")
        ref = pd.read_csv(DATA_DIR / "annotation" / "lambda_NC_001416_features.tsv", sep="\\t", keep_default_na=False)
        ref = ref[ref.type == "CDS"]
        R = set(zip(ref.strand, ref.end.where(ref.strand == "+", ref.start)))
        P = set(zip(g.strand, g.stop))
        tp = len(P & R)
        print(f"predictions {len(P)}, reference stops {len(R)}, TP {tp}, sensitivity {tp / len(R):.3f}, specificity {tp / len(P):.3f}")
        """),
        T("""
        sensitivity = ...
        specificity = ...
        round(sensitivity, 3), round(specificity, 3)
        """, """
        sensitivity = tp / len(R)
        specificity = tp / len(P)
        round(sensitivity, 3), round(specificity, 3)
        """),
        K("""
        assert (round(sensitivity, 3), round(specificity, 3)) == (0.831, 0.922)
        print("Example passed")
        """),
        O("write the interpretation part of the answer (3–4 sentences).",
          "GLIMMER found 59 of 71 distinct lambda gene stops (sensitivity 0.83) and 59 of its 64 predictions were correct (specificity 0.92). Lambda is too short to train a codon model well; the missed genes are mostly short. Prodigal in metagenomic mode does better on lambda (0.87 and 1.00) because it uses pre-trained models."),
        *closing("""
        - Writing only numbers without the commands that produced them.
        - Not stating the reference used for evaluation.
        """, """
        A full answer has: commands, result table, interpretation.
        """),
    ]
    return build("S15", "S15_Practical_Exam", "Practical Examination: Briefing and Worked Example", 15, 15, "all", 120,
                 "All practicals", items)


SESSIONS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15]


def main():
    from builder.common import clear_outputs, execute
    rows = []
    only = sys.argv[1:]
    for fn in SESSIONS:
        if only and fn.__name__.upper() not in only:
            continue
        stu, sol = fn()
        for p, kind in ((sol, "sol"), (stu, "stu")):
            try:
                dt = execute(p, keep_outputs=(kind == "sol"), upto_todo=(kind == "stu"))
                rows.append((p.name, "PASS", round(dt, 1)))
            except Exception as e:  # noqa: BLE001
                rows.append((p.name, "FAIL " + str(e)[-600:], 0))
            if kind == "stu":
                nb = nbf.read(open(p), as_version=4)
                clear_outputs(nb)
                nbf.write(nb, open(p, "w"))
    for r in rows:
        print(f"{r[1][:4]} {r[2]:5}s {r[0]}" + ("" if r[1] == "PASS" else "\n" + r[1]))
    import shutil
    shutil.rmtree(COURSE_ROOT / "outputs", ignore_errors=True)


if __name__ == "__main__":
    main()
