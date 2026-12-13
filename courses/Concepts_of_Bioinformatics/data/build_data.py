#!/usr/bin/env python3
"""
build_data.py
Regenerate the data files of Concepts of Bioinformatics (CBBI-501) from the
public databases and from real tool runs. See data/README.md for provenance.

Needs network access (NCBI E-utilities, UniProt REST, RCSB). The tool steps
need these programs on PATH (or in --tools-bin); a step whose tool is missing
is skipped and the committed file is left as it is:
    clustalo  (Clustal Omega 1.2.4)  -> alignments/*.aln
    blastp, makeblastdb (BLAST+ 2.17.0) -> expected/blast_*.tsv, expected/blastp_*.txt
    mkdssp    (DSSP 4.6.1) + an mmcif_pdbx.dic (--mmcif-dic) -> expected/dssp_hbb_1a3n.txt
    geecee, cusp, seqret (EMBOSS 6.6.0) -> expected/tool_outputs/{geecee,cusp,seqret}_*
Raw tool outputs (DSSP file, BLAST database FASTA, EMBOSS files, PSIPRED .ss2/.horiz)
are kept in expected/tool_outputs/.

Opt-in web step (--run-psipred): submits HBB to the UCL PSIPRED 4.0 REST API and
rewrites expected/psipred_hbb_secondary_structure.txt and tool_outputs/psipred_hbb.*.

Not regenerated (no tool run possible, see data/README.md):
    expected/gor4_hbb_secondary_structure.txt   (ILLUSTRATIVE; GOR IV server unavailable)

Usage (from the course folder):
    python data/build_data.py                       # writes into data/
    python data/build_data.py --data-dir /some/dir  # writes a copy elsewhere
    python data/build_data.py --tools-bin /path/to/conda/env/bin --mmcif-dic mmcif_pdbx.dic
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
# NCBI asks scripts to identify themselves; set CBBI_ENTREZ_EMAIL to your own address.
ENTREZ_EMAIL = os.environ.get("CBBI_ENTREZ_EMAIL", "course.builder@example.org")
TOOL_NAME = "cbbi501_build_data"


# ------------------------------------------------------------------------------
# Download helpers
# ------------------------------------------------------------------------------
def http_get(url, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": TOOL_NAME})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read().decode("utf-8")
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def eutil(name, **params):
    params.update(tool=TOOL_NAME, email=ENTREZ_EMAIL)
    time.sleep(0.4)  # stay under 3 requests/second
    return http_get(f"{EUTILS}/{name}.fcgi?" + urllib.parse.urlencode(params))


def efetch(db, acc, rettype):
    return eutil("efetch", db=db, id=acc, rettype=rettype, retmode="text")


def uniprot_fasta(acc):
    return http_get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta")


def fasta_seq(text):
    return "".join(l.strip() for l in text.splitlines() if l and not l.startswith(">"))


def wrap(seq, width):
    return "\n".join(seq[i:i + width] for i in range(0, len(seq), width))


def fasta(header, seq, width):
    return f">{header}\n{wrap(seq, width)}\n"


def write(path, text, verbatim=False):
    """Write text; verbatim=True keeps a download byte-for-byte as served."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text if verbatim else text.rstrip("\n") + "\n")
    print(f"  wrote {path}")


