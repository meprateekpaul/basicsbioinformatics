#!/usr/bin/env python3
"""
build_data.py - rebuild every file in data/ for CBBI-507 (Computational Analysis of Biomolecules).

Two stages:

    python build_data.py fetch            # download sequences, alignments, structures, genome regions
    python build_data.py blast            # BLASTP at NCBI (URL API) for two queries
    python build_data.py tools --bin DIR  # run FASTA36, EMBOSS, Clustal, MUSCLE, HMMER,
                                          # PhyML, Infernal and ViennaRNA found in DIR (writes data/expected/)

`fetch` needs only Biopython and the network. `tools` needs the command-line programs listed in
data/README.md (we installed them from bioconda into a scratch conda environment). Re-running either stage
overwrites the files it owns. Versions and dates of the copies in the repository are in data/README.md.

NCBI asks every E-utilities client for an e-mail address. Set NCBI_EMAIL in the environment; the
placeholder below is used otherwise.
"""

import argparse
import gzip
import io
import itertools
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent
SEQ = DATA / "sequences"
ALN = DATA / "alignments"
GEN = DATA / "genomic"
STR = DATA / "structures"
EXP = DATA / "expected"
for d in (SEQ, ALN, GEN, STR, EXP):
    d.mkdir(exist_ok=True)

EMAIL = os.environ.get("NCBI_EMAIL", "course.builder@example.org")

# ----------------------------------------------------------------------------------------------
# Accessions
# ----------------------------------------------------------------------------------------------

# The six globins used throughout Durbin et al. (1998), chapters 2, 5 and 6.
DURBIN_GLOBINS = ["P69905", "P68871", "P02185", "P02208", "P02240", "P02216"]
# HBA_HUMAN HBB_HUMAN MYG_PHYMC GLB5_PETMA LGB2_LUPLU GLB1_GLYDI

# Human globin family for the MSA practical.
HUMAN_GLOBINS = ["P69905", "P68871", "P02042", "P69891", "P02100", "P02008", "P02144", "Q9NPG2", "Q8WWM9"]
# HBA HBB HBD HBG1 HBE1 HBZ MB NGB CYGB

# Unrelated proteins of similar length: negative controls for searches and profile HMMs.
CONTROLS = ["P99999", "P61626", "P01308", "P0DP23", "P10599", "P61823", "P42212", "P00698"]
# CYC_HUMAN LYSC_HUMAN INS_HUMAN CALM1_HUMAN THIO_HUMAN RNAS1_BOVIN GFP_AEQVI LYSC_CHICK

# Mitochondrial cytochrome c across eukaryotes (the Fitch & Margoliash 1967 tree-of-life protein).
CYTC = ["P99999", "P00002", "P00004", "P62894", "P00011", "P00008", "P62897", "P67881", "P68518",
        "P00025", "P84029", "P00038", "P00044", "P00046", "P00048", "P00068", "P29380", "Q869N1",
        "P00076"]

CYCS_MRNA = "NM_018947"      # human CYCS mRNA (RefSeq)

UCSC_REGIONS = {
    # name: (chrom, start, end) on hg38, 0-based half-open as the UCSC API uses
    "hoxa_cluster": ("chr7", 27090000, 27250000),   # CpG-island rich
    "hbb_locus": ("chr11", 5225000, 5300000),       # beta-globin locus, no annotated CpG island
}


def get(url, binary=False, tries=3):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cbbi507-course-builder/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            return data if binary else data.decode()
        except Exception as e:  # network hiccup: wait and retry
            last = e
            time.sleep(3 * (k + 1))
    raise RuntimeError(f"failed: {url}: {last}")


def uniprot_fasta(accs, out, sort=False):
    """Fetch reviewed UniProtKB entries in FASTA, keep the requested order, write `out`."""
    recs = {}
    for a in accs:
        txt = get(f"https://rest.uniprot.org/uniprotkb/{a}.fasta")
        head, *body = txt.strip().splitlines()
        recs[a] = (head, "".join(body))
    with open(out, "w") as fh:
        for a in accs:
            head, seq = recs[a]
            fh.write(head + "\n")
            for i in range(0, len(seq), 60):
                fh.write(seq[i:i + 60] + "\n")
    print(f"  wrote {out.name}: {len(accs)} sequences")
    return recs


