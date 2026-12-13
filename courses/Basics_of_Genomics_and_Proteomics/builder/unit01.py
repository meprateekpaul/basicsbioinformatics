"""
unit01.py - Unit 1, Organization and Structure of Genomes.

Notebooks
  U01_C1_Genome_Size_and_Gene_Density
  U01_C2_GC_Content_Skew_and_Repeats
  U01_C3_Exons_Introns_and_Coding_Fraction
  U01_P_Genome_Organization (+ solutions)
  U01_Q_Genome_Organization (+ key)
"""

import numpy as np
import pandas as pd
from Bio import SeqIO

from .common import (DATA_DIR, NOTEBOOKS_DIR, UNITS, Exercise, Question, build_practice,
                     build_quiz, code, header_cell, md, save, setup_cell)
import nbformat as nbf

UNIT_DIR = NOTEBOOKS_DIR / UNITS[1][0]
SOL = UNIT_DIR / "solutions"


# ---------------------------------------------------------------------------
def c1():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U01_C1", "Genome Size and Gene Density", 1, "Course", 35, "★☆☆",
                    "Lectures L02–L03, Practical S01 (genome records and statistics)"),
        md("""
        ## 1. What you will learn
        - **Read** a table of genome sizes and gene counts into pandas and convert base pairs to megabases [LO1].
        - **Compute** gene density (protein-coding genes per Mb) for 17 genomes [LO1].
        - **Plot** genome size against gene number on log axes [LO1].
        - **Explain** the C-value paradox from the plot: genome size does not track gene number or organism complexity [LO1].
        """),
        md("""
        ## 2. Biological question
        The axolotl (*Ambystoma mexicanum*) has a genome about nine times the size of ours. Does it have nine times as many genes?
        We answer this with the genome size and gene counts that NCBI reports for 17 reference genomes, from phage lambda to wheat.
        """),
        setup_cell("U01_C1", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt"),
        md("""
        ## 3. The data table
        `data/genome_stats/genome_sizes.tsv` was built from the NCBI Datasets genome report of each reference assembly
        (accession in the `accession` column; lambda from its RefSeq record). `pd.read_csv(..., sep="\\t")` reads a
        tab-separated file into a **DataFrame**: a table with named columns.
        """),
        code("""
        sizes = pd.read_csv(DATA_DIR / "genome_stats" / "genome_sizes.tsv", sep="\\t")
        print(sizes.shape)            # (rows, columns)
        sizes[["organism", "group", "genome_bp", "protein_coding_genes"]]
        """),
        md("""
        ## 4. Concept 1 — units: bp, kb, Mb, Gb
        1 kb = 10³ bp, 1 Mb = 10⁶ bp, 1 Gb = 10⁹ bp. A new column is made by doing arithmetic on an existing column.
        """),
        code("""
        sizes["genome_Mb"] = sizes["genome_bp"] / 1e6
        sizes[["organism", "genome_Mb"]].round(3)
        """),
        md("""
        **Try it.** Change `1e6` to `1e9` and the column name to `genome_Gb`. Before running: which genome will be the only one above 10 Gb?

        **Common mistakes**
        - Mixing bp and Mb in one calculation; always write the unit in the column name.
        - Reading the human figure (about 3.1 Gb) as the diploid content: genome assemblies report one haploid set.
        """),
        md("""
        ## 5. Concept 2 — gene density
        Gene density = protein-coding genes ÷ genome size in Mb. Bacteria pack close to 1,000 genes per Mb because almost
        all of their DNA codes for protein; large eukaryotic genomes are mostly introns, repeats and intergenic DNA.
        """),
        code("""
        sizes["genes_per_Mb"] = sizes["protein_coding_genes"] / sizes["genome_Mb"]
        sizes.sort_values("genes_per_Mb", ascending=False)[["organism", "group", "genome_Mb", "protein_coding_genes", "genes_per_Mb"]].round(1)
        """),
        md("""
        **Try it.** Predict where *Saccharomyces cerevisiae* (12 Mb, about 6,000 genes) falls between *E. coli* and *Drosophila*, then check the sorted table.

        **Common mistakes**
        - Using `total_genes` instead of `protein_coding_genes`: total gene counts include non-coding RNA genes and pseudogenes,
          whose numbers depend strongly on how much RNA evidence the annotators had.
        - Treating a gene count as a fixed fact. Counts change between annotation releases (see `annotation_date`).
        """),
        md("""
        ## 6. Concept 3 — size against gene number on log axes
        Genome sizes span six orders of magnitude, so both axes are logarithmic.
        """),
        code("""
        colours = {"Viruses": "grey", "Bacteria": "tab:blue", "Fungi": "tab:orange", "Protists": "tab:purple",
                   "Plants": "tab:green", "Animals": "tab:red"}
        fig, ax = plt.subplots(figsize=(8, 5.5))
        for group, sub in sizes.groupby("group"):
            ax.scatter(sub["genome_Mb"], sub["protein_coding_genes"], label=group, color=colours[group], s=45)
        for _, r in sizes.iterrows():
            ax.annotate(r["organism"].split()[0][:1] + ". " + r["organism"].split()[1], (r["genome_Mb"], r["protein_coding_genes"]),
                        fontsize=7, xytext=(4, 2), textcoords="offset points")
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlabel("Genome size (Mb, log scale)"); ax.set_ylabel("Protein-coding genes (log scale)")
        ax.set_title("Genome size vs gene number (NCBI reference genomes)")
        ax.legend(fontsize=8)
        plt.tight_layout(); plt.savefig(OUT_DIR / "genome_size_vs_genes.png", dpi=120); plt.show()
        """),
        md("""
        Up to about 10 Mb the points climb steeply: in viruses and bacteria more DNA means more genes. Above that the cloud
        flattens: from *C. elegans* (100 Mb) to the axolotl (29,000 Mb) gene number stays between roughly 14,000 and 35,000 while
        genome size rises almost 300-fold. Wheat is the outlier on the gene axis because it is hexaploid (three related genomes in one nucleus).

        ## 7. Concept 4 — the C-value paradox in numbers
        The C-value is the amount of DNA in a haploid genome. The *paradox* is that it does not match organism complexity or gene number.
        """),
        code("""
        def row(name):
            return sizes[sizes["organism"].str.contains(name)].iloc[0]

        human, axolotl = row("Homo sapiens"), row("Ambystoma")
        print(f"axolotl / human genome size : {axolotl.genome_bp / human.genome_bp:5.1f} x")
        print(f"axolotl / human coding genes: {axolotl.protein_coding_genes / human.protein_coding_genes:5.2f} x")
        eu = sizes[sizes["group"].isin(["Fungi", "Protists", "Plants", "Animals"])]
        print(f"eukaryote genome sizes span {eu.genome_Mb.max() / eu.genome_Mb.min():,.0f}-fold; "
              f"gene numbers span {eu.protein_coding_genes.max() / eu.protein_coding_genes.min():.0f}-fold")
        """),
        md("""
        The extra DNA is mostly non-coding: transposable elements and other repeats, longer introns, and in some lineages
        whole-genome duplication. That resolution of the paradox is the subject of Lecture L03.

        **Try it.** Replace `"Ambystoma"` with `"Triticum"`. Is wheat's gene ratio to human closer to its genome-size ratio than the axolotl's?

        **Common mistakes**
        - Concluding that the axolotl is "more complex" because its genome is larger. Size reflects non-coding DNA content, not complexity.
        - Forgetting polyploidy when comparing plant gene counts.
        """),
        md("""
        ## 8. Compare with the tool
        In Practical S01 you open the NCBI Genome page of each organism (search the accession in the `accession` column).
        The size and gene numbers there are the same figures used here; if NCBI has released a new annotation since this table
        was built (see `annotation_date`), the counts may differ by a few genes.
        """),
        code("""
        sizes[["organism", "accession", "annotation", "annotation_date"]]
        """),
        md("""
        ## 9. Summary
        1. Genome sizes range from 48.5 kb (phage lambda) to 29 Gb (axolotl) in this table.
        2. Gene density is about 900–1,000 genes/Mb in bacteria and falls to single digits in the largest genomes.
        3. Gene number levels off at about 14,000–35,000 in animals and plants (more in polyploids).
        4. Genome size is not a measure of complexity: this is the C-value paradox.
        5. Most of the extra DNA in large genomes is repeats, introns and intergenic sequence.

        | Function | What it did |
        |---|---|
        | `pd.read_csv(path, sep="\\t")` | read a tab-separated table |
        | `df["new"] = df["a"] / df["b"]` | make a new column |
        | `df.sort_values("col")` | sort rows |
        | `df.groupby("col")` | loop over groups |
        | `ax.set_xscale("log")` | logarithmic axis |

        ## 10. Next
        `U01_C2_GC_Content_Skew_and_Repeats` (base composition along a genome), then `U01_P_Genome_Organization` and `U01_Q_Genome_Organization`.
        """),
    ]
    return nb


