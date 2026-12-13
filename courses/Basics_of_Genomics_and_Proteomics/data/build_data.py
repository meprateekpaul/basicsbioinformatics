#!/usr/bin/env python3
"""
build_data.py - rebuild every file in data/ for Basics of Genomics & Proteomics (CBBI-504).

The script has four stages. Each stage can be run on its own.

  fetch    download the raw records (NCBI Entrez/Datasets, UniProt, GEO, GO, KEGG)
           into a work directory outside the repository
  derive   write the compact tables and sequences that ship in data/
  tools    run GLIMMER3, Prodigal, BLAST+, EMBOSS and limma and save their output
           in data/expected/ (each tool must be on PATH; a missing tool is skipped
           and the previously saved file is kept)
  synth    write the synthetic peptide-mass-fingerprint peak lists (clearly labelled)

Usage (from the course folder):
    python data/build_data.py                    # all stages
    python data/build_data.py --stage derive     # one stage
    python data/build_data.py --workdir /tmp/bgp_work

Full genomes and proteomes stay in the work directory; only derived tables are
copied into data/. Nothing personal is sent to NCBI: the Entrez e-mail is a placeholder.
"""

import argparse
import gzip
import io
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1]
DATA = COURSE / "data"
EXPECTED = DATA / "expected"
EMAIL = "course.builder@example.org"   # placeholder, not a real person
TODAY = date.today().isoformat()

# ---------------------------------------------------------------------------
# What to download
# ---------------------------------------------------------------------------
NUCCORE = {
    # key: (accession, description)
    "lambda": ("NC_001416.1", "Enterobacteria phage lambda, complete genome"),
    "k12": ("NC_000913.3", "Escherichia coli K-12 MG1655 chromosome"),
    "o157": ("NC_002695.2", "Escherichia coli O157:H7 Sakai chromosome"),
    "po157": ("NC_002128.1", "E. coli O157:H7 Sakai plasmid pO157"),
    "mgen": ("NC_000908.2", "Mycoplasmoides genitalium G37"),
    "mpneu": ("NC_000912.1", "Mycoplasmoides pneumoniae M129"),
    "rprow": ("NC_000963.1", "Rickettsia prowazekii Madrid E"),
    "mlep": ("NC_002677.1", "Mycobacterium leprae TN"),
    "buch": ("NC_002528.1", "Buchnera aphidicola APS"),
    "hbb": ("NG_059281.1", "Homo sapiens HBB RefSeqGene"),
    "tp53": ("NG_017013.2", "Homo sapiens TP53 RefSeqGene"),
}

# Genome size / gene count table: NCBI Datasets assembly reports (reference genomes)
ASSEMBLIES = [
    ("GCF_040556925.1", "Mycoplasmoides genitalium", "Bacteria"),
    ("GCF_000005845.2", "Escherichia coli K-12 MG1655", "Bacteria"),
    ("GCF_000009045.1", "Bacillus subtilis 168", "Bacteria"),
    ("GCF_000146045.2", "Saccharomyces cerevisiae S288C", "Fungi"),
    ("GCF_000002765.6", "Plasmodium falciparum 3D7", "Protists"),
    ("GCF_000002985.6", "Caenorhabditis elegans", "Animals"),
    ("GCF_000001215.4", "Drosophila melanogaster", "Animals"),
    ("GCF_000001735.4", "Arabidopsis thaliana", "Plants"),
    ("GCF_034140825.1", "Oryza sativa Japonica", "Plants"),
    ("GCF_902167145.1", "Zea mays", "Plants"),
    ("GCF_018294505.1", "Triticum aestivum", "Plants"),
    ("GCF_052040795.2", "Danio rerio", "Animals"),
    ("GCF_017654675.1", "Xenopus laevis", "Animals"),
    ("GCF_040938575.1", "Ambystoma mexicanum", "Animals"),
    ("GCF_000001635.27", "Mus musculus", "Animals"),
    ("GCF_000001405.40", "Homo sapiens", "Animals"),
]

TAXA = {"GCF_040556925.1": 2097, "GCF_000005845.2": 511145, "GCF_000009045.1": 224308,
        "GCF_000146045.2": 559292, "GCF_000002765.6": 36329, "GCF_000002985.6": 6239,
        "GCF_000001215.4": 7227, "GCF_000001735.4": 3702, "GCF_034140825.1": 39947,
        "GCF_902167145.1": 4577, "GCF_018294505.1": 4565, "GCF_052040795.2": 7955,
        "GCF_017654675.1": 8355, "GCF_040938575.1": 8296, "GCF_000001635.27": 10090,
        "GCF_000001405.40": 9606}

UNIPROT_QUERIES = {
    # Swiss-Prot subset used as the BLAST database in S06 (no E. coli entries on purpose)
    "sp_salmonella_lt2": "(organism_id:99287) AND (reviewed:true)",
    "sp_bsubtilis_168": "(organism_id:224308) AND (reviewed:true)",
}

GEO_GDS = {
    "GDS5163": "GSE56133",   # Hpx- (ahpCF katG katE) vs wild type, oxidative stress
    "GDS2427": "GSE4724",    # arginine regulon: argR mutant vs wild type
}

URLS = {
    "ecocyc_gaf": "https://current.geneontology.org/annotations/ecocyc.gaf.gz",
    "go_obo": "https://purl.obolibrary.org/obo/go/go-basic.obo",
    "kegg_link_eco": "https://rest.kegg.jp/link/pathway/eco",
    "kegg_list_eco": "https://rest.kegg.jp/list/pathway/eco",
}

# Regions used by the course (1-based, inclusive, on the + strand of the record)
K12_PIPELINE_REGION = (1, 15000)          # S03-S08 running gene set (thr operon ... dnaJ)
LEE_CONTIG = ("o157", 4_640_001, 4_660_000)  # U03_P1 contig, adjusted in derive() to the LEE

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def log(msg):
    print(f"[build_data] {msg}", flush=True)


def http_get(url, binary=False, retries=2):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"} if "api.ncbi" in url else {"User-Agent": "Mozilla/5.0 (compatible; cbbi504-course-builder)"})
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            return data if binary else data.decode("utf-8")
        except Exception as e:  # pragma: no cover - network
            log(f"  retry {attempt + 1} for {url}: {e}")
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"could not download {url}")