def fetch():
    print("UniProtKB sequences")
    uniprot_fasta(DURBIN_GLOBINS, SEQ / "globins_durbin6.fasta")
    uniprot_fasta(HUMAN_GLOBINS, SEQ / "globins_human.fasta")
    uniprot_fasta(CONTROLS, SEQ / "nonglobin_controls.fasta")
    recs = uniprot_fasta(CYTC, SEQ / "cytc_orthologues_raw.fasta")

    # Identical sequences make tree methods tie; keep the first of each identical group.
    seen, keep, dropped = {}, [], []
    for a in CYTC:
        head, seq = recs[a]
        if seq in seen:
            dropped.append((a, seen[seq]))
            continue
        seen[seq] = a
        keep.append(a)
    with open(SEQ / "cytc_orthologues.fasta", "w") as fh:
        for a in keep:
            head, seq = recs[a]
            m = re.search(r"\|(\w+)\|(\w+) .*?OS=(.+?) OX=", head)
            short = m.group(2)
            fh.write(f">{short} {a} {m.group(3)}\n{seq}\n")
    (SEQ / "cytc_orthologues_raw.fasta").unlink()
    print(f"  cytc_orthologues.fasta: kept {len(keep)}, dropped identical {dropped}")

    print("UniProtKB flat files (formats practical)")
    for a in ["P69905"]:
        (SEQ / f"{a}_hba_human.txt").write_text(get(f"https://rest.uniprot.org/uniprotkb/{a}.txt"))

    print("NCBI nucleotide (CYCS mRNA)")
    gb = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id="
             f"{CYCS_MRNA}&rettype=gb&retmode=text&tool=cbbi507_builder&email={EMAIL}")
    (SEQ / "cycs_human_mrna.gb").write_text(gb)
    fa = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id="
             f"{CYCS_MRNA}&rettype=fasta&retmode=text&tool=cbbi507_builder&email={EMAIL}")
    (SEQ / "cycs_human_mrna.fasta").write_text(fa)

    print("NCBI PubMed (saved search responses for the Entrez practical fallback)")
    queries = {
        "needleman_wunsch": "Needleman SB[au] AND 1970[dp] AND similarities[ti]",
        "smith_waterman": "Smith TF[au] AND Waterman MS[au] AND 1981[dp]",
        "gotoh_1982": "Gotoh O[au] AND 1982[dp] AND improved[ti]",
        "blast_1990": "Altschul SF[au] AND 1990[dp] AND basic local alignment[ti]",
        "neighbor_joining": "Saitou N[au] AND Nei M[au] AND 1987[dp]",
        "phyml_2010": "Guindon S[au] AND 2010[dp] AND PhyML 3.0[ti]",
        "viennarna_2011": "Lorenz R[au] AND 2011[dp] AND ViennaRNA[ti]",
        "fitch_margoliash_1967": "Fitch WM[au] AND Margoliash E[au] AND 1967[dp]",
    }
    out = {}
    for k, q in queries.items():
        url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term="
               + urllib.parse.quote(q) + f"&tool=cbbi507_builder&email={EMAIL}")
        r = json.loads(get(url))["esearchresult"]
        out[k] = {"query": q, "count": int(r["count"]), "ids": r["idlist"]}
        time.sleep(0.4)
    ids = sorted({i for v in out.values() for i in v["ids"]})
    summ = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="
                          + ",".join(ids) + f"&tool=cbbi507_builder&email={EMAIL}"))["result"]
    for v in out.values():
        v["titles"] = {i: {"title": summ[i]["title"], "source": summ[i]["source"], "pubdate": summ[i]["pubdate"]}
                       for i in v["ids"] if i in summ}
    (EXP / "entrez_algorithm_papers.json").write_text(json.dumps(out, indent=1))

    print("Pfam PF00042 (Globin) seed alignment from InterPro")
    raw = get("https://www.ebi.ac.uk/interpro/api/entry/pfam/PF00042/?annotation=alignment:seed", binary=True)
    txt = gzip.decompress(raw).decode() if raw[:2] == b"\x1f\x8b" else raw.decode()
    (ALN / "pf00042_globin_seed.sto").write_text(txt)

    print("Rfam RF00005 (tRNA) seed alignment")
    (ALN / "rf00005_trna_seed.sto").write_text(get("https://rfam.org/family/RF00005/alignment/stockholm"))

    print("PDB 1EHZ (yeast tRNA-Phe)")
    (STR / "1ehz.pdb").write_text(get("https://files.rcsb.org/download/1EHZ.pdb"))
    fa = get("https://www.rcsb.org/fasta/entry/1EHZ")
    seq = "".join(fa.strip().splitlines()[1:])
    (SEQ / "trna_phe_yeast.fasta").write_text(">tRNA-Phe_yeast PDB:1EHZ chain A, Saccharomyces cerevisiae\n" + seq + "\n")
    derive_trna_pairs(seq)

    print("UCSC hg38 regions and CpG islands")
    for name, (chrom, s, e) in UCSC_REGIONS.items():
        js = json.loads(get(f"https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom={chrom};start={s};end={e}"))
        dna = js["dna"].upper()
        with open(GEN / f"{name}_hg38.fasta", "w") as fh:
            fh.write(f">{name} hg38 {chrom}:{s + 1}-{e}\n")
            for i in range(0, len(dna), 80):
                fh.write(dna[i:i + 80] + "\n")
        tr = json.loads(get(f"https://api.genome.ucsc.edu/getData/track?genome=hg38;track=cpgIslandExt;"
                            f"chrom={chrom};start={s};end={e}"))
        isl = tr.get("cpgIslandExt", [])
        with open(GEN / f"{name}_cpg_islands_hg38.tsv", "w") as fh:
            fh.write("chrom\tstart\tend\tlocal_start\tlocal_end\tlength\tperGc\tobsExp\n")
            for x in isl:
                ls, le = max(0, x["chromStart"] - s), min(e - s, x["chromEnd"] - s)
                fh.write(f"{chrom}\t{x['chromStart']}\t{x['chromEnd']}\t{ls}\t{le}\t{x['length']}\t{x['perGc']}\t{x['obsExp']}\n")
        print(f"  {name}: {len(dna)} bp, {len(isl)} CpG islands")