# ---------------------------------------------------------------------------
def c2():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U01_C2", "GC Content, GC Skew and Repeats", 1, "Course", 40, "★★☆",
                    "Lectures L04–L06, Practical S02 (repeats, GC skew and gene structure)", "U01_C1"),
        md("""
        ## 1. What you will learn
        - **Compute** GC content in sliding windows along the phage lambda genome [LO1].
        - **Calculate** GC skew and cumulative GC skew, and use them to find the replication origin and terminus of *E. coli* [LO1].
        - **Find** simple tandem repeats in a sequence with a pattern search [LO1].
        - **Compare** the result with the EMBOSS `geecee` and `etandem` output from the practical [LO1].
        """),
        md("""
        ## 2. Biological question
        A bacterial chromosome is copied from one origin (*oriC*) in both directions to a terminus. The two replication arms
        have a slight excess of G over C on the leading strand. Can we find *oriC* in *E. coli* K-12 from base composition alone,
        without any annotation?
        """),
        setup_cell("U01_C2", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport re\nfrom Bio import SeqIO"),
        md("""
        ## 3. Concept 1 — GC content in windows
        GC content = (G + C) / length × 100. Over a whole genome it is one number; in **sliding windows** it shows regions that differ,
        such as genes acquired from other organisms. Lambda is a good first case: its left half (head and tail genes) is GC-richer than its right half.
        """),
        code("""
        lam = SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta")
        seq = str(lam.seq).upper()
        print(lam.id, len(seq), "bp")
        gc_total = 100 * (seq.count("G") + seq.count("C")) / len(seq)
        print(f"whole-genome GC = {gc_total:.2f} %")

        window, step = 2000, 500
        starts = list(range(0, len(seq) - window + 1, step))
        gc = [100 * (seq[s:s + window].count("G") + seq[s:s + window].count("C")) / window for s in starts]
        mid = [s + window / 2 for s in starts]
        fig, ax = plt.subplots(figsize=(9, 3))
        ax.plot(np.array(mid) / 1000, gc)
        ax.axhline(gc_total, ls="--", color="grey")
        ax.set_xlabel("position (kb)"); ax.set_ylabel("GC %"); ax.set_title("Phage lambda, 2 kb windows, 500 bp step")
        plt.tight_layout(); plt.savefig(OUT_DIR / "lambda_gc_windows.png", dpi=110); plt.show()
        half = len(seq) // 2
        for name, part in [("left half", seq[:half]), ("right half", seq[half:])]:
            print(f"{name}: GC = {100 * (part.count('G') + part.count('C')) / len(part):.1f} %")
        """),
        md("""
        **Try it.** Change `window` to `500`. The curve becomes noisier: why does a smaller window give larger swings?

        **Common mistakes**
        - Using lower-case and upper-case letters together: `.upper()` first.
        - Reading single-window peaks as biology. Compare with the window-to-window noise first.
        """),
        md("""
        ## 4. Concept 2 — GC skew and cumulative skew
        GC skew = (G − C) / (G + C) in a window. On the leading strand of each replication arm it is slightly positive;
        the sign flips at the origin and at the terminus. The **cumulative** skew (running sum) turns the sign changes into a
        V shape: its **minimum** marks the origin and its **maximum** the terminus.

        The full *E. coli* genome (4.6 Mb) is not shipped with the course, so we use the 10 kb window table made from
        NC_000913.3 by `data/build_data.py`.
        """),
        code("""
        skew = pd.read_csv(DATA_DIR / "genome_stats" / "ecoli_k12_gc_skew_10kb.tsv", sep="\\t")
        print(skew.head())
        i_min, i_max = skew["cumulative_skew"].idxmin(), skew["cumulative_skew"].idxmax()
        ori_est = skew.loc[i_min, "window_end"]
        ter_est = skew.loc[i_max, "window_end"]
        print(f"cumulative skew minimum (origin estimate)  : {ori_est:,} bp")
        print(f"cumulative skew maximum (terminus estimate): {ter_est:,} bp")

        fig, ax = plt.subplots(figsize=(9, 3.5))
        ax.plot(skew["window_start"] / 1e6, skew["cumulative_skew"])
        ax.axvline(3925744 / 1e6, color="red", ls="--", label="annotated oriC (3,925,744)")
        ax.set_xlabel("position (Mb)"); ax.set_ylabel("cumulative GC skew"); ax.legend()
        ax.set_title("E. coli K-12 MG1655, 10 kb windows")
        plt.tight_layout(); plt.savefig(OUT_DIR / "ecoli_cumulative_skew.png", dpi=110); plt.show()
        """),
        md("""
        The minimum falls within one window of the *oriC* annotated in the GenBank record (`rep_origin 3925744..3925975`).
        The maximum lies near 1.6 Mb, roughly opposite the origin on the circle, where the *ter* sites and *dif* are.

        **Try it.** Do the same for the pathogenic strain: change the file name to `ecoli_o157_gc_skew_10kb.tsv`. O157:H7 is
        about 0.9 Mb larger; is its origin estimate still near 3.9 Mb from the start of the record?

        **Common mistakes**
        - Expecting a large skew in each window: the per-window values are only a few percent and noisy; the cumulative sum is what reveals the trend.
        - Forgetting that the "start" of a circular chromosome record is a convention (for *E. coli*, the *thrL* gene), not a biological start.
        """),
        md("""
        ## 5. Concept 3 — simple tandem repeats
        A tandem repeat is a unit repeated head to tail, such as `CACACACA` (unit `CA`). A **regular expression** can find runs
        of a short unit repeated many times. `(([ACGT]{2,6})\\2{3,})` means: a unit of 2–6 bases followed by at least three more copies of itself.
        """),
        code("""
        pattern = re.compile(r"(([ACGT]{2,6})\\2{3,})")
        hits = []
        for m in pattern.finditer(seq):
            unit = m.group(2)
            if len(set(unit)) > 1:                       # ignore homopolymer runs such as AAAAAAAA
                hits.append((m.start() + 1, unit, len(m.group(1)) // len(unit), len(m.group(1))))
        reps = pd.DataFrame(hits, columns=["start", "unit", "copies", "length_bp"])
        print(len(reps), "tandem runs of >= 4 copies")
        reps.sort_values("length_bp", ascending=False).head(10)
        """),
        md("""
        Lambda, like most phage and bacterial genomes, has few and short tandem repeats; human DNA has hundreds of thousands
        of microsatellites. The first 12 nt of the lambda record are not a repeat either: they are the single-stranded
        5' overhang of the left *cos* end. The right end carries the complementary 12-nt overhang on the other strand, so the
        two ends pair and circularise the genome after infection.
        """),
        code("""
        left = seq[:12]
        print("left cos overhang      :", left)
        print("its reverse complement :", str(lam.seq[:12].reverse_complement()))
        """),
        md("""
        **Try it.** Lower the copy number to `\\2{2,}` (at least three copies). How many more runs appear? Are short runs likely to be meaningful?

        **Common mistakes**
        - Counting overlapping matches twice; `finditer` returns non-overlapping matches.
        - Confusing tandem repeats (adjacent copies) with interspersed repeats (copies scattered across the genome, such as Alu or LINE-1).
        """),
        md("""
        ## 6. Compare with the tool
        In Practical S02 you ran EMBOSS `geecee` (GC content) and `etandem` (tandem repeats) on the same lambda file.
        Their saved output is in `data/expected/`.
        """),
        code("""
        print((DATA_DIR / "expected" / "emboss_geecee_lambda.txt").read_text())
        print("\\n".join((DATA_DIR / "expected" / "emboss_etandem_lambda.txt").read_text().splitlines()[:30]))
        """),
        md("""
        `geecee` reports the GC fraction (0–1) for the whole sequence, which should equal `gc_total / 100` above. `etandem`
        allows mismatches between copies and scores them, so its list is not identical to our exact-match regular expression.

        ## 7. Summary
        1. GC content varies along a genome; lambda's left half is GC-richer than its right half.
        2. GC skew changes sign at the replication origin and terminus of a bacterial chromosome.
        3. The minimum of the cumulative skew of *E. coli* K-12 lies at the annotated *oriC* (about 3.93 Mb).
        4. Tandem repeats are adjacent copies of a unit; phage and bacterial genomes have few of them.
        5. Window size trades resolution against noise.

        | Function | What it did |
        |---|---|
        | `seq.count("G")` | count a base |
        | `df["col"].idxmin()` | row of the smallest value |
        | `re.compile(...).finditer(seq)` | find pattern matches |
        | `SeqIO.read(path, "fasta")` | read one FASTA record |

        ## 8. Next
        `U01_C3_Exons_Introns_and_Coding_Fraction`, then `U01_P_Genome_Organization`.
        """),
    ]
    return nb