def efetch_gb(acc):
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore"
           f"&id={acc}&rettype=gbwithparts&retmode=text&email={EMAIL}&tool=cbbi504_builder")
    return http_get(url)


def run(cmd, **kw):
    log("  $ " + " ".join(str(c) for c in cmd))
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True, **kw)


def tool_version(cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True)
        out = (p.stdout + p.stderr).strip().splitlines()
        return out[0] if out else "unknown"
    except FileNotFoundError:
        return None


def write_tsv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as fh:
        fh.write("\t".join(header) + "\n")
        for r in rows:
            fh.write("\t".join("" if v is None else str(v) for v in r) + "\n")


RUNLOG = []


def record_run(tool, version, command, output):
    RUNLOG.append({"tool": tool, "version": version, "command": command,
                   "output": output, "date": TODAY})


def save_runlog():
    path = EXPECTED / "tool_runs.tsv"
    old = []
    if path.exists():
        lines = path.read_text().splitlines()[1:]
        keep_outputs = {r["output"] for r in RUNLOG}
        old = [l for l in lines if l.split("\t")[3] not in keep_outputs]
    with open(path, "w") as fh:
        fh.write("tool\tversion\tcommand\toutput\tdate\n")
        for l in old:
            fh.write(l + "\n")
        for r in RUNLOG:
            fh.write(f"{r['tool']}\t{r['version']}\t{r['command']}\t{r['output']}\t{r['date']}\n")

# ---------------------------------------------------------------------------
# Stage 1: fetch
# ---------------------------------------------------------------------------

def fetch(work):
    raw = work / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    for key, (acc, _) in NUCCORE.items():
        out = raw / f"{acc}.gb"
        if out.exists() and out.stat().st_size > 1000:
            continue
        log(f"efetch {acc}")
        out.write_text(efetch_gb(acc))
        time.sleep(0.4)
    rep_path = raw / "assembly_reports.json"
    reports = json.loads(rep_path.read_text()) if rep_path.exists() else {}
    for acc, _, _ in ASSEMBLIES:
        if acc in reports and reports[acc].get("reports"):
            continue
        url = f"https://api.ncbi.nlm.nih.gov/datasets/v2/genome/accession/{acc}/dataset_report"
        try:
            reports[acc] = json.loads(http_get(url))
        except RuntimeError:
            # the accession endpoint sometimes returns HTTP 500; the taxon endpoint usually works
            taxid = TAXA.get(acc)
            url2 = (f"https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/{taxid}/dataset_report"
                    "?filters.reference_only=true")
            try:
                rep = json.loads(http_get(url2))
                rep["reports"] = [r for r in rep.get("reports", []) if r["accession"] == acc]
                reports[acc] = rep
            except RuntimeError:
                log(f"  NCBI Datasets unavailable for {acc}; run the fetch stage again later")
        time.sleep(0.3)
    rep_path.write_text(json.dumps(reports))
    for name, q in UNIPROT_QUERIES.items():
        out = raw / f"{name}.fasta"
        if not out.exists():
            url = ("https://rest.uniprot.org/uniprotkb/stream?format=fasta&query="
                   + urllib.parse.quote(q))
            log(f"UniProt {name}")
            out.write_text(http_get(url))
    for gds in GEO_GDS:
        out = raw / f"{gds}.soft.gz"
        if not out.exists():
            n = gds[3:]
            folder = "GDSnnn" if len(n) <= 3 else f"GDS{n[:-3]}nnn"
            url = f"https://ftp.ncbi.nlm.nih.gov/geo/datasets/{folder}/{gds}/soft/{gds}.soft.gz"
            out.write_bytes(http_get(url, binary=True))
    for name, url in URLS.items():
        out = raw / (name + (".gz" if url.endswith(".gz") else ".txt"))
        if not out.exists():
            log(f"download {name}")
            out.write_bytes(http_get(url, binary=True))
    (raw / "FETCHED_ON.txt").write_text(TODAY + "\n")


import urllib.parse  # noqa: E402  (used in fetch)

# ---------------------------------------------------------------------------
# Stage 2: derive
# ---------------------------------------------------------------------------

def load_gb(work, key):
    from Bio import SeqIO
    acc = NUCCORE[key][0]
    return SeqIO.read(work / "raw" / f"{acc}.gb", "genbank")


def q1(f, name, default=""):
    return f.qualifiers.get(name, [default])[0]


def feature_rows(rec, types=("CDS", "tRNA", "rRNA", "ncRNA", "tmRNA", "misc_RNA")):
    """One row per gene feature. Pseudogenes are kept and flagged."""
    rows = []
    gene_pseudo = {}
    for f in rec.features:
        if f.type == "gene":
            gene_pseudo[q1(f, "locus_tag")] = ("pseudo" in f.qualifiers) or ("pseudogene" in f.qualifiers)
    for f in rec.features:
        if f.type not in types:
            continue
        lt = q1(f, "locus_tag")
        start = int(f.location.start) + 1
        end = int(f.location.end)
        strand = "+" if f.location.strand == 1 else "-"
        pseudo = ("pseudo" in f.qualifiers) or ("pseudogene" in f.qualifiers) or gene_pseudo.get(lt, False)
        rows.append([lt, q1(f, "gene"), f.type, start, end, strand, end - start + 1,
                     "yes" if pseudo else "no", q1(f, "protein_id"), q1(f, "product").replace("\t", " ")])
    return rows


FEATURE_HEADER = ["locus_tag", "gene", "type", "start", "end", "strand", "length_bp",
                  "pseudo", "protein_id", "product"]


def gc_skew_table(seq, window=10000):
    rows, cum = [], 0.0
    s = str(seq).upper()
    for i in range(0, len(s), window):
        w = s[i:i + window]
        g, c = w.count("G"), w.count("C")
        skew = (g - c) / (g + c) if g + c else 0.0
        cum += skew
        gc = 100 * (g + c) / len(w)
        rows.append([i + 1, i + len(w), round(gc, 2), round(skew, 5), round(cum, 5)])
    return rows