# ----------------------------------------------------------------------------------------------
# tRNA-Phe reference secondary structure from the 1EHZ coordinates
# ----------------------------------------------------------------------------------------------

def derive_trna_pairs(seq):
    """Find base pairs in 1EHZ by hydrogen-bond geometry and keep the nested (cloverleaf) set.

    Watson-Crick: purine N1 to pyrimidine N3 < 3.3 A. G.U wobble: G O6-U N3 and G N1-U O2 both < 3.3 A.
    Pairs that cross the cloverleaf (tertiary pairs such as G19-C56) are reported but not kept.
    """
    from Bio.PDB import PDBParser
    s = PDBParser(QUIET=True).get_structure("t", str(STR / "1ehz.pdb"))
    res = {r.id[1]: r for r in s[0]["A"] if 1 <= r.id[1] <= len(seq)}
    found = []
    for i, j in itertools.combinations(range(1, len(seq) + 1), 2):
        if j - i < 4:
            continue
        a, b = seq[i - 1], seq[j - 1]
        ri, rj = res[i], res[j]
        kind, dist = None, None
        pur = "AG"
        if {a, b} in ({"G", "C"}, {"A", "U"}):
            p, q = (ri, rj) if a in pur else (rj, ri)
            if "N1" in p and "N3" in q:
                d = float(p["N1"] - q["N3"])
                if d < 3.3:
                    kind, dist = "WC", d
        elif {a, b} == {"G", "U"}:
            g, u = (ri, rj) if a == "G" else (rj, ri)
            if all(x in g for x in ("O6", "N1")) and all(x in u for x in ("N3", "O2")):
                d1, d2 = float(g["O6"] - u["N3"]), float(g["N1"] - u["O2"])
                if d1 < 3.3 and d2 < 3.3:
                    kind, dist = "GU", max(d1, d2)
        if kind:
            found.append((i, j, a + b, kind, round(dist, 2)))

    def crosses(p, q):
        (i, j), (k, l) = p[:2], q[:2]
        return i < k < j < l or k < i < l < j

    kept = list(found)
    while True:
        counts = [sum(crosses(p, q) for q in kept) for p in kept]
        if not counts or max(counts) == 0:
            break
        kept.pop(counts.index(max(counts)))
    tertiary = [p for p in found if p not in kept]

    # A31-Psi39 closes the anticodon stem in the standard cloverleaf and in Rfam RF00005 SS_cons,
    # but in 1EHZ it has only one N1-O2 contact (3.18 A), so the geometric rule misses it. Add it, flagged.
    extra = []
    if seq[30] == "A" and seq[38] == "U" and not any(p[:2] == (31, 39) for p in kept):
        d = float(res[31]["N1"] - res[39]["O2"])
        extra.append((31, 39, "AU", "cloverleaf (distorted in 1EHZ)", round(d, 2)))
    pairs = sorted(kept + extra)
    db = ["."] * len(seq)
    for i, j, *_ in pairs:
        db[i - 1], db[j - 1] = "(", ")"
    with open(STR / "trna_phe_1ehz_basepairs.tsv", "w") as fh:
        fh.write("i\tj\tbases\ttype\tdistance_A\tstatus\n")
        for p in sorted(pairs):
            fh.write("\t".join(map(str, p)) + "\tsecondary\n")
        for p in tertiary:
            fh.write("\t".join(map(str, p)) + "\ttertiary (crosses cloverleaf)\n")
    (STR / "trna_phe_reference.dbn").write_text(
        ">tRNA-Phe_yeast 1EHZ cloverleaf (derived by build_data.py)\n" + seq + "\n" + "".join(db) + "\n")
    print(f"  tRNA-Phe: {len(pairs)} cloverleaf pairs, {len(tertiary)} tertiary pairs")