# ------------------------------------------------------------------------------
# What to fetch
# ------------------------------------------------------------------------------
# GenBank records saved exactly as NCBI returns them (rettype=gbwithparts).
GENBANK = {
    "genbank/hbb_human.gb": "NM_000518.5",
    "genbank/ins_human.gb": "NM_000207.3",
    "genbank/tp53_human.gb": "NM_000546.6",
    "genomes/phix174.gb": "NC_001422.1",
    "genomes/g4_phage.gb": "NC_001420.2",
    "genomes/sv40.gb": "NC_001669.1",
    "genomes/bkv.gb": "NC_001538.1",
}
# Nucleotide FASTA saved exactly as NCBI returns them (rettype=fasta).
NUC_FASTA = {
    "sequences/hbb_human_mrna.fasta": "NM_000518.5",
    "sequences/ins_human_mrna.fasta": "NM_000207.3",
    "sequences/tp53_human_mrna.fasta": "NM_000546.6",
    "genomes/phix174.fasta": "NC_001422.1",
    "genomes/g4_phage.fasta": "NC_001420.2",
}
# RefSeq proteins: (file, accession, header kept in the course files, line width)
PROTEINS = [
    ("sequences/hbb_human_protein.fasta", "NP_000509.1",
     "NP_000509.1 hemoglobin subunit beta [Homo sapiens] | P68871", 71),
    ("sequences/ins_human_protein.fasta", "NP_000198.1",
     "NP_000198.1 insulin preproprotein [Homo sapiens] | P01308", 71),
    ("sequences/tp53_human_protein.fasta", "NP_000537.3",
     "NP_000537.3 cellular tumor antigen p53 isoform a [Homo sapiens] | P04637", 60),
]
# UniProtKB entries: (FASTA id used in the course, description, UniProt accession)
GLOBIN_FAMILY = [
    ("HBA1_HUMAN", "Hemoglobin subunit alpha-1 [Homo sapiens]", "P69905"),
    ("HBB_HUMAN", "Hemoglobin subunit beta [Homo sapiens]", "P68871"),
    ("HBD_HUMAN", "Hemoglobin subunit delta [Homo sapiens]", "P02042"),
    ("HBG1_HUMAN", "Hemoglobin subunit gamma-1 [Homo sapiens]", "P69891"),
    ("MB_HUMAN", "Myoglobin [Homo sapiens]", "P02144"),
    ("NGB_HUMAN", "Neuroglobin [Homo sapiens]", "Q9NPG2"),
    ("CYGB_HUMAN", "Cytoglobin [Homo sapiens]", "Q8WWM9"),
]
HBB_ORTHOLOGUES = [
    ("Homo_sapiens", "HBB [Human]", "P68871"),
    ("Pan_troglodytes", "HBB [Chimpanzee]", "P68873"),
    ("Gorilla_gorilla", "HBB [Gorilla]", "P02024"),
    ("Macaca_mulatta", "HBB [Rhesus macaque]", "P02026"),
    ("Mus_musculus", "Hbb-b1 [House mouse]", "P02088"),
    ("Rattus_norvegicus", "Hbb [Norway rat]", "P02091"),
    ("Bos_taurus", "HBB [Cattle]", "P02070"),
    ("Gallus_gallus", "HBB [Chicken]", "P02112"),
    ("Danio_rerio", "ba1 [Zebrafish]", "Q90486"),
]
INSULIN_FAMILY = [
    ("INS_HUMAN", "P01308"),
    ("INS_CHIMP", "P30410"),
    ("INS_BOVIN", "P01317"),
    ("INS_PIG", "P01315"),
    ("INS_MOUSE1", "P01325"),
    ("INS_RAT1", "P01322"),
]
# Human globin RefSeq proteins used as the BLASTP database for blast_hbb_vs_refseq.tsv
HUMAN_GLOBIN_REFSEQ = [
    "NP_000509.1",  # HBB
    "NP_000510.1",  # HBD
    "NP_000550.2",  # HBG1
    "NP_000175.1",  # HBG2
    "NP_005321.1",  # HBE1
    "NP_000549.1",  # HBA1
    "NP_000508.1",  # HBA2
    "NP_005323.1",  # HBZ
    "NP_005322.1",  # HBQ1
    "NP_001003938.1",  # HBM
    "NP_005359.1",  # MB
    "NP_067080.1",  # NGB
    "NP_599030.1",  # CYGB
]

TOY_SEQUENCES_FASTA = """>seq1_global_toy
HEAGAWGHEE
>seq2_global_toy
P-AWHEAE
>seq3_alpha_frag
VHLTPEEKSAVTALWGKV
>seq4_beta_frag
VHLTPVEKSAVTALWGKV
>seq5_myoglobin_frag
GLSDGEWQLVLNVWGKVE
"""

BLAST_COLUMNS = ["query_id", "subject_id", "identity", "aln_length", "mismatches", "gaps",
                 "q_start", "q_end", "s_start", "s_end", "evalue", "bit_score", "subject_title"]
BLAST_OUTFMT = "6 qaccver saccver pident length mismatch gaps qstart qend sstart send evalue bitscore stitle"