def proteome_fasta(rec, path, id_field="protein_id"):
    """Write CDS translations from a GenBank record (pseudogenes skipped)."""
    n = 0
    with open(path, "w") as fh:
        for f in rec.features:
            if f.type != "CDS" or "translation" not in f.qualifiers:
                continue
            pid = q1(f, id_field) or q1(f, "locus_tag")
            fh.write(f">{pid} {q1(f, 'locus_tag')} {q1(f, 'gene')} {q1(f, 'product')}\n")
            prot = q1(f, "translation")
            for i in range(0, len(prot), 60):
                fh.write(prot[i:i + 60] + "\n")
            n += 1
    return n


def write_fasta(path, records, width=70):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as fh:
        for rid, desc, seq in records:
            fh.write(f">{rid} {desc}".rstrip() + "\n")
            for i in range(0, len(seq), width):
                fh.write(seq[i:i + width] + "\n")


def derive(work):
    from Bio import SeqIO
    raw = work / "raw"
    (DATA / "genomes").mkdir(parents=True, exist_ok=True)

    # --- lambda: shipped whole -------------------------------------------------
    shutil.copy(raw / "NC_001416.1.gb", DATA / "genomes" / "lambda_NC_001416.gb")
    lam = load_gb(work, "lambda")
    write_fasta(DATA / "genomes" / "lambda_NC_001416.fasta",
                [(lam.id, lam.description, str(lam.seq))])
    po = load_gb(work, "po157")
    write_fasta(DATA / "genomes" / "po157_plasmid_NC_002128.fasta", [(po.id, po.description, str(po.seq))])

    # --- feature tables ----------------------------------------------------------
    ann = DATA / "annotation"
    for key, fname in [("lambda", "lambda_NC_001416_features.tsv"),
                       ("k12", "ecoli_k12_NC_000913_features.tsv"),
                       ("o157", "ecoli_o157_NC_002695_features.tsv"),
                       ("mgen", "mgenitalium_NC_000908_features.tsv"),
                       ("mpneu", "mpneumoniae_NC_000912_features.tsv"),
                       ("rprow", "rprowazekii_NC_000963_features.tsv"),
                       ("mlep", "mleprae_NC_002677_features.tsv"),
                       ("buch", "buchnera_NC_002528_features.tsv")]:
        rec = load_gb(work, key)
        rows = feature_rows(rec)
        write_tsv(ann / fname, FEATURE_HEADER, rows)
        log(f"{fname}: {len(rows)} features, genome {len(rec.seq)} bp")

    # genome lengths for the shipped feature tables (so notebooks need no full genome)
    lens = []
    for key in ["lambda", "k12", "o157", "po157", "mgen", "mpneu", "rprow", "mlep", "buch"]:
        rec = load_gb(work, key)
        s = str(rec.seq).upper()
        gc = 100 * (s.count("G") + s.count("C")) / len(s)
        lens.append([rec.id, NUCCORE[key][1], len(s), round(gc, 2), rec.annotations.get("topology", "")])
    write_tsv(DATA / "genome_stats" / "record_lengths.tsv",
              ["accession", "description", "length_bp", "gc_percent", "topology"], lens)

    # --- human genes (RefSeqGene) -----------------------------------------------
    hdir = DATA / "human_genes"
    hdir.mkdir(exist_ok=True)
    shutil.copy(raw / "NG_059281.1.gb", hdir / "hbb_human_NG_059281.gb")
    shutil.copy(raw / "NG_017013.2.gb", hdir / "tp53_human_NG_017013.gb")

    # --- genome size table (NCBI Datasets) ---------------------------------------
    reports = json.loads((raw / "assembly_reports.json").read_text())
    rows = []
    for acc, label, group in ASSEMBLIES:
        r = reports[acc]["reports"][0]
        st = r["assembly_stats"]
        ai = r.get("annotation_info", {})
        gc = ai.get("stats", {}).get("gene_counts", {})
        rows.append([label, group, acc, st["total_sequence_length"], st.get("gc_percent", ""),
                     gc.get("protein_coding", ""), gc.get("total", ""),
                     ai.get("name", ""), ai.get("release_date", "")])
    # phage lambda from its RefSeq record
    lam_cds = sum(1 for f in lam.features if f.type == "CDS")
    lam_gc = 100 * (str(lam.seq).count("G") + str(lam.seq).count("C")) / len(lam.seq)
    rows.insert(0, ["Escherichia phage lambda", "Viruses", "NC_001416.1", len(lam.seq),
                    round(lam_gc, 1), lam_cds, lam_cds, "RefSeq record NC_001416.1", ""])
    write_tsv(DATA / "genome_stats" / "genome_sizes.tsv",
              ["organism", "group", "accession", "genome_bp", "gc_percent", "protein_coding_genes",
               "total_genes", "annotation", "annotation_date"], rows)

    # --- E. coli GC skew (from the full genome) ----------------------------------
    k12 = load_gb(work, "k12")
    write_tsv(DATA / "genome_stats" / "ecoli_k12_gc_skew_10kb.tsv",
              ["window_start", "window_end", "gc_percent", "gc_skew", "cumulative_skew"],
              gc_skew_table(k12.seq, 10000))
    o157 = load_gb(work, "o157")
    write_tsv(DATA / "genome_stats" / "ecoli_o157_gc_skew_10kb.tsv",
              ["window_start", "window_end", "gc_percent", "gc_skew", "cumulative_skew"],
              gc_skew_table(o157.seq, 10000))

    # --- contigs -------------------------------------------------------------------
    cdir = DATA / "contigs"
    a, b = K12_PIPELINE_REGION
    write_fasta(cdir / "ecoli_k12_region_1_15000.fasta",
                [(f"{k12.id}:{a}-{b}", "Escherichia coli K-12 MG1655 chromosome, first 15 kb", str(k12.seq[a - 1:b]))])
    # LEE pathogenicity island contig of O157:H7 Sakai (centred on eae)
    eae = [f for f in o157.features if f.type == "CDS" and q1(f, "gene") == "eae"]
    centre = int(eae[0].location.start) if eae else LEE_CONTIG[1] + 10000
    s0 = centre - 10000
    s1 = s0 + 20000
    contig_seq = str(o157.seq[s0:s1])
    write_fasta(cdir / "o157_lee_contig_20kb.fasta",
                [("contig_U03_P1", f"20 kb contig, {o157.id}:{s0 + 1}-{s1}", contig_seq)])
    rows = []
    for r in feature_rows(o157, types=("CDS",)):
        if r[3] >= s0 + 1 and r[4] <= s1:
            r = r.copy()
            r[3] -= s0
            r[4] -= s0
            rows.append(r)
    write_tsv(cdir / "o157_lee_contig_refseq_cds.tsv", FEATURE_HEADER, rows)
    (cdir / "o157_lee_contig_coordinates.txt").write_text(
        f"source\t{o157.id}\nstart\t{s0 + 1}\nend\t{s1}\ncds_fully_inside\t{len(rows)}\n")

    # --- proteins --------------------------------------------------------------------
    pdir = DATA / "proteins"
    pdir.mkdir(exist_ok=True)
    # BLAST database for S06: Swiss-Prot entries of Salmonella LT2 and B. subtilis 168
    with open(pdir / "swissprot_subset_salmonella_bsubtilis.fasta", "w") as out:
        for name in UNIPROT_QUERIES:
            out.write((raw / f"{name}.fasta").read_text())
    # proteomes stay in the work directory
    prot = work / "proteomes"
    prot.mkdir(exist_ok=True)
    for key in ["k12", "o157", "mgen", "mpneu"]:
        n = proteome_fasta(load_gb(work, key), prot / f"{key}.faa")
        log(f"proteome {key}: {n} proteins")
    # 200 E. coli proteins for the virtual 2D gel + 10 landmark proteins
    cds = [f for f in k12.features if f.type == "CDS" and "translation" in f.qualifiers]
    landmarks = ["groL", "dnaK", "tufA", "ompA", "rplL", "crp", "lacZ", "gapA", "rpoB", "ompF", "rpsA", "hns"]
    by_gene = {q1(f, "gene"): f for f in cds}
    lm = [by_gene[g] for g in landmarks if g in by_gene]
    rng = random.Random(504)
    pool = [f for f in cds if q1(f, "gene") not in landmarks]
    sample = rng.sample(pool, 200)
    def prot_rec(f):
        return (q1(f, "locus_tag"), f"gene={q1(f, 'gene')} protein_id={q1(f, 'protein_id')} product={q1(f, 'product')}",
                q1(f, "translation"))
    write_fasta(pdir / "ecoli_k12_200_proteins.fasta", [prot_rec(f) for f in sample])
    write_fasta(pdir / "ecoli_k12_landmark_proteins.fasta", [prot_rec(f) for f in lm])

    # --- GO and KEGG -----------------------------------------------------------------
    godir = DATA / "function"
    godir.mkdir(exist_ok=True)
    gaf = gzip.open(raw / "ecocyc_gaf.gz", "rt").read().splitlines()
    gaf_version = [l for l in gaf if l.startswith("!") and ("date" in l.lower() or "generated" in l.lower())][:2]
    # map gene symbol -> b-number from the K-12 record
    sym2b = {}
    for f in k12.features:
        if f.type == "gene":
            sym2b[q1(f, "gene")] = q1(f, "locus_tag")
            for syn in q1(f, "gene_synonym").replace(";", " ").split():
                sym2b.setdefault(syn, q1(f, "locus_tag"))
    seen, rows, used_go = set(), [], set()
    for l in gaf:
        if l.startswith("!"):
            continue
        c = l.split("\t")
        if len(c) < 15:
            continue
        # EcoCyc writes protein symbols (PlsC); the gene symbol is the same with a lower-case first letter
        sym = c[2][:1].lower() + c[2][1:]
        qual, go, ref, ev, aspect, by = c[3], c[4], c[5].split("|")[0], c[6], c[8], c[14]
        key = (sym, qual, go, ev)
        if key in seen:
            continue
        seen.add(key)
        rows.append([sym2b.get(sym, ""), sym, qual, go, aspect, ev, ref, by])
        used_go.add(go)
    write_tsv(godir / "ecoli_k12_go_annotations.tsv",
              ["locus_tag", "gene", "qualifier", "go_id", "aspect", "evidence", "reference", "assigned_by"], rows)
    # GO term names
    names, cur = {}, {}
    for line in (raw / "go_obo.txt").read_text().splitlines():
        if line == "[Term]":
            cur = {}
        elif line.startswith("id: GO:"):
            cur["id"] = line[4:]
        elif line.startswith("name: ") and "id" in cur:
            cur["name"] = line[6:]
        elif line.startswith("namespace: ") and "id" in cur:
            names[cur["id"]] = (cur.get("name", ""), line[11:])
    obo_ver = [l for l in (raw / "go_obo.txt").read_text().splitlines()[:10] if l.startswith("data-version")]
    write_tsv(godir / "go_term_names.tsv", ["go_id", "name", "namespace"],
              [[g, *names.get(g, ("", ""))] for g in sorted(used_go)])
    (godir / "GO_SOURCE.txt").write_text(
        "ecocyc.gaf.gz from https://current.geneontology.org/annotations/\n"
        + "\n".join(gaf_version) + "\n" + "\n".join(obo_ver) + f"\nfetched {TODAY}\n")
    # KEGG
    links = (raw / "kegg_link_eco.txt").read_text().splitlines()
    plist = dict(l.split("\t") for l in (raw / "kegg_list_eco.txt").read_text().splitlines() if "\t" in l)
    b2gene = {q1(f, "locus_tag"): q1(f, "gene") for f in k12.features if f.type == "gene"}
    rows = []
    for l in links:
        g, p = l.split("\t")
        b = g.replace("eco:", "")
        pid = p.replace("path:", "")
        rows.append([b, b2gene.get(b, ""), pid, plist.get(pid, plist.get("path:" + pid, "")).replace(
            " - Escherichia coli K-12 MG1655", "")])
    write_tsv(godir / "ecoli_k12_kegg_pathways.tsv", ["locus_tag", "gene", "pathway_id", "pathway_name"], rows)

    # --- expression (GEO GDS, trimmed to K-12 genes) ------------------------------------
    edir = DATA / "expression"
    edir.mkdir(exist_ok=True)
    gene2b = {}
    for f in k12.features:
        if f.type == "gene":
            gene2b.setdefault(q1(f, "gene"), q1(f, "locus_tag"))
    for gds, gse in GEO_GDS.items():
        txt = gzip.open(raw / f"{gds}.soft.gz", "rt").read()
        header = txt.split("!dataset_table_begin\n")[0]
        table = txt.split("!dataset_table_begin\n")[1].split("!dataset_table_end")[0].splitlines()
        cols = table[0].split("\t")
        subsets = re.findall(r"!subset_description = (.*)\n!subset_sample_id = (.*)\n!subset_type = (.*)", header)
        sample_group = {}
        for desc, ids, typ in subsets:
            for s in ids.split(","):
                sample_group.setdefault(s, []).append(f"{typ}:{desc}")
        rows = []
        for line in table[1:]:
            c = line.split("\t")
            sym = c[1]
            if sym in gene2b:
                rows.append([c[0], sym, gene2b[sym]] + c[2:])
        write_tsv(edir / f"{gds}_k12_genes.tsv", ["probe_id", "gene", "locus_tag"] + cols[2:], rows)
        meta = [[s, gds, gse, "; ".join(sample_group.get(s, []))] for s in cols[2:]]
        write_tsv(edir / f"{gds}_samples.tsv", ["sample", "gds", "gse", "groups"], meta)
        log(f"{gds}: kept {len(rows)} of {len(table) - 1} probes (K-12 gene symbols)")


