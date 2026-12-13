"""
build_contigs.py - make the Assignment 1 contig set ("annotate a contig").

For each of 30 complete bacterial chromosomes from NCBI RefSeq (none of them E. coli, so no
overlap with the U03_P1 practice contig), cut one 20,000-bp region and write:

  contigs/contig_NN.fasta        unlabelled sequence given to student NN (header: contig_NN only)
  key/contig_NN_cds.tsv          RefSeq CDS features inside the region (contig coordinates)
  key/contig_key.tsv             accession, organism, region, GC %, number of CDS for every contig

The region start is chosen with random.Random(504 + NN) inside the chromosome, avoiding the first
and last 50 kb. Accessions were checked with NCBI esummary when the set was built.

    python assessments/assignment_1/build_contigs.py

Needs network access (NCBI E-utilities) and Biopython. Uses a generic contact address.
"""

import io
import random
import time
import urllib.request
from pathlib import Path

from Bio import SeqIO

HERE = Path(__file__).resolve().parent
EMAIL = "course.builder@example.org"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
REGION = 20000

ACCESSIONS = [
    "NC_000964.3",  # Bacillus subtilis 168
    "NC_002516.2",  # Pseudomonas aeruginosa PAO1
    "NC_003197.2",  # Salmonella enterica Typhimurium LT2
    "NC_000962.3",  # Mycobacterium tuberculosis H37Rv
    "NC_002505.1",  # Vibrio cholerae N16961 chromosome I
    "NC_003210.1",  # Listeria monocytogenes EGD-e
    "NC_007795.1",  # Staphylococcus aureus NCTC 8325
    "NC_003098.1",  # Streptococcus pneumoniae R6
    "NC_000915.1",  # Helicobacter pylori 26695
    "NC_002163.1",  # Campylobacter jejuni NCTC 11168
    "NC_000907.1",  # Haemophilus influenzae Rd KW20
    "NC_003888.3",  # Streptomyces coelicolor A3(2)
    "NC_002947.4",  # Pseudomonas putida KT2440
    "NC_003112.2",  # Neisseria meningitidis MC58
    "NC_002929.2",  # Bordetella pertussis Tohama I
    "NC_004663.1",  # Bacteroides thetaiotaomicron VPI-5482
    "NC_003030.1",  # Clostridium acetobutylicum ATCC 824
    "NC_002737.2",  # Streptococcus pyogenes M1 GAS
    "NC_004668.1",  # Enterococcus faecalis V583
    "NC_003902.1",  # Xanthomonas campestris pv. campestris ATCC 33913
    "NC_003047.1",  # Sinorhizobium meliloti 1021 chromosome
    "NC_000918.1",  # Aquifex aeolicus VF5
    "NC_000853.1",  # Thermotoga maritima MSB8
    "NC_005085.1",  # Chromobacterium violaceum ATCC 12472
    "NC_002971.4",  # Coxiella burnetii RSA 493
    "NC_003143.1",  # Yersinia pestis CO92
    "NC_004347.2",  # Shewanella oneidensis MR-1
    "NC_002942.5",  # Legionella pneumophila Philadelphia 1
    "NC_003228.3",  # Bacteroides fragilis NCTC 9343
    "NC_004557.1",  # Clostridium tetani E88
]


def efetch(acc):
    url = f"{EUTILS}?db=nuccore&id={acc}&rettype=gbwithparts&retmode=text&email={EMAIL}&tool=cbbi504"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return SeqIO.read(io.StringIO(r.read().decode()), "genbank")
        except Exception:  # noqa: BLE001
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"could not fetch {acc}")


def main():
    (HERE / "contigs").mkdir(exist_ok=True)
    (HERE / "key").mkdir(exist_ok=True)
    key_path = HERE / "key" / "contig_key.tsv"
    key_rows, done = [], set()
    if key_path.exists():                       # resume: keep contigs already made
        for line in key_path.read_text().splitlines()[1:]:
            key_rows.append(line.split("\t"))
            done.add(line.split("\t")[0])
    for n, acc in enumerate(ACCESSIONS, start=1):
        if f"contig_{n:02d}" in done:
            continue
        rec = efetch(acc)
        L = len(rec.seq)
        rng = random.Random(504 + n)
        for _ in range(50):
            start = rng.randint(50000, L - 50000 - REGION)     # 0-based
            seg = str(rec.seq[start:start + REGION]).upper()
            if set(seg) <= set("ACGT"):
                break
        end = start + REGION
        name = f"contig_{n:02d}"
        with open(HERE / "contigs" / f"{name}.fasta", "w") as fh:
            fh.write(f">{name} 20 kb bacterial contig for Assignment 1\n")
            for i in range(0, REGION, 70):
                fh.write(seg[i:i + 70] + "\n")
        cds_rows = []
        for f in rec.features:
            if f.type != "CDS":
                continue
            a, b = int(f.location.start), int(f.location.end)
            if a >= start and b <= end:
                q = f.qualifiers
                cds_rows.append([q.get("locus_tag", [""])[0], q.get("gene", [""])[0], a - start + 1, b - start,
                                 "+" if f.location.strand == 1 else "-", "yes" if "pseudo" in q else "no",
                                 q.get("protein_id", [""])[0], q.get("product", [""])[0]])
        with open(HERE / "key" / f"{name}_cds.tsv", "w") as fh:
            fh.write("locus_tag\tgene\tstart\tend\tstrand\tpseudo\tprotein_id\tproduct\n")
            for r in cds_rows:
                fh.write("\t".join(map(str, r)) + "\n")
        gc = round(100 * (seg.count("G") + seg.count("C")) / REGION, 1)
        org = rec.annotations.get("organism", rec.description)
        key_rows.append([name, acc, org, start + 1, end, gc, len(cds_rows)])
        print(name, acc, org, start + 1, end, gc, len(cds_rows), flush=True)
        with open(key_path, "w") as fh:          # rewrite after every contig so an interrupted run can resume
            fh.write("contig\taccession\torganism\tregion_start\tregion_end\tgc_percent\tcomplete_cds_in_region\n")
            for r in key_rows:
                fh.write("\t".join(map(str, r)) + "\n")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