# ------------------------------------------------------------------------------
# Steps
# ------------------------------------------------------------------------------
def step_ncbi_records(D):
    print("NCBI GenBank and FASTA records")
    for rel, acc in GENBANK.items():
        write(D / rel, efetch("nuccore", acc, "gbwithparts"), verbatim=True)
    for rel, acc in NUC_FASTA.items():
        write(D / rel, efetch("nuccore", acc, "fasta"), verbatim=True)

    # HBB CDS: cut from the GenBank CDS feature (51..494)
    from Bio import SeqIO
    rec = SeqIO.read(D / "genbank/hbb_human.gb", "genbank")
    cds = next(f for f in rec.features if f.type == "CDS")
    start, end = int(cds.location.start) + 1, int(cds.location.end)
    cds_seq = str(cds.extract(rec.seq))
    write(D / "sequences/hbb_human_cds.fasta",
          fasta(f"{rec.id}:{start}-{end} Homo sapiens hemoglobin subunit beta (HBB), CDS", cds_seq, 70))

    prot = {}
    for rel, acc, header, width in PROTEINS:
        seq = fasta_seq(efetch("protein", acc, "fasta"))
        prot[acc] = seq
        write(D / rel, fasta(header, seq, width))
    assert str(cds.extract(rec.seq).translate(to_stop=True)) == prot["NP_000509.1"]

    # HbS: NP_000509.1 with Glu->Val at residue 7 of the precursor (Glu6 of the mature chain)
    hbb = prot["NP_000509.1"]
    assert hbb[6] == "E"
    write(D / "sequences/hbs_human_protein.fasta",
          fasta("HbS_sickle_cell hemoglobin subunit beta variant Glu6Val [Homo sapiens] "
                "(NP_000509.1 with p.Glu7Val; derived, not a database record)",
                hbb[:6] + "V" + hbb[7:], 71))


def step_uniprot_sets(D):
    print("UniProtKB protein sets")
    lines = []
    for sid, desc, acc in GLOBIN_FAMILY:
        lines.append(fasta(f"{sid} {desc} | {acc}", fasta_seq(uniprot_fasta(acc)), 60))
    write(D / "sequences/globin_family_proteins.fasta", "".join(lines))
    lines = []
    for sid, desc, acc in HBB_ORTHOLOGUES:
        lines.append(fasta(f"{sid} {desc} | {acc}", fasta_seq(uniprot_fasta(acc)), 60))
    write(D / "sequences/hbb_vertebrate_orthologues.fasta", "".join(lines))
    write(D / "sequences/toy_sequences.fasta", TOY_SEQUENCES_FASTA)


def which(tool, tools_bin):
    if tools_bin and (Path(tools_bin) / tool).exists():
        return str(Path(tools_bin) / tool)
    return shutil.which(tool)


def step_alignments(D, tools_bin, work):
    clustalo = which("clustalo", tools_bin)
    if not clustalo:
        print("clustalo not found: alignments left unchanged")
        return
    print("Clustal Omega alignments")
    # Globin family: aligned from sequences/globin_family_proteins.fasta itself
    shutil.copy(D / "sequences/globin_family_proteins.fasta", work / "globins.fa")
    ins = "".join(fasta(sid, fasta_seq(uniprot_fasta(acc)), 60) for sid, acc in INSULIN_FAMILY)
    (work / "insulins.fa").write_text(ins)
    for name, out in [("globins.fa", "globin_family.aln"), ("insulins.fa", "insulin_family.aln")]:
        subprocess.run([clustalo, "-i", name, "-o", out, "--outfmt=clustal",
                        "--output-order=input-order", "--seqtype=Protein", "--force"],
                       cwd=work, check=True)
        write(D / "alignments" / out, (work / out).read_text())