def derive_rna_params(parfile):
    """Copy the parts of ViennaRNA's Turner 2004 parameter file that the simplified folding notebook uses:
    stacking free energies, and hairpin / bulge / interior loop initiation by length, multiloop terms.
    Energies are converted from dcal/mol to kcal/mol. Stack keys are 'outer|inner' with both pairs written
    5'->3' from the outer pair's 5' base, e.g. 'CG|GC' = 5'-CG-3'/3'-GC-5'."""
    lines = Path(parfile).read_text().splitlines()

    def section(name):
        k = lines.index("# " + name) + 1
        vals = []
        while k < len(lines) and not lines[k].startswith("#"):
            ln = lines[k].split("/*")[0].strip()
            if ln:
                vals.append(ln.split())
            k += 1
        return vals
    order = ["CG", "GC", "GU", "UG", "AU", "UA"]
    rows = [r for r in section("stack")]
    stack = {}
    for a, outer in enumerate(order):
        for b, inner_rev in enumerate(order):
            inner = inner_rev[1] + inner_rev[0]        # table is indexed by the reversed inner pair (q, p)
            stack[f"{outer}|{inner}"] = int(rows[a][b]) / 100
    def flat(name):
        return [None if v == "INF" else int(v) / 100 for r in section(name) for v in r]
    ml = [int(v) for v in section("ML_params")[0]]
    out = {
        "source": "ViennaRNA 2.8.0 rna_turner2004.par (Turner 2004 / Mathews et al. 2004 nearest-neighbour model)",
        "units": "kcal/mol at 37 C",
        "stack": stack,
        "hairpin": flat("hairpin"),
        "bulge": flat("bulge"),
        "interior": flat("internal"),
        "multiloop": {"closing": ml[2] / 100, "per_branch": ml[4] / 100, "per_unpaired": ml[0] / 100},
        "note": "Index = loop length (0..30). None = not allowed. Dangles, terminal mismatches, special "
                "hairpins, int11/int21/int22 tables and AU/GU closure penalties are deliberately left out.",
    }
    (STR / "turner2004_simplified.json").write_text(json.dumps(out, indent=1))
    print("  wrote turner2004_simplified.json")