# ---------------------------------------------------------------------------
# Stage 3: real tool runs
# ---------------------------------------------------------------------------

def glimmer_run(seq_fasta, tag, outdir, work):
    """GLIMMER3 'from scratch' workflow (as in g3-from-scratch.csh)."""
    ver = "GLIMMER 3.02"
    tmp = Path(tempfile.mkdtemp(prefix="glim_", dir=work))
    run(["long-orfs", "-n", "-t", "1.15", seq_fasta, tmp / f"{tag}.longorfs"])
    p = run(["extract", "-t", seq_fasta, tmp / f"{tag}.longorfs"])
    (tmp / f"{tag}.train").write_text(p.stdout)
    with open(tmp / f"{tag}.train") as fh:
        subprocess.run(["build-icm", "-r", str(tmp / f"{tag}.icm")], stdin=fh, check=True, capture_output=True)
    run(["glimmer3", "-o50", "-g110", "-t30", seq_fasta, tmp / f"{tag}.icm", tmp / tag])
    shutil.copy(tmp / f"{tag}.predict", outdir / f"glimmer3_{tag}.predict")
    cmd = (f"long-orfs -n -t 1.15 <seq> {tag}.longorfs; extract -t <seq> {tag}.longorfs > {tag}.train; "
           f"build-icm -r {tag}.icm < {tag}.train; glimmer3 -o50 -g110 -t30 <seq> {tag}.icm {tag}")
    record_run("glimmer3", ver, cmd, (f"expected/glimmer3_{tag}.predict" if outdir == EXPECTED else f"work dir only (not distributed): glimmer3_{tag}.predict"))
    shutil.rmtree(tmp)