def blast_table(blastp, makeblastdb, work, query_fa, db_fa, dbname, evalue="1e-5", best_only=True):
    # makeblastdb 2.17 exits non-zero after writing the database when the absolute path holds a
    # space (its final self-check splits the path), so test for the index files instead.
    subprocess.run([makeblastdb, "-in", db_fa, "-dbtype", "prot", "-out", dbname, "-parse_seqids"],
                   cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert all((work / f"{dbname}.{ext}").exists() for ext in ("pin", "psq", "phr")), "makeblastdb failed"
    res = subprocess.run([blastp, "-query", query_fa, "-db", dbname, "-outfmt", BLAST_OUTFMT,
                          "-evalue", evalue, "-seg", "no"],
                         cwd=work, check=True, capture_output=True, text=True).stdout
    rows, seen = [], set()
    for line in res.strip().splitlines():
        f = line.split("\t")
        if best_only:  # BLAST lists hits best-first: keep the top HSP of the top hit per query
            if f[0] in seen:
                continue
            seen.add(f[0])
        rows.append(f)
    return rows


def write_blast(path, rows):
    write(path, "\t".join(BLAST_COLUMNS) + "\n" + "\n".join("\t".join(r) for r in rows))


def genome_proteins(gb_path, organism):
    from Bio import SeqIO
    rec = SeqIO.read(gb_path, "genbank")
    out = []
    for f in rec.features:
        if f.type != "CDS":
            continue
        q = f.qualifiers
        label = q.get("product", [""])[0]
        note = q.get("note", [""])[0]
        if note and note != "putative":
            label += f" ({note})"
        out.append(fasta(f"{q['protein_id'][0]} {label} [{organism}]", q["translation"][0], 60))
    return "".join(out)


def step_blast(D, tools_bin, work):
    blastp, makeblastdb = which("blastp", tools_bin), which("makeblastdb", tools_bin)
    if not (blastp and makeblastdb):
        print("BLAST+ not found: expected/blast_*.tsv left unchanged")
        return
    print("BLASTP tables")
    # 1. HBB against the human globin RefSeq proteins: all hits, best HSP each
    db = []
    for acc in HUMAN_GLOBIN_REFSEQ:
        db.append(efetch("protein", acc, "fasta").strip() + "\n")
    (work / "human_globins.faa").write_text("".join(db))
    write(D / "expected/tool_outputs/blastdb_human_globins.faa", "".join(db))
    (work / "hbb.faa").write_text(fasta("NP_000509.1", fasta_seq((D / "sequences/hbb_human_protein.fasta").read_text()), 60))
    rows = blast_table(blastp, makeblastdb, work, "hbb.faa", "human_globins.faa", "human_globins",
                       evalue="10", best_only=False)
    best, seen = [], set()
    for r in rows:
        if r[1] not in seen:
            seen.add(r[1]); best.append(r)
    write_blast(D / "expected/blast_hbb_vs_refseq.tsv", best)

    # 1b. Same search under three scoring matrices (Practical S06, Table 6.2)
    cols = "saccver pident length qcovhsp ppos evalue bitscore stitle"
    out = ["matrix\tsubject_id\tidentity\taln_length\tquery_cover\tpositives\tevalue\tbit_score\tsubject_title"]
    for matrix in ("BLOSUM62", "BLOSUM45", "PAM250"):
        res = subprocess.run([blastp, "-query", "hbb.faa", "-db", "human_globins", "-matrix", matrix,
                              "-evalue", "10", "-max_hsps", "1", "-outfmt", "6 " + cols],
                             cwd=work, check=True, capture_output=True, text=True).stdout
        out += [f"{matrix}\t{l}" for l in res.strip().splitlines()]
    write(D / "expected/blast_hbb_matrix_comparison.tsv", "\n".join(out))
    # Pairwise view of the HBB-myoglobin hit, which appears only under BLOSUM45/PAM250
    res = subprocess.run([blastp, "-query", "hbb.faa", "-db", "human_globins", "-matrix", "BLOSUM45",
                          "-evalue", "10", "-max_hsps", "1", "-outfmt", "0"],
                         cwd=work, check=True, capture_output=True, text=True).stdout
    block = res[res.index(">NP_005359.1"):]
    block = block[:block.index("\n>") if "\n>" in block else block.index("Lambda")].rstrip()
    write(D / "expected/blastp_hbb_vs_myoglobin_blosum45.txt",
          "blastp 2.17.0+: NP_000509.1 vs the 13-protein human globin database, -matrix BLOSUM45 "
          "-evalue 10 -max_hsps 1 (myoglobin hit only)\n\n" + block)

    # 2./3. Proteome against proteome: best hit per query protein
    for q_gb, q_org, s_gb, s_org, out in [
        ("genomes/phix174.gb", "Escherichia phage phiX174", "genomes/g4_phage.gb", "Escherichia phage G4",
         "blast_phix174_vs_g4.tsv"),
        ("genomes/sv40.gb", "Simian virus 40", "genomes/bkv.gb", "BK polyomavirus", "blast_sv40_vs_bkv.tsv"),
    ]:
        (work / "q.faa").write_text(genome_proteins(D / q_gb, q_org))
        (work / "s.faa").write_text(genome_proteins(D / s_gb, s_org))
        write_blast(D / "expected" / out, blast_table(blastp, makeblastdb, work, "q.faa", "s.faa", out[:-4]))


def step_entrez_json(D):
    print("Entrez search snapshot")
    query = "HBB[GENE] AND Homo sapiens[ORGN] AND biomol_mrna[PROP] AND RefSeq[FILT]"
    es = json.loads(eutil("esearch", db="nucleotide", term=query, retmax=5, retmode="json"))["esearchresult"]
    sm = json.loads(eutil("esummary", db="nucleotide", id=",".join(es["idlist"]), retmode="json"))["result"]
    first = sm[es["idlist"][0]]
    data = {
        "count": es["count"],
        "idlist": es["idlist"],
        "query": query,
        "accessionversion": first["accessionversion"],
        "description": first["title"],
        "length": first["slen"],
        "source": "NCBI E-utilities esearch (db=nucleotide, retmax=5) + esummary",
        "date_fetched": time.strftime("%Y-%m-%d"),
    }
    write(D / "expected/entrez_hbb_search.json", json.dumps(data, indent=2))


def step_dssp(D, tools_bin, mmcif_dic, work):
    mkdssp = which("mkdssp", tools_bin)
    if not (mkdssp and mmcif_dic):
        print("mkdssp or --mmcif-dic missing: expected/dssp_hbb_1a3n.txt left unchanged")
        return
    print("DSSP on 1A3N")
    (work / "1a3n.cif").write_text(http_get("https://files.rcsb.org/download/1A3N.cif"))
    subprocess.run([mkdssp, "--mmcif-dictionary", str(Path(mmcif_dic).resolve()), "--output-format", "dssp",
                    "1a3n.cif", "1a3n.dssp"], cwd=work, check=True, capture_output=True)
    write(D / "expected/tool_outputs/dssp_1a3n.dssp", (work / "1a3n.dssp").read_text(), verbatim=True)
    lines = (work / "1a3n.dssp").read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("  #  RESIDUE"))
    states = {}
    for l in lines[i + 1:]:
        if l[13] == "!" or l[11] != "B":
            continue
        states[int(l[5:10])] = l[16] if l[16] != " " else "-"
    hbb = fasta_seq((D / "sequences/hbb_human_protein.fasta").read_text())
    # PDB numbering is the mature chain (Val1 = precursor residue 2); Met is not in the structure.
    ss = "".join(states.get(k - 1, "-") for k in range(1, len(hbb) + 1))
    missing = [k for k in range(1, len(hbb) + 1) if (k - 1) not in states]
    write(D / "expected/dssp_hbb_1a3n.txt",
          "DSSP Secondary Structure Definition from 1A3N chain B (HBB), mkdssp 4.6.1:\n"
          "Sequence:\n" + hbb + "\n"
          "DSSP Annotation (H = alpha helix, G = 3_10 helix, I = pi helix, E = strand, B = bridge, "
          "T = turn, S = bend, - = loop; one character per residue of NP_000509.1; residues "
          f"{', '.join(map(str, missing))} have no coordinates in 1A3N chain B and are shown as '-'):\n" + ss)