# ---------------------------------------------------------------------------
def c3():
    nb = nbf.v4.new_notebook()
    nb.cells += [
        header_cell("U01_C3", "Exons, Introns and Coding Fraction", 1, "Course", 40, "★★☆",
                    "Lectures L06–L07, Practical S02 (gene structure in NCBI Gene)", "U01_C2"),
        md("""
        ## 1. What you will learn
        - **Read** exon coordinates of human *HBB* and *TP53* from their RefSeqGene GenBank records [LO1].
        - **Compute** exon and intron lengths and the coding fraction of each gene [LO1].
        - **Compare** the coding fraction of a human gene with that of a whole bacterial genome [LO1].
        - **Count** the protein isoforms one human gene encodes [LO1, LO2].
        """),
        md("""
        ## 2. Biological question
        The β-globin gene (*HBB*) makes a 147-residue protein, yet the gene spans more than 1.6 kb of DNA. Where is the rest,
        and how does a human gene compare with *E. coli*, where about 86 % of the genome codes for protein?
        """),
        setup_cell("U01_C3", "import pandas as pd\nimport numpy as np\nfrom Bio import SeqIO"),
        md("""
        ## 3. Concept 1 — features in a RefSeqGene record
        A RefSeqGene record (`NG_` accession) holds the genomic DNA of one gene plus 5 kb on each side. Its `mRNA` feature is a
        *join* of exon intervals; its `CDS` feature is the join of the protein-coding parts. Biopython stores each join as a list of
        parts. Python coordinates start at 0 and the end is exclusive, so `len(part)` is the exon length.
        """),
        code("""
        hbb = SeqIO.read(DATA_DIR / "human_genes" / "hbb_human_NG_059281.gb", "genbank")
        print(hbb.id, len(hbb.seq), "bp |", hbb.description)
        for f in hbb.features:
            if f.type in ("gene", "mRNA", "CDS"):
                print(f.type, f.qualifiers.get("gene"), f.qualifiers.get("transcript_id", f.qualifiers.get("protein_id")), f.location)
        """),
        md("""
        ## 4. Concept 2 — exon and intron lengths
        Introns are the gaps between consecutive exons of the mRNA.
        """),
        code("""
        def exon_table(record, transcript_id):
            mrna = next(f for f in record.features
                        if f.type == "mRNA" and transcript_id in f.qualifiers.get("transcript_id", [""])[0])
            parts = sorted(mrna.location.parts, key=lambda p: int(p.start))
            rows = []
            for i, p in enumerate(parts, 1):
                rows.append({"feature": f"exon {i}", "start": int(p.start) + 1, "end": int(p.end), "length": len(p)})
                if i < len(parts):
                    nxt = parts[i]
                    rows.append({"feature": f"intron {i}", "start": int(p.end) + 1, "end": int(nxt.start), "length": int(nxt.start) - int(p.end)})
            return pd.DataFrame(rows)

        hbb_tab = exon_table(hbb, "NM_000518")
        hbb_tab
        """),
        code("""
        def summary(record, transcript_id, protein_id):
            tab = exon_table(record, transcript_id)
            cds = next(f for f in record.features if f.type == "CDS" and protein_id in f.qualifiers.get("protein_id", [""])[0])
            span = tab["end"].max() - tab["start"].min() + 1
            exonic = tab[tab.feature.str.startswith("exon")]["length"].sum()
            return {"exons": int(tab.feature.str.startswith("exon").sum()), "gene span (bp)": int(span),
                    "mRNA (bp)": int(exonic), "CDS (bp)": len(cds.location),
                    "protein (aa)": len(cds.location) // 3 - 1,
                    "coding fraction of span": round(len(cds.location) / span, 3)}

        summary(hbb, "NM_000518", "NP_000509")
        """),
        md("""
        **Try it.** Before running the next cell, guess how many exons the tumour suppressor *TP53* has and how long its gene is.

        **Common mistakes**
        - Counting the stop codon as an amino acid: CDS length ÷ 3 − 1 = residues.
        - Taking the `gene` feature length as the mRNA length: the gene span includes the introns.
        """),
        code("""
        tp53 = SeqIO.read(DATA_DIR / "human_genes" / "tp53_human_NG_017013.gb", "genbank")
        tp53_tab = exon_table(tp53, "NM_000546")
        print(tp53_tab.to_string(index=False))
        summary(tp53, "NM_000546", "NP_000537")
        """),
        md("""
        *TP53* (transcript NM_000546) has 11 exons over about 19 kb; exon 1 is entirely untranslated, exon 3 is only 22 bp,
        and intron 1 alone is longer than 10 kb. Only about 6 % of the gene span codes for protein.

        ## 5. Concept 3 — one gene, several proteins
        Alternative promoters, alternative splicing and alternative polyadenylation give several mRNAs from one gene.
        The *TP53* RefSeqGene record lists every curated transcript and protein.
        """),
        code("""
        rows = []
        for f in tp53.features:
            if f.type == "CDS" and f.qualifiers.get("gene") == ["TP53"]:
                rows.append({"protein_id": f.qualifiers["protein_id"][0], "exons_in_CDS": len(f.location.parts),
                             "length_aa": len(f.location) // 3 - 1, "product": f.qualifiers.get("product", [""])[0]})
        iso = pd.DataFrame(rows).sort_values("length_aa", ascending=False)
        print(len(iso), "TP53 protein records in NG_017013.2,", iso["product"].nunique(), "distinct isoforms")
        iso
        """),
        md("""
        Two of the protein records (NP_000537 and NP_001119584) encode the same isoform a from different transcripts,
        which differ only in their untranslated exons. The record also contains a second gene, *WRAP53*, on the opposite strand and overlapping *TP53* exon 1: genes in
        human DNA can overlap too, though far less often than in viruses.

        **Common mistakes**
        - Thinking an isoform is a different gene: all isoforms share exons and the same gene ID.
        - Assuming the longest isoform is the only functional one.

        ## 6. Concept 4 — coding fraction of a bacterial genome
        For *E. coli* we use the RefSeq feature table: mark every base covered by a protein-coding CDS and divide by the genome length.
        Overlapping genes are counted once because we mark positions in a True/False array.
        """),
        code("""
        feats = pd.read_csv(DATA_DIR / "annotation" / "ecoli_k12_NC_000913_features.tsv", sep="\\t")
        genome_len = 4641652
        cds = feats[(feats["type"] == "CDS") & (feats["pseudo"] == "no")]
        covered = np.zeros(genome_len, dtype=bool)
        for s, e in zip(cds["start"], cds["end"]):
            covered[s - 1:e] = True
        print(f"E. coli K-12: {len(cds)} protein-coding CDS, coding fraction = {covered.mean():.3f}")
        print(f"HBB gene    : coding fraction of the gene span = {summary(hbb, 'NM_000518', 'NP_000509')['coding fraction of span']}")
        print(f"TP53 gene   : coding fraction of the gene span = {summary(tp53, 'NM_000546', 'NP_000537')['coding fraction of span']}")
        """),
        md("""
        Across the whole human genome only about 1–1.5 % of the DNA is protein-coding exon; single genes such as *HBB* look
        better only because we measured within the gene, ignoring the intergenic DNA around it.

        ## 7. Compare with the tool
        In Practical S02 you opened *HBB* (Gene ID 3043) and *TP53* (Gene ID 7157) in NCBI Gene and recorded exon counts from
        the graphical view. Your table should match `hbb_tab` and `tp53_tab` above. If NCBI shows NM_000546.6, its exon
        coordinates are the same; only the version number changed.

        ## 8. Summary
        1. A RefSeqGene record gives exon coordinates as a join in the mRNA feature.
        2. *HBB*: 3 exons, 2 introns, 147-residue protein.
        3. *TP53*: 11 exons over about 19 kb, several protein isoforms from one gene.
        4. *E. coli* K-12 is about 86 % coding; a human gene span is mostly intron.
        5. Coding fraction is the clearest single number separating prokaryote and eukaryote genome organisation.

        | Function | What it did |
        |---|---|
        | `SeqIO.read(path, "genbank")` | read a GenBank record |
        | `feature.location.parts` | the exon intervals of a join |
        | `np.zeros(n, dtype=bool)` | a True/False mask over the genome |
        | `mask.mean()` | fraction of True positions |

        ## 9. Next
        `U01_P_Genome_Organization` (practice) and `U01_Q_Genome_Organization` (quiz).
        """),
    ]
    return nb