def blast_tab(cmd_args, out, keep_best=False, cwd=None):
    fmt = "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs"
    p = run(cmd_args + ["-outfmt", fmt], cwd=cwd)
    lines = [l for l in p.stdout.splitlines() if l.strip()]
    if keep_best:
        best = {}
        for l in lines:
            c = l.split("\t")
            if c[0] not in best or float(c[11]) > float(best[c[0]].split("\t")[11]):
                best[c[0]] = l
        lines = list(best.values())
    with open(out, "w") as fh:
        fh.write(fmt.replace("6 ", "").replace(" ", "\t") + "\n")
        fh.write("\n".join(lines) + "\n")
    return len(lines)


def tools(work):
    from Bio import SeqIO
    from Bio.Seq import Seq
    EXPECTED.mkdir(parents=True, exist_ok=True)
    raw = work / "raw"
    seqs = work / "seqs"
    seqs.mkdir(exist_ok=True)
    for key in ["lambda", "k12", "o157"]:
        rec = load_gb(work, key)
        SeqIO.write(rec, seqs / f"{key}.fasta", "fasta")
    contig = DATA / "contigs" / "o157_lee_contig_20kb.fasta"

    # ---------------- EMBOSS ----------------
    skip = set(os.environ.get("CBBI504_SKIP", "").split(","))
    emb = tool_version(["embossversion", "-auto"]) if "emboss" not in skip else None
    # EMBOSS cannot read ACD files from a path containing spaces; put a space-free link to its bin/ on PATH
    if emb:
        lam = DATA / "genomes" / "lambda_NC_001416.fasta"
        for name, args in [
            ("infoseq", ["infoseq", "-sequence", lam, "-outfile", EXPECTED / "emboss_infoseq_lambda.txt", "-auto"]),
            ("geecee", ["geecee", "-sequence", lam, "-outfile", EXPECTED / "emboss_geecee_lambda.txt", "-auto"]),
            ("compseq", ["compseq", "-sequence", lam, "-word", "2", "-outfile", EXPECTED / "emboss_compseq_lambda_word2.txt", "-auto"]),
            ("etandem", ["etandem", "-sequence", lam, "-minrepeat", "6", "-maxrepeat", "60", "-threshold", "20",
                         "-outfile", EXPECTED / "emboss_etandem_lambda.txt", "-auto"]),
            ("einverted", ["einverted", "-sequence", lam, "-gap", "12", "-threshold", "50", "-match", "3",
                           "-mismatch", "-4", "-outfile", EXPECTED / "emboss_einverted_lambda.txt",
                           "-outseq", work / "einv.fa", "-auto"]),
        ]:
            run(args)
            record_run(name, f"EMBOSS {emb}", " ".join(str(a).replace(str(DATA) + "/", "data/") for a in args
                       if "einv.fa" not in str(a)), f"expected/{Path(args[args.index('-outfile') + 1]).name}")
        # getorf at three length thresholds (nucleotides)
        rows = []
        for minsize in (90, 300, 600):
            out = work / f"getorf_{minsize}.fa"
            run(["getorf", "-sequence", lam, "-minsize", minsize, "-find", "1", "-table", "0",
                 "-circular", "N", "-outseq", out, "-auto"])
            n = sum(1 for l in open(out) if l.startswith(">"))
            rows.append([minsize, minsize // 3, n])
            if minsize == 300:
                shutil.copy(out, EXPECTED / "getorf_lambda_min300.fasta")
        write_tsv(EXPECTED / "getorf_lambda_counts.tsv", ["minsize_nt", "min_codons", "orfs_found"], rows)
        record_run("getorf", f"EMBOSS {emb}",
                   "getorf -sequence data/genomes/lambda_NC_001416.fasta -minsize {90,300,600} -find 1 -table 0 -outseq out.fa",
                   "expected/getorf_lambda_counts.tsv")
    else:
        log("EMBOSS not found: skipped")

    # ---------------- GLIMMER3 ----------------
    if shutil.which("glimmer3") and "glimmer" not in skip:
        glimmer_run(seqs / "lambda.fasta", "lambda", EXPECTED, work)
        glimmer_run(seqs / "k12.fasta", "ecoli_k12", EXPECTED, work)
        glimmer_run(seqs / "o157.fasta", "ecoli_o157", work, work)
        # keep only the predictions that fall in the LEE contig, in contig coordinates
        coords = dict(l.split("\t") for l in (DATA / "contigs" / "o157_lee_contig_coordinates.txt").read_text().split("\n") if l)
        s0, s1 = int(coords["start"]), int(coords["end"])
        out = [">contig_U03_P1 (GLIMMER3 predictions from the whole-genome O157:H7 run, shifted to contig coordinates)"]
        for l in (work / "glimmer3_ecoli_o157.predict").read_text().splitlines()[1:]:
            c = l.split()
            a, b = int(c[1]), int(c[2])
            lo, hi = min(a, b), max(a, b)
            if lo >= s0 and hi <= s1:
                out.append(f"{c[0]:<9}{a - s0 + 1:>9}{b - s0 + 1:>9}{c[3]:>4}{c[4]:>9}")
        (EXPECTED / "glimmer3_o157_lee_contig.predict").write_text("\n".join(out) + "\n")
        record_run("glimmer3", "GLIMMER 3.02", "whole-genome run on NC_002695.2 (as for K-12), predictions inside the contig kept",
                   "expected/glimmer3_o157_lee_contig.predict")
    else:
        log("glimmer3 not found: skipped")

    # ---------------- Prodigal ----------------
    pv = tool_version(["prodigal", "-v"]) if "prodigal" not in skip else None
    if pv:
        pv = [l for l in subprocess.run(["prodigal", "-v"], capture_output=True, text=True).stderr.splitlines() if l.strip()][0]
        run(["prodigal", "-i", seqs / "lambda.fasta", "-p", "meta", "-f", "gff", "-o", EXPECTED / "prodigal_lambda.gff", "-q"])
        record_run("prodigal", pv, "prodigal -i lambda.fasta -p meta -f gff -o prodigal_lambda.gff -q", "expected/prodigal_lambda.gff")
        run(["prodigal", "-i", seqs / "k12.fasta", "-f", "gff", "-o", work / "prodigal_k12.gff", "-q"])
        rows = []
        for l in open(work / "prodigal_k12.gff"):
            if l.startswith("#") or not l.strip():
                continue
            c = l.rstrip("\n").split("\t")
            attr = dict(kv.split("=") for kv in c[8].strip(";").split(";"))
            rows.append([attr["ID"], c[3], c[4], c[6], attr.get("partial"), attr.get("start_type"),
                         attr.get("rbs_motif"), attr.get("score")])
        write_tsv(EXPECTED / "prodigal_ecoli_k12.tsv",
                  ["id", "start", "end", "strand", "partial", "start_type", "rbs_motif", "score"], rows)
        record_run("prodigal", pv, "prodigal -i NC_000913.3.fasta -f gff -o prodigal_k12.gff -q (GFF reduced to a table)",
                   "expected/prodigal_ecoli_k12.tsv")
        run(["prodigal", "-i", contig, "-p", "meta", "-f", "gff", "-o", EXPECTED / "prodigal_o157_lee_contig.gff", "-q"])
        record_run("prodigal", pv, "prodigal -i data/contigs/o157_lee_contig_20kb.fasta -p meta -f gff -q",
                   "expected/prodigal_o157_lee_contig.gff")
    else:
        log("prodigal not found: skipped")

    # ---------------- BLAST+ ----------------
    bv = tool_version(["blastp", "-version"]) if "blast" not in skip else None
    if bv:
        # BLAST+ cannot handle spaces in file paths, so every BLAST input is copied into
        # one folder and the programs run there with plain relative file names
        # BLAST+ cannot handle spaces anywhere in a database path (not even in the current
        # directory). If the work directory has spaces, set CBBI504_BLAST_DIR to a space-free
        # folder (for example under /tmp) and every BLAST input is copied there.
        bdb = Path(os.environ.get("CBBI504_BLAST_DIR", work / "blastdb"))
        bdb.mkdir(exist_ok=True)

        def B(path):
            dest = bdb / Path(path).name
            if Path(path).resolve() != dest.resolve():
                shutil.copy(path, dest)
            return str(dest)
        # (a) S06: GLIMMER-predicted proteins of the K-12 first 15 kb vs Swiss-Prot subset
        k12 = load_gb(work, "k12")
        pred = (EXPECTED / "glimmer3_ecoli_k12.predict").read_text().splitlines()[1:]
        a0, b0 = K12_PIPELINE_REGION
        qrecs = []
        for l in pred:
            c = l.split()
            a, b, frame = int(c[1]), int(c[2]), c[3]
            lo, hi = min(a, b), max(a, b)
            if hi > b0 or lo < a0 or hi - lo > 10000:
                continue
            nt = k12.seq[lo - 1:hi]
            if frame.startswith("-"):
                nt = nt.reverse_complement()
            aa = str(nt.translate(table=11, cds=False)).rstrip("*")
            if aa and aa[0] in "VL":
                aa = "M" + aa[1:]   # alternative start codons are read as Met by the ribosome
            qrecs.append((c[0], f"GLIMMER3 prediction {a}..{b} frame {frame} score {c[4]}", aa))
        write_fasta(DATA / "proteins" / "ecoli_k12_region_predicted_proteins.fasta", qrecs)
        sp = DATA / "proteins" / "swissprot_subset_salmonella_bsubtilis.fasta"
        run(["makeblastdb", "-in", B(sp), "-dbtype", "prot", "-out", str(bdb / "sp_subset"), "-parse_seqids"], cwd=bdb)
        n = blast_tab(["blastp", "-query", B(DATA / "proteins" / "ecoli_k12_region_predicted_proteins.fasta"),
                       "-db", str(bdb / "sp_subset"), "-evalue", "1e-5", "-max_target_seqs", "5"], cwd=bdb, out=
                      EXPECTED / "blastp_k12_region_vs_swissprot_subset.tsv")
        record_run("blastp", bv, "makeblastdb -in swissprot_subset_salmonella_bsubtilis.fasta -dbtype prot -out sp_subset -parse_seqids; "
                   "blastp -query ecoli_k12_region_predicted_proteins.fasta -db sp_subset -evalue 1e-5 -max_target_seqs 5 "
                   "-outfmt '6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs'",
                   "expected/blastp_k12_region_vs_swissprot_subset.tsv")
        # (b) reciprocal searches: K-12 vs O157:H7, M. genitalium vs M. pneumoniae
        prot = work / "proteomes"
        for key in ["k12", "o157", "mgen", "mpneu"]:
            run(["makeblastdb", "-in", B(prot / f"{key}.faa"), "-dbtype", "prot", "-out", str(bdb / key)], cwd=bdb)
        threads = str(max(1, (os.cpu_count() or 2) - 1))
        for qk, dk, out in [("k12", "o157", "blastp_k12_vs_o157_besthits.tsv"),
                            ("o157", "k12", "blastp_o157_vs_k12_besthits.tsv"),
                            ("mgen", "mpneu", "blastp_mgen_vs_mpneu_besthits.tsv"),
                            ("mpneu", "mgen", "blastp_mpneu_vs_mgen_besthits.tsv")]:
            n = blast_tab(["blastp", "-query", str(bdb / f"{qk}.faa"), "-db", str(bdb / dk), "-evalue", "1e-5",
                           "-max_target_seqs", "5", "-num_threads", threads], EXPECTED / out, keep_best=True, cwd=bdb)
            record_run("blastp", bv, f"blastp -query {qk}.faa -db {dk} -evalue 1e-5 -max_target_seqs 5 -outfmt '6 ... qlen slen qcovs'; "
                       "best hit per query (highest bitscore) kept", f"expected/{out}")
            log(f"{out}: {n} queries with a hit")
        # (c) whole-genome BLASTN, K-12 vs O157:H7 (megablast), alignments >= 1 kb kept
        p = run(["blastn", "-query", B(seqs / "k12.fasta"), "-subject", B(seqs / "o157.fasta"), "-evalue", "1e-50",
                 "-outfmt", "6 qstart qend sstart send pident length evalue bitscore"], cwd=bdb)
        rows = [l.split("\t") for l in p.stdout.splitlines() if l.strip()]
        rows = [r for r in rows if int(r[5]) >= 1000]
        write_tsv(EXPECTED / "blastn_k12_vs_o157_genome.tsv",
                  ["k12_start", "k12_end", "o157_start", "o157_end", "pident", "length", "evalue", "bitscore"], rows)
        record_run("blastn", bv.replace("blastp", "blastn"), "blastn -query NC_000913.3.fasta -subject NC_002695.2.fasta -evalue 1e-50 "
                   "-outfmt '6 qstart qend sstart send pident length evalue bitscore'; alignments >= 1000 bp kept",
                   "expected/blastn_k12_vs_o157_genome.tsv")
    else:
        log("BLAST+ not found: skipped")

    # ---------------- limma (the method behind GEO2R) ----------------
    rscript = shutil.which("Rscript")
    rlib = os.environ.get("R_LIBS_USER", "")
    if rscript:
        for gds, (g1, g2, label) in {"GDS5163": ("genotype/variation:wild type", "genotype/variation:Hpx- mutant", "hpx_vs_wt"),
                                     "GDS2427": ("other:full repression", "other:derepression", "argR_vs_wt")}.items():
            script = Path(tempfile.mkdtemp(dir=work)) / "limma.R"
            script.write_text(LIMMA_R)
            try:
                p = run([rscript, script, DATA / "expression" / f"{gds}_k12_genes.tsv",
                         DATA / "expression" / f"{gds}_samples.tsv", g1, g2,
                         EXPECTED / f"limma_{gds}_{label}.tsv"])
                ver = p.stdout.strip().splitlines()[-1]
                record_run("limma", ver, f"Rscript limma.R (lmFit, eBayes, topTable BH) {gds}: '{g2}' vs '{g1}'",
                           f"expected/limma_{gds}_{label}.tsv")
            except subprocess.CalledProcessError as e:
                log(f"limma failed for {gds}: {e.stderr[-500:]}")
    save_runlog()
    sanitize(work)


def sanitize(work):
    """Remove local absolute paths that tools write into their reports (EMBOSS headers, etc.)."""
    for f in list(EXPECTED.glob("*")) + list((DATA / "contigs").glob("*")):
        if not f.is_file():
            continue
        try:
            t = f.read_text()
        except UnicodeDecodeError:
            continue
        new = t.replace(str(COURSE) + "/", "").replace(str(work), "<workdir>").replace(str(Path.home()), "~")
        if new != t:
            f.write_text(new)


LIMMA_R = r'''
args <- commandArgs(trailingOnly = TRUE)
suppressMessages(library(limma))
x <- read.delim(args[1], check.names = FALSE)
s <- read.delim(args[2], check.names = FALSE)
g1 <- s$sample[grepl(args[3], s$groups, fixed = TRUE)]
g2 <- s$sample[grepl(args[4], s$groups, fixed = TRUE)]
m <- apply(as.matrix(x[, c(g1, g2)]), 2, function(v) suppressWarnings(as.numeric(v)))  # "null" cells -> NA
# GEO2R rule: log2-transform when values look unlogged
qx <- quantile(m, c(0, 0.25, 0.5, 0.75, 0.99, 1.0), na.rm = TRUE)
if ((qx[5] > 100) || (qx[6] - qx[1] > 50 && qx[2] > 0)) { m[m <= 0] <- NaN; m <- log2(m) }
grp <- factor(c(rep("ref", length(g1)), rep("test", length(g2))), levels = c("ref", "test"))
design <- model.matrix(~ grp)
fit <- eBayes(lmFit(m, design))
tt <- topTable(fit, coef = 2, number = Inf, adjust.method = "BH", sort.by = "P")
out <- data.frame(probe_id = x$probe_id[as.integer(rownames(tt))], gene = x$gene[as.integer(rownames(tt))],
                  locus_tag = x$locus_tag[as.integer(rownames(tt))], logFC = round(tt$logFC, 4),
                  AveExpr = round(tt$AveExpr, 4), t = round(tt$t, 4), P.Value = signif(tt$P.Value, 4),
                  adj.P.Val = signif(tt$adj.P.Val, 4))
write.table(out, args[5], sep = "\t", quote = FALSE, row.names = FALSE)
cat(paste("limma", as.character(packageVersion("limma")), "on", R.version.string), "\n")
'''

# ---------------------------------------------------------------------------
# Stage 4: synthetic PMF peak lists (labelled synthetic)
# ---------------------------------------------------------------------------
MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768,
        "C": 103.00919, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
        "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
        "Y": 163.06333, "W": 186.07931, "U": 150.95364}
WATER, PROTON = 18.01056, 1.00728
TRYPSIN_AUTOLYSIS = [842.5100, 1045.5642, 2211.1046]   # porcine trypsin autolysis [M+H]+


def tryptic_peptides(seq):
    """Cleave after K/R except before P (no missed cleavages)."""
    peps, cur = [], ""
    for i, aa in enumerate(seq):
        cur += aa
        nxt = seq[i + 1] if i + 1 < len(seq) else ""
        if aa in "KR" and nxt != "P":
            peps.append(cur)
            cur = ""
    if cur:
        peps.append(cur)
    return peps


def mh(pep):
    return sum(MONO[a] for a in pep) + WATER + PROTON


def synth(work):
    from Bio import SeqIO
    pdir = DATA / "proteomics"
    pdir.mkdir(exist_ok=True)
    db = {r.id: str(r.seq) for r in SeqIO.parse(DATA / "proteins" / "ecoli_k12_200_proteins.fasta", "fasta")}
    db.update({r.id: str(r.seq) for r in SeqIO.parse(DATA / "proteins" / "ecoli_k12_landmark_proteins.fasta", "fasta")})
    # name -> source locus tag; chosen so that each answer is in the 210-protein database
    targets = {"pmf_peaklist_demo.tsv": ("b1779", 11, 0.6),     # gapA
               "pmf_unknown_1.tsv": ("b0957", 12, 0.55),       # ompA
               "pmf_unknown_2.tsv": ("b0014", 13, 0.5)}        # dnaK
    rows_answers = []
    for fname, (lt, seed, keep_frac) in targets.items():
        rng = random.Random(seed)
        seq = db[lt]
        peps = [p for p in tryptic_peptides(seq) if 700 <= mh(p) <= 3500]
        kept = sorted(rng.sample(peps, max(6, int(len(peps) * keep_frac))), key=mh)
        peaks = [(round(mh(p) + rng.uniform(-0.03, 0.03), 4), round(rng.uniform(5, 100), 1)) for p in kept]
        peaks += [(m, round(rng.uniform(5, 40), 1)) for m in TRYPSIN_AUTOLYSIS]
        for _ in range(3):   # unexplained noise peaks
            peaks.append((round(rng.uniform(800, 3000), 4), round(rng.uniform(2, 15), 1)))
        peaks.sort()
        with open(pdir / fname, "w") as fh:
            fh.write("# SYNTHETIC teaching peak list, not a measured spectrum.\n")
            fh.write("# Generated by data/build_data.py (stage synth) from an in-silico tryptic digest of one E. coli K-12 protein\n")
            fh.write("# in data/proteins/, [M+H]+ monoisotopic, +/-0.03 Da jitter, 3 trypsin autolysis peaks and 3 noise peaks added.\n")
            fh.write("mz\tintensity\n")
            for m, i in peaks:
                fh.write(f"{m}\t{i}\n")
        rows_answers.append([fname, lt, len(kept), len(peaks)])
    write_tsv(work / "pmf_answers.tsv", ["file", "source_locus_tag", "true_peptides", "total_peaks"], rows_answers)
    log(f"synthetic peak lists written (answers in {work / 'pmf_answers.tsv'})")


# ---------------------------------------------------------------------------
# Stage 5: DnaK/Hsp70 orthologs for the MSA practical (S09)
# ---------------------------------------------------------------------------
DNAK_ORTHOLOGS = ["P0A6Y8", "Q56073", "P17820", "P9WMJ9", "P47547", "P75344", "P38646", "P0CS90"]


def msa(work):
    mdir = DATA / "msa"
    mdir.mkdir(exist_ok=True)
    fasta = mdir / "dnak_orthologs.fasta"
    text = "".join(http_get(f"https://rest.uniprot.org/uniprotkb/{a}.fasta") for a in DNAK_ORTHOLOGS)
    fasta.write_text(text)
    log(f"{fasta.name}: {text.count('>')} UniProt sequences")
    cv = tool_version(["clustalo", "--version"])
    if cv:
        out = EXPECTED / "clustalo_dnak_orthologs.aln"
        run(["clustalo", "-i", fasta, "--outfmt=clu", "--force", "-o", out])
        record_run("clustalo", f"Clustal Omega {cv}", "clustalo -i data/msa/dnak_orthologs.fasta --outfmt=clu -o out.aln",
                   "expected/clustalo_dnak_orthologs.aln")
        save_runlog()
    else:
        log("clustalo not found: alignment skipped")


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", default=str(COURSE.parent / "_work" / "bgp" / "work"))
    ap.add_argument("--stage", choices=["all", "fetch", "derive", "tools", "synth", "msa", "sanitize"], default="all")
    a = ap.parse_args()
    work = Path(a.workdir)
    work.mkdir(parents=True, exist_ok=True)
    log(f"work directory: {work}")
    if a.stage in ("all", "fetch"):
        fetch(work)
    if a.stage in ("all", "derive"):
        derive(work)
    if a.stage in ("all", "tools"):
        tools(work)
    if a.stage in ("all", "synth"):
        synth(work)
    if a.stage in ("all", "msa"):
        msa(work)
    if a.stage == "sanitize":
        sanitize(work)


if __name__ == "__main__":
    main()