# ----------------------------------------------------------------------------------------------
# Tool runs
# ----------------------------------------------------------------------------------------------

BIN = None


def run(cmd, out=None, cwd=None):
    """Run a tool from data/ with relative paths, so no local absolute path ends up in a saved output.

    Path arguments are rewritten relative to the working directory (data/ by default); the program
    itself is called by name with the tool directory first on PATH.
    """
    cwd = Path(cwd or DATA)
    args = []
    for k, c in enumerate(cmd):
        if isinstance(c, Path):
            args.append(c.name if k == 0 else os.path.relpath(c, cwd))
        else:
            s = str(c)
            if "=" in s and s.startswith("-") and os.sep in s:      # clustalw2 -INFILE=/abs/path
                key, val = s.split("=", 1)
                s = key + "=" + os.path.relpath(val, cwd)
            args.append(s)
    print("  $", " ".join(args))
    env = dict(os.environ, PATH=str(BIN) + os.pathsep + os.environ.get("PATH", ""))
    r = subprocess.run(args, capture_output=True, text=True, cwd=cwd, env=env)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:])
        raise SystemExit(f"command failed: {cmd[0]}")
    if out:
        Path(out).write_text(r.stdout)
    return r.stdout


def read_fasta(path):
    recs, name = {}, None
    for line in Path(path).read_text().splitlines():
        if line.startswith(">"):
            name = line[1:].split()[0]
            recs[name] = []
        elif name:
            recs[name].append(line.strip())
    return {k: "".join(v) for k, v in recs.items()}