# ---------------------------------------------------------------------------
def coding_fraction(feature_file, genome_len):
    f = pd.read_csv(DATA_DIR / "annotation" / feature_file, sep="\t")
    cds = f[(f["type"] == "CDS") & (f["pseudo"] == "no")]
    m = np.zeros(genome_len, bool)
    for s, e in zip(cds["start"], cds["end"]):
        m[s - 1:e] = True
    return len(cds), m.mean()


def practice():
    intro = """
    ## How to use this notebook
    Each exercise states the biological question, the task and what the answer should look like. Replace every `...`
    in the `TODO` cell, run it, then run the **Check** cell under it. Do not edit the check cells.
    Unit 1 data: `data/annotation/` (feature tables), `data/genome_stats/` (sizes and lengths), `data/genomes/` (sequences).
    """
    ex = [
        Exercise("Ex 1.1", "★", "Convert genome sizes", "Genome sizes are quoted in bp, kb, Mb and Gb.",
                 "Read `genome_stats/record_lengths.tsv` into `lengths` and add a column `length_Mb` (length in Mb).",
                 "a DataFrame with a new column; *M. leprae* is about 3.27 Mb.",
                 """
                 import pandas as pd
                 lengths = pd.read_csv(DATA_DIR / "genome_stats" / "record_lengths.tsv", sep="\\t")
                 lengths["length_Mb"] = ...
                 lengths
                 """,
                 """
                 import pandas as pd
                 lengths = pd.read_csv(DATA_DIR / "genome_stats" / "record_lengths.tsv", sep="\\t")
                 lengths["length_Mb"] = lengths["length_bp"] / 1e6
                 lengths
                 """,
                 """
                 assert "length_Mb" in lengths.columns, "add a column called length_Mb"
                 v = lengths.set_index("accession").loc["NC_002677.1", "length_Mb"]
                 assert abs(v - 3.268203) < 1e-6, f"M. leprae should be 3.268 Mb, got {v}"
                 print("Ex 1.1 passed")
                 """,
                 section="## Warm-up ★"),
        Exercise("Ex 1.2", "★", "Count protein-coding genes in three reduced genomes",
                 "*Rickettsia prowazekii* (typhus), *Mycobacterium leprae* (leprosy) and *Buchnera aphidicola* (aphid symbiont) all live inside host cells and have lost genes.",
                 "For each feature table, count CDS rows that are **not** pseudogenes (`pseudo == \"no\"`). Store the counts in the dictionary `n_cds`.",
                 "three integers between 500 and 3,000.",
                 """
                 files = {"Rickettsia": "rprowazekii_NC_000963_features.tsv",
                          "M. leprae": "mleprae_NC_002677_features.tsv",
                          "Buchnera": "buchnera_NC_002528_features.tsv"}
                 n_cds = {}
                 for name, fname in files.items():
                     t = pd.read_csv(DATA_DIR / "annotation" / fname, sep="\\t")
                     n_cds[name] = ...   # rows where type is "CDS" and pseudo is "no"
                 n_cds
                 """,
                 """
                 files = {"Rickettsia": "rprowazekii_NC_000963_features.tsv",
                          "M. leprae": "mleprae_NC_002677_features.tsv",
                          "Buchnera": "buchnera_NC_002528_features.tsv"}
                 n_cds = {}
                 for name, fname in files.items():
                     t = pd.read_csv(DATA_DIR / "annotation" / fname, sep="\\t")
                     n_cds[name] = int(((t["type"] == "CDS") & (t["pseudo"] == "no")).sum())
                 n_cds
                 """,
                 """
                 import hashlib
                 assert set(n_cds) == {"Rickettsia", "M. leprae", "Buchnera"}, "keep the three names as keys"
                 assert all(400 < v < 3000 for v in n_cds.values()), f"counts look wrong: {n_cds}"
                 assert hashlib.sha256(str(sorted(n_cds.values())).encode()).hexdigest()[:10] == "%HASH12%", \\
                     "close, but not the right counts: did you exclude pseudogenes?"
                 print("Ex 1.2 passed")
                 """),
        Exercise("Ex 1.3", "★", "Gene density", "Bacteria usually carry close to one gene per kilobase.",
                 "Using `n_cds` and the lengths from Ex 1.1, compute genes per Mb for each genome. Store the result in the dictionary `density`.",
                 "*Buchnera* and *Rickettsia* near 750–900 genes/Mb; *M. leprae* clearly lower.",
                 """
                 acc = {"Rickettsia": "NC_000963.1", "M. leprae": "NC_002677.1", "Buchnera": "NC_002528.1"}
                 Mb = lengths.set_index("accession")["length_Mb"]
                 density = {name: ... for name in n_cds}
                 density
                 """,
                 """
                 acc = {"Rickettsia": "NC_000963.1", "M. leprae": "NC_002677.1", "Buchnera": "NC_002528.1"}
                 Mb = lengths.set_index("accession")["length_Mb"]
                 density = {name: n_cds[name] / Mb[acc[name]] for name in n_cds}
                 density
                 """,
                 """
                 assert min(density, key=density.get) == "M. leprae", "M. leprae should have the lowest density"
                 assert 650 < density["M. leprae"] < 720, f"M. leprae density {density['M. leprae']:.0f} is off"
                 print("Ex 1.3 passed")
                 """),
        Exercise("Ex 1.4", "★★", "Coding fraction", "Gene density can hide long genes; coding fraction measures the share of DNA that codes for protein.",
                 "Complete `coding_fraction()` so that it marks every base covered by a non-pseudogene CDS and returns the fraction covered. Store results for the three genomes in `cf`.",
                 "fractions between 0 and 1; one genome is far below the others.",
                 """
                 import numpy as np
                 def coding_fraction(fname, genome_len):
                     t = pd.read_csv(DATA_DIR / "annotation" / fname, sep="\\t")
                     cds = t[(t["type"] == "CDS") & (t["pseudo"] == "no")]
                     covered = np.zeros(genome_len, dtype=bool)
                     for s, e in zip(cds["start"], cds["end"]):
                         covered[...] = True          # mark positions s..e (1-based, inclusive)
                     return ...

                 L = lengths.set_index("accession")["length_bp"]
                 cf = {name: coding_fraction(files[name], int(L[acc[name]])) for name in files}
                 cf
                 """,
                 """
                 import numpy as np
                 def coding_fraction(fname, genome_len):
                     t = pd.read_csv(DATA_DIR / "annotation" / fname, sep="\\t")
                     cds = t[(t["type"] == "CDS") & (t["pseudo"] == "no")]
                     covered = np.zeros(genome_len, dtype=bool)
                     for s, e in zip(cds["start"], cds["end"]):
                         covered[s - 1:e] = True
                     return covered.mean()

                 L = lengths.set_index("accession")["length_bp"]
                 cf = {name: coding_fraction(files[name], int(L[acc[name]])) for name in files}
                 cf
                 """,
                 """
                 assert all(0 < v < 1 for v in cf.values()), "fractions must be between 0 and 1"
                 assert abs(cf["M. leprae"] - %CF_MLEP%) < 0.002, f"M. leprae coding fraction {cf['M. leprae']:.3f} is off (check the slice s-1:e)"
                 assert cf["Buchnera"] > 0.8, "Buchnera should be above 0.8"
                 print("Ex 1.4 passed")
                 """,
                 section="## Core ★★"),
        Exercise("Ex 1.5", "★★", "Where did the M. leprae genes go?",
                 "*M. leprae* shares an ancestor with *M. tuberculosis* (about 4,000 genes) but has decayed into a genome full of pseudogenes.",
                 "Count pseudogene CDS rows in the *M. leprae* table (`pseudo == \"yes\"`) and store the count in `n_pseudo`; compute the ratio `pseudo_per_gene = n_pseudo / n_cds[\"M. leprae\"]`.",
                 "several hundred pseudogenes; roughly one for every three intact genes.",
                 """
                 ml = pd.read_csv(DATA_DIR / "annotation" / "mleprae_NC_002677_features.tsv", sep="\\t")
                 n_pseudo = ...
                 pseudo_per_gene = ...
                 print(n_pseudo, round(pseudo_per_gene, 2))
                 """,
                 """
                 ml = pd.read_csv(DATA_DIR / "annotation" / "mleprae_NC_002677_features.tsv", sep="\\t")
                 n_pseudo = int(((ml["type"] == "CDS") & (ml["pseudo"] == "yes")).sum())
                 pseudo_per_gene = n_pseudo / n_cds["M. leprae"]
                 print(n_pseudo, round(pseudo_per_gene, 2))
                 """,
                 """
                 assert n_pseudo == %NPSEUDO%, f"expected a different number of pseudogene CDS, got {n_pseudo}"
                 assert 0.25 < pseudo_per_gene < 0.35
                 print("Ex 1.5 passed")
                 """),
        Exercise("Ex 1.6", "★★", "GC skew of a plasmid",
                 "Plasmid pO157 (92.7 kb) carries virulence genes of *E. coli* O157:H7 and replicates from its own origin.",
                 "Compute cumulative GC skew of `po157_plasmid_NC_002128.fasta` in 1,000 bp windows. Store the list in `cum` and the start position (1-based) of the window with the minimum in `min_pos`.",
                 "`cum` has 93 values; `min_pos` is an integer position.",
                 """
                 from Bio import SeqIO
                 pl = str(SeqIO.read(DATA_DIR / "genomes" / "po157_plasmid_NC_002128.fasta", "fasta").seq).upper()
                 cum, running = [], 0.0
                 for s in range(0, len(pl), 1000):
                     w = pl[s:s + 1000]
                     g, c = w.count("G"), w.count("C")
                     running += ...                     # skew of this window, (G - C) / (G + C)
                     cum.append(running)
                 min_pos = ...                          # 1-based start of the window with the smallest cum value
                 print(len(cum), min_pos)
                 """,
                 """
                 from Bio import SeqIO
                 pl = str(SeqIO.read(DATA_DIR / "genomes" / "po157_plasmid_NC_002128.fasta", "fasta").seq).upper()
                 cum, running = [], 0.0
                 for s in range(0, len(pl), 1000):
                     w = pl[s:s + 1000]
                     g, c = w.count("G"), w.count("C")
                     running += (g - c) / (g + c)
                     cum.append(running)
                 min_pos = cum.index(min(cum)) * 1000 + 1
                 print(len(cum), min_pos)
                 """,
                 """
                 assert len(cum) == 93, f"expected 93 windows, got {len(cum)}"
                 assert min_pos == %MINPOS%, "the window of the minimum is not right"
                 print("Ex 1.6 passed")
                 """),
        Exercise("Ex 1.7", "★★★", "Plot the three reduced genomes against E. coli",
                 "Genome reduction in obligate intracellular bacteria removes genes; in *M. leprae* it also left the dead genes behind.",
                 "Make a bar chart of coding fraction for *E. coli* K-12 (`ecoli_k12_NC_000913_features.tsv`, 4,641,652 bp) and the three genomes in `cf`. Save it to `OUT_DIR / \"coding_fraction.png\"` and store the E. coli value in `cf_ecoli`.",
                 "a saved figure; `cf_ecoli` near 0.86.",
                 """
                 import matplotlib.pyplot as plt
                 cf_ecoli = ...
                 names = ["E. coli K-12"] + list(cf)
                 values = [cf_ecoli] + list(cf.values())
                 # draw the bar chart and save it
                 ...
                 """,
                 """
                 import matplotlib.pyplot as plt
                 cf_ecoli = coding_fraction("ecoli_k12_NC_000913_features.tsv", 4641652)
                 names = ["E. coli K-12"] + list(cf)
                 values = [cf_ecoli] + list(cf.values())
                 fig, ax = plt.subplots(figsize=(6, 3.5))
                 ax.bar(names, values, color=["tab:blue", "tab:green", "tab:red", "tab:orange"])
                 ax.set_ylabel("coding fraction"); ax.set_ylim(0, 1)
                 plt.tight_layout(); plt.savefig(OUT_DIR / "coding_fraction.png", dpi=110); plt.show()
                 """,
                 """
                 assert abs(cf_ecoli - 0.858) < 0.005, f"E. coli coding fraction {cf_ecoli:.3f} looks wrong"
                 assert (OUT_DIR / "coding_fraction.png").exists(), "save the figure to OUT_DIR / 'coding_fraction.png'"
                 print("Ex 1.7 passed")
                 """,
                 section="## Challenge ★★★ (optional)"),
    ]
    # fill in data-derived constants
    import hashlib
    L = pd.read_csv(DATA_DIR / "genome_stats" / "record_lengths.tsv", sep="\t").set_index("accession")["length_bp"]
    counts = []
    for f in ["rprowazekii_NC_000963_features.tsv", "mleprae_NC_002677_features.tsv", "buchnera_NC_002528_features.tsv"]:
        t = pd.read_csv(DATA_DIR / "annotation" / f, sep="\t")
        counts.append(int(((t["type"] == "CDS") & (t["pseudo"] == "no")).sum()))
    h = hashlib.sha256(str(sorted(counts)).encode()).hexdigest()[:10]
    _, cf_ml = coding_fraction("mleprae_NC_002677_features.tsv", int(L["NC_002677.1"]))
    ml = pd.read_csv(DATA_DIR / "annotation" / "mleprae_NC_002677_features.tsv", sep="\t")
    npseudo = int(((ml["type"] == "CDS") & (ml["pseudo"] == "yes")).sum())
    pl = str(SeqIO.read(DATA_DIR / "genomes" / "po157_plasmid_NC_002128.fasta", "fasta").seq).upper()
    cum, run = [], 0.0
    for s in range(0, len(pl), 1000):
        w = pl[s:s + 1000]
        g, c = w.count("G"), w.count("C")
        run += (g - c) / (g + c)
        cum.append(run)
    minpos = cum.index(min(cum)) * 1000 + 1
    for e in ex:
        e.check = (e.check.replace("%HASH12%", h).replace("%CF_MLEP%", f"{cf_ml:.4f}")
                   .replace("%NPSEUDO%", str(npseudo)).replace("%MINPOS%", str(minpos)))
    reflection = """
    ## Reflection
    Answer in this markdown cell (two or three sentences each).
    1. *M. leprae* and *Buchnera* both have small gene sets, yet their coding fractions are very different. What does that tell you about how each genome shrank?
    2. Why is coding fraction a better single number than gene density for comparing a bacterium with a human gene region?
    3. The cumulative skew of pO157 has a clear minimum. What would you expect to find annotated near it, and how would you check?
    """
    answers = """
    1. *Buchnera* lost genes by deleting them, so what remains is still densely coding (about 86 %). *M. leprae* inactivated
       genes by mutation but kept the DNA, so hundreds of pseudogenes dilute the coding fraction to about 53 %.
    2. Gene density counts genes but ignores their length and the space between them; coding fraction measures directly how much
       of the DNA is used to encode protein, which is what differs most between bacteria (~85–90 %) and humans (~1.5 % genome-wide).
    3. The plasmid replication origin and its replication initiation (*rep*) gene. Check the GenBank record of NC_002128.1 for a
       `rep_origin` feature or a replication protein near that position (NCBI graphical view or the feature table).
    """
    return build_practice("U01_P", "Genome Organization", 1, 50, "Lectures L02–L07, Practicals S01–S02",
                          "U01_C1, U01_C2, U01_C3", intro, ex, reflection, reflection_answers=answers)