def step_emboss(D, tools_bin, work):
    # The EMBOSS wrapper scripts (geecee, cusp, ...) break on paths with spaces; the real
    # binaries are _geecee etc., which need EMBOSS_ACDROOT/EMBOSS_DATA when called directly.
    def tool(name):
        return which("_" + name, tools_bin) or which(name, tools_bin)
    if not all(tool(t) for t in ("geecee", "cusp", "seqret")):
        print("EMBOSS not found: expected/tool_outputs EMBOSS files left unchanged")
        return
    print("EMBOSS geecee / cusp / seqret")
    env = dict(os.environ)
    share = Path(tool("geecee")).resolve().parent.parent / "share" / "EMBOSS"
    if share.exists():
        env.setdefault("EMBOSS_ACDROOT", str(share / "acd") + "/")
        env.setdefault("EMBOSS_DATA", str(share / "data") + "/")
    for f in ("sequences/hbb_human_mrna.fasta", "sequences/hbb_human_cds.fasta",
              "sequences/ins_human_mrna.fasta", "genbank/hbb_human.gb"):
        shutil.copy(D / f, work / Path(f).name)
    T = D / "expected/tool_outputs"
    runs = [
        ([tool("geecee"), "-sequence", "hbb_human_mrna.fasta", "-outfile", "o1"], "geecee_hbb_human_mrna.txt"),
        ([tool("geecee"), "-sequence", "hbb_human_cds.fasta", "-outfile", "o2"], "geecee_hbb_human_cds.txt"),
        ([tool("geecee"), "-sequence", "ins_human_mrna.fasta", "-outfile", "o3"], "geecee_ins_human_mrna.txt"),
        ([tool("cusp"), "-sequence", "hbb_human_cds.fasta", "-outfile", "o4"], "cusp_hbb_human_cds.txt"),
        ([tool("seqret"), "-sequence", "hbb_human.gb", "-sformat", "genbank", "-outseq", "o5",
          "-osformat", "embl", "-feature"], "seqret_hbb_human.embl"),
        ([tool("seqret"), "-sequence", "hbb_human.gb", "-sformat", "genbank", "-outseq", "o6",
          "-osformat", "gcg"], "seqret_hbb_human.gcg"),
    ]
    for cmd, out in runs:
        tmp_out = cmd[cmd.index("-outfile") + 1] if "-outfile" in cmd else cmd[cmd.index("-outseq") + 1]
        subprocess.run(cmd + ["-auto"], cwd=work, env=env, check=True, capture_output=True)
        write(T / out, (work / tmp_out).read_text(), verbatim=True)