def tools(bindir):
    global BIN
    b = BIN = Path(bindir).resolve()
    tmp = EXP / "_tmp"
    tmp.mkdir(exist_ok=True)

    # A small search library: every sequence of the Pfam globin seed (gaps removed), the human
    # globins and the controls. Used for FASTA/SSEARCH/HMMER so the runs are reproducible offline.
    from Bio import AlignIO
    seed = AlignIO.read(ALN / "pf00042_globin_seed.sto", "stockholm")
    lib = {}
    for r in seed:
        lib["seed|" + r.id] = str(r.seq).replace("-", "").replace(".", "").upper()
    for f in ("globins_human.fasta", "nonglobin_controls.fasta"):
        for k, v in read_fasta(SEQ / f).items():
            lib[k] = v
    with open(SEQ / "course_search_library.fasta", "w") as fh:
        for k, v in lib.items():
            fh.write(f">{k}\n{v}\n")
    durbin = read_fasta(SEQ / "globins_durbin6.fasta")
    names = list(durbin)
    hba, lgb2 = names[0], names[4]
    (tmp / "hba.fa").write_text(f">{hba}\n{durbin[hba]}\n")
    (tmp / "hbb.fa").write_text(f">{names[1]}\n{durbin[names[1]]}\n")
    (tmp / "lgb2.fa").write_text(f">{lgb2}\n{durbin[lgb2]}\n")

    print("EMBOSS needle / water")
    for a, bq in (("hba", "hbb"), ("hba", "lgb2")):
        run([b / "needle", tmp / f"{a}.fa", tmp / f"{bq}.fa", "-gapopen", "10", "-gapextend", "0.5",
             "-outfile", EXP / f"needle_{a}_{bq}.txt"])
        run([b / "water", tmp / f"{a}.fa", tmp / f"{bq}.fa", "-gapopen", "10", "-gapextend", "0.5",
             "-outfile", EXP / f"water_{a}_{bq}.txt"])

    print("EMBOSS getorf on CYCS mRNA")
    run([b / "getorf", SEQ / "cycs_human_mrna.fasta", "-minsize", "150", "-find", "1",
         "-outseq", EXP / "getorf_cycs_mrna_min150.fasta"])

    print("FASTA36 and SSEARCH36 (local library)")
    run([b / "fasta36", "-q", "-E", "10", "-m", "8C", tmp / "lgb2.fa", SEQ / "course_search_library.fasta"],
        out=EXP / "fasta36_lgb2_vs_course_library.m8")
    run([b / "fasta36", "-q", "-E", "10", tmp / "lgb2.fa", SEQ / "course_search_library.fasta"],
        out=EXP / "fasta36_lgb2_vs_course_library.txt")
    run([b / "ssearch36", "-q", "-E", "10", "-m", "8C", tmp / "lgb2.fa", SEQ / "course_search_library.fasta"],
        out=EXP / "ssearch36_lgb2_vs_course_library.m8")
    # Pairwise significance by shuffling (the old PRSS program is now ssearch36 -k).
    run([b / "ssearch36", "-q", "-k", "1000", "-d", "1", tmp / "hba.fa", tmp / "lgb2.fa"],
        out=EXP / "ssearch36_shuffle_hba_lgb2.txt")

    print("Clustal Omega / MUSCLE / ClustalW2 on the human globins")
    run([b / "clustalo", "-i", SEQ / "globins_human.fasta", "--outfmt=clu", "--force",
         "-o", EXP / "clustalo_human_globins.aln", "--guidetree-out", EXP / "clustalo_human_globins.dnd"])
    run([b / "muscle", "-align", SEQ / "globins_human.fasta", "-output", EXP / "muscle_human_globins.afa"])
    run([b / "clustalw2", f"-INFILE={SEQ / 'globins_human.fasta'}", f"-OUTFILE={EXP / 'clustalw2_human_globins.aln'}",
         "-OUTPUT=CLUSTAL", f"-NEWTREE={EXP / 'clustalw2_human_globins.dnd'}", "-ALIGN"])

    print("HMMER: profile HMM from the Pfam seed, search the course library")
    run([b / "esl-reformat", "--informat", "stockholm", "stockholm", ALN / "pf00042_globin_seed.sto"],
        out=tmp / "seed.sto")
    run([b / "hmmbuild", "--seed", "42", EXP / "globin_pf00042_seed.hmm", tmp / "seed.sto"],
        out=EXP / "hmmbuild_globin.log")
    run([b / "hmmsearch", "--seed", "42", "--tblout", EXP / "hmmsearch_globin_vs_course_library.tbl",
         EXP / "globin_pf00042_seed.hmm", SEQ / "course_search_library.fasta"], out=tmp / "hmmsearch.out")
    run([b / "hmmsearch", "--seed", "42", "--tblout", EXP / "hmmsearch_globin_vs_durbin6.tbl",
         EXP / "globin_pf00042_seed.hmm", SEQ / "globins_durbin6.fasta"], out=tmp / "hmmsearch2.out")
    for tbl in ("hmmsearch_globin_vs_course_library.tbl", "hmmsearch_globin_vs_durbin6.tbl"):
        text = (EXP / tbl).read_text()      # hmmsearch writes the absolute working directory: remove it
        (EXP / tbl).write_text(re.sub(r"(# Current dir:\s+).*", r"\1<course folder>/data  (absolute path removed)", text))

    print("Cytochrome c: Clustal Omega alignment + PhyML (LG, 100 bootstraps)")
    run([b / "clustalo", "-i", SEQ / "cytc_orthologues.fasta", "--outfmt=fa", "--force",
         "-o", ALN / "cytc_orthologues_clustalo.afa"])
    cyt = read_fasta(ALN / "cytc_orthologues_clustalo.afa")
    with open(EXP / "cytc_orthologues.phy", "w") as fh:
        fh.write(f" {len(cyt)} {len(next(iter(cyt.values())))}\n")
        for k, v in cyt.items():
            fh.write(f"{k:<12s} {v}\n")
    run([b / "phyml", "-i", EXP / "cytc_orthologues.phy", "-d", "aa", "-m", "LG", "-b", "100",
         "--r_seed", "2026", "--no_memory_check", "-o", "tlr"])
    for suff in ("_phyml_tree.txt", "_phyml_stats.txt", "_phyml_boot_trees.txt"):
        p = EXP / ("cytc_orthologues.phy" + suff)
        if p.exists():
            p.rename(EXP / ("cytc_phyml" + suff.replace("_phyml", "")))
    for p in EXP.glob("cytc_orthologues.phy_phyml*"):
        p.unlink()

    print("ViennaRNA parameters (Turner 2004) for the simplified folding notebook")
    derive_rna_params(b.parent / "share" / "ViennaRNA" / "rna_turner2004.par")

    print("ViennaRNA RNAfold on tRNA-Phe")
    run([b / "RNAfold", "-p", "--MEA", "--noPS", "-i", SEQ / "trna_phe_yeast.fasta"],
        out=EXP / "rnafold_trna_phe.txt", cwd=tmp)
    for p in tmp.glob("*_dp.ps"):
        p.unlink()

    print("Infernal: align tRNA-Phe to the Rfam tRNA covariance model")
    cm = tmp / "RF00005.cm"
    cm.write_text(get("https://rfam.org/family/RF00005/cm"))
    run([b / "cmalign", "--outformat", "Stockholm", cm, SEQ / "trna_phe_yeast.fasta"],
        out=EXP / "cmalign_trna_phe_rf00005.sto")

    for p in tmp.iterdir():
        p.unlink()
    tmp.rmdir()