# ---------------------------------------------------------------------------
def quiz():
    sizes = pd.read_csv(DATA_DIR / "genome_stats" / "genome_sizes.tsv", sep="\t")
    y = sizes[sizes.organism.str.contains("Saccharomyces")].iloc[0]
    yeast_density = round(y.protein_coding_genes / (y.genome_bp / 1e6))
    hbb = SeqIO.read(DATA_DIR / "human_genes" / "hbb_human_NG_059281.gb", "genbank")
    mrna = next(f for f in hbb.features if f.type == "mRNA")
    parts = sorted(mrna.location.parts, key=lambda p: int(p.start))
    intron2 = int(parts[2].start) - int(parts[1].end)
    lam = str(SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta").seq).upper()
    lam_gc = round(100 * (lam.count("G") + lam.count("C")) / len(lam), 1)

    intro = """
    ## How to use this quiz
    Ten questions, about 15 minutes. Type your answer between the quotes in each `check(...)` cell and run it.
    You can try again as often as you like. The score cell at the end lists the notebook section to revisit for each miss.
    This is a self-test; graded quizzes are on paper.
    """
    qs = [
        Question("q1", "A", "Which genome in `genome_sizes.tsv` is the largest?", "c", "U01_C1 §4", "LO1",
                 ["(a) Homo sapiens", "(b) Triticum aestivum (wheat)", "(c) Ambystoma mexicanum (axolotl)", "(d) Zea mays (maize)"]),
        Question("q2", "A", "The C-value paradox is the observation that …", "b", "U01_C1 §7", "LO1",
                 ["(a) GC content varies between species", "(b) genome size does not correlate with organism complexity or gene number",
                  "(c) bacteria have more genes than eukaryotes", "(d) the C-value doubles in every cell cycle"]),
        Question("q3", "A", "Which kind of DNA makes up most of the extra length of very large eukaryotic genomes?", "d", "U01_C1 §7", "LO1",
                 ["(a) protein-coding exons", "(b) rRNA genes", "(c) mitochondrial DNA", "(d) repeats such as transposable elements, and long introns"]),
        Question("q4", "A", "On a cumulative GC-skew plot of a circular bacterial chromosome, the replication origin is at the …", "a", "U01_C2 §4", "LO1",
                 ["(a) minimum", "(b) maximum", "(c) point where GC content is highest", "(d) start of the GenBank record"]),
        Question("q5", "A", "`CACACACACA` is an example of a …", "b", "U01_C2 §5", "LO1",
                 ["(a) SINE", "(b) microsatellite (short tandem repeat)", "(c) LINE", "(d) inverted repeat"]),
        Question("q6", "A", "Which feature is typical of prokaryotic but **not** eukaryotic nuclear genomes?", "c", "U01_C3 §6", "LO1",
                 ["(a) introns in most genes", "(b) several linear chromosomes", "(c) operons transcribed as one polycistronic mRNA", "(d) low coding density"]),
        Question("q7", "B", """
                 The table below is the exon/intron table of human *HBB* printed in U01_C3. How many base pairs long is **intron 2**?
                 """, intron2, "U01_C3 §4", "LO1",
                 code_before="""
                 import pandas as pd
                 from Bio import SeqIO
                 rec = SeqIO.read(DATA_DIR / "human_genes" / "hbb_human_NG_059281.gb", "genbank")
                 mrna = next(f for f in rec.features if f.type == "mRNA")
                 parts = sorted(mrna.location.parts, key=lambda p: int(p.start))
                 pd.DataFrame([{"exon": i + 1, "start": int(p.start) + 1, "end": int(p.end)} for i, p in enumerate(parts)])
                 """,
                 student_line='check("q7", "")     # type the intron 2 length in bp (a whole number)'),
        Question("q8", "B", """
                 In U01_C2, the cumulative GC skew of *E. coli* K-12 had its minimum near 3.93 Mb and its maximum near 1.6 Mb.
                 What do these two points correspond to?
                 """, "a", "U01_C2 §4", "LO1",
                 ["(a) origin and terminus of replication", "(b) the two rRNA operons", "(c) start and end of the lac operon", "(d) the largest and smallest genes"]),
        Question("q9", "C", """
                 Use `genome_sizes.tsv` to compute the gene density of *Saccharomyces cerevisiae* in protein-coding genes per Mb.
                 Round to the nearest whole number.
                 """, yeast_density, "U01_C1 §5", "LO1",
                 code_before="""
                 sizes = pd.read_csv(DATA_DIR / "genome_stats" / "genome_sizes.tsv", sep="\\t")
                 yeast = sizes[sizes["organism"].str.contains("Saccharomyces")]
                 yeast[["organism", "genome_bp", "protein_coding_genes"]]
                 """,
                 student_line='answer = None   # replace None with your calculation\ncheck("q9", round(answer) if answer is not None else "")',
                 key_line='answer = yeast["protein_coding_genes"].iloc[0] / (yeast["genome_bp"].iloc[0] / 1e6)\ncheck("q9", round(answer))'),
        Question("q10", "C", """
                 Compute the GC content (%) of the whole phage lambda genome (`genomes/lambda_NC_001416.fasta`). Round to one decimal place.
                 """, lam_gc, "U01_C2 §3", "LO1",
                 code_before="""
                 seq = str(SeqIO.read(DATA_DIR / "genomes" / "lambda_NC_001416.fasta", "fasta").seq).upper()
                 print(len(seq), "bp")
                 """,
                 student_line='gc = None   # replace None with your calculation (a percentage)\ncheck("q10", round(gc, 1) if gc is not None else "")',
                 key_line='gc = 100 * (seq.count("G") + seq.count("C")) / len(seq)\ncheck("q10", round(gc, 1))'),
    ]
    return build_quiz("U01_Q", "Genome Organization", 1, 15, "Lectures L01–L07, Practicals S01–S02",
                      "U01_C1, U01_C2, U01_C3, U01_P", intro, qs)


def generate():
    paths = []
    for nb, name in [(c1(), "U01_C1_Genome_Size_and_Gene_Density.ipynb"),
                     (c2(), "U01_C2_GC_Content_Skew_and_Repeats.ipynb"),
                     (c3(), "U01_C3_Exons_Introns_and_Coding_Fraction.ipynb")]:
        save(nb, UNIT_DIR / name)
        paths.append(UNIT_DIR / name)
    stu, sol = practice()
    save(stu, UNIT_DIR / "U01_P_Genome_Organization.ipynb")
    save(sol, SOL / "U01_P_Genome_Organization_Solutions.ipynb")
    stu_q, key = quiz()
    save(stu_q, UNIT_DIR / "U01_Q_Genome_Organization.ipynb")
    save(key, SOL / "U01_Q_Genome_Organization_Key.ipynb")
    paths += [UNIT_DIR / "U01_P_Genome_Organization.ipynb", SOL / "U01_P_Genome_Organization_Solutions.ipynb",
              UNIT_DIR / "U01_Q_Genome_Organization.ipynb", SOL / "U01_Q_Genome_Organization_Key.ipynb"]
    return paths