PSIPRED_API = "https://bioinf.cs.ucl.ac.uk/psipred/api"


def step_psipred(D, work):
    """Submit HBB to the UCL PSIPRED 4.0 REST API, wait for the job, save .ss2/.horiz."""
    import uuid
    print("PSIPRED (UCL web server)")
    hbb = fasta_seq((D / "sequences/hbb_human_protein.fasta").read_text())
    boundary = uuid.uuid4().hex
    parts = []
    for k, v in (("job", "psipred"), ("submission_name", "hbb_np000509"), ("email", ENTREZ_EMAIL)):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n')
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="input_data"; filename="hbb.fa"\r\n'
                 f'Content-Type: text/plain\r\n\r\n>hbb\n{hbb}\n\r\n--{boundary}--\r\n')
    req = urllib.request.Request(f"{PSIPRED_API}/submission.json", data="".join(parts).encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}",
                                          "User-Agent": TOOL_NAME})
    job = json.loads(urllib.request.urlopen(req, timeout=60).read())["UUID"]
    for _ in range(120):  # up to an hour
        time.sleep(30)
        st = json.loads(http_get(f"{PSIPRED_API}/submission/{job}?format=json"))
        if st["state"] == "Complete":
            break
        if st["state"] == "Error":
            raise RuntimeError(f"PSIPRED job {job} failed")
    else:
        raise RuntimeError(f"PSIPRED job {job} did not finish")
    paths = [r["data_path"] for r in st["submissions"][0]["results"]]
    get = lambda ext: http_get(PSIPRED_API + next(p for p in paths if p.endswith(ext)))
    ss2, horiz = get(".ss2"), get(".horiz")
    write(D / "expected/tool_outputs/psipred_hbb.ss2", ss2, verbatim=True)
    write(D / "expected/tool_outputs/psipred_hbb.horiz", horiz, verbatim=True)
    states = "".join(l.split()[2] for l in ss2.splitlines() if l[:4].strip().isdigit())
    assert len(states) == len(hbb)
    write(D / "expected/psipred_hbb_secondary_structure.txt",
          f"PSIPRED 4.0 prediction for NP_000509.1 HBB (UCL PSIPRED Workbench REST API, job {job}, "
          f"run {time.strftime('%Y-%m-%d')}; column 3 of the .ss2 file)\n"
          "Sequence:\n" + hbb + "\nPrediction (H = helix, E = strand, C = coil):\n" + states)


def step_pdb(D):
    for pdb_id in ["1a3n", "4hhb", "2hbs"]:
        p = D / "structures" / f"{pdb_id}.pdb"
        if not p.exists():
            write(p, http_get(f"https://files.rcsb.org/download/{pdb_id.upper()}.pdb"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", default=str(Path(__file__).resolve().parent))
    ap.add_argument("--tools-bin", default=None, help="folder holding clustalo, blastp, makeblastdb, mkdssp")
    ap.add_argument("--mmcif-dic", default=None, help="path to mmcif_pdbx.dic for mkdssp")
    ap.add_argument("--work-dir", default=None, help="keep tool inputs/outputs here (default: a temporary folder)")
    ap.add_argument("--run-psipred", action="store_true", help="also rerun PSIPRED on the UCL server (slow)")
    a = ap.parse_args()
    D = Path(a.data_dir).resolve()
    print(f"Building data in {D}")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(a.work_dir).resolve() if a.work_dir else Path(tmp)
        work.mkdir(parents=True, exist_ok=True)
        step_ncbi_records(D)
        step_uniprot_sets(D)
        step_alignments(D, a.tools_bin, work)
        step_blast(D, a.tools_bin, work)
        step_entrez_json(D)
        step_dssp(D, a.tools_bin, a.mmcif_dic, work)
        step_emboss(D, a.tools_bin, work)
        if a.run_psipred:
            step_psipred(D, work)
        step_pdb(D)
    print("Done.")


if __name__ == "__main__":
    sys.exit(main())