def blast():
    """BLASTP of HBA_HUMAN and LGB2_LUPLU against Swiss-Prot through the NCBI BLAST URL API (Biopython qblast).
    Saves the XML report and a tab-separated hit table for each query."""
    from Bio.Blast import NCBIWWW, NCBIXML
    NCBIWWW.email = EMAIL
    durbin = read_fasta(SEQ / "globins_durbin6.fasta")
    names = list(durbin)
    for tag, name in (("hba_human", names[0]), ("lgb2_luplu", names[4])):
        if (EXP / f"blastp_{tag}_swissprot.xml").exists():
            print(f"  {tag}: report already present, skipped (delete it to rerun)")
            continue
        print(f"  qblast blastp {name} vs swissprot")
        h = NCBIWWW.qblast("blastp", "swissprot", durbin[name], expect=10, hitlist_size=100,
                           matrix_name="BLOSUM62", gapcosts="11 1")
        xml = h.read()
        (EXP / f"blastp_{tag}_swissprot.xml").write_text(xml)
        rec = NCBIXML.read(io.StringIO(xml))
        with open(EXP / f"blastp_{tag}_swissprot.tsv", "w") as fh:
            fh.write(f"# {rec.application} {rec.version}; database {rec.database}; "
                     f"{rec.database_sequences} sequences; query {name}\n")
            fh.write("accession\ttitle\tidentity_pct\talign_len\tq_start\tq_end\ts_start\ts_end\t"
                     "bits\traw_score\tevalue\n")
            for al in rec.alignments:
                hsp = al.hsps[0]
                title = al.hit_def.split(">")[0][:90]
                fh.write(f"{al.accession}\t{title}\t{100 * hsp.identities / hsp.align_length:.1f}\t"
                         f"{hsp.align_length}\t{hsp.query_start}\t{hsp.query_end}\t{hsp.sbjct_start}\t"
                         f"{hsp.sbjct_end}\t{hsp.bits:.1f}\t{hsp.score:.0f}\t{hsp.expect:.2g}\n")
        time.sleep(15)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["fetch", "tools", "blast", "all"])
    ap.add_argument("--bin", help="directory holding the command-line tools")
    a = ap.parse_args()
    if a.stage in ("fetch", "all"):
        fetch()
    if a.stage in ("tools", "all"):
        if not a.bin:
            sys.exit("--bin is required for the tools stage")
        tools(a.bin)
    if a.stage in ("blast", "all"):
        blast()
