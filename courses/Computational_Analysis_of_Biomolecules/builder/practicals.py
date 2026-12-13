"""practicals.py - one tutorial notebook per practical session (S01-S15), with a solutions copy.

Each tutorial: aim and biological question -> Part A (tool walkthrough with exact accessions, what you
should see, an observations cell) -> Python cells that load the saved real tool output from data/ and
analyse it -> exercises (TODO in the student copy, filled in the solutions) with assert checks ->
interpretation questions -> common mistakes -> summary.
"""

from typing import List, Union

import nbformat as nbf

from .common import COURSE_ROOT, Exercise, clean, code, header, md, save, setup

PRACTICALS_DIR = COURSE_ROOT / "practicals"

SESSIONS = {
    1: "S01_NCBI_and_Entrez_Literature",
    2: "S02_GenBank_Nucleotide_Formats",
    3: "S03_ORF_Finder",
    4: "S04_UniProtKB_Protein_Formats",
    5: "S05_Pairwise_DP_and_EMBOSS",
    6: "S06_BLASTp_Database_Search",
    7: "S07_FASTA_Search_and_Significance",
    8: "S08_Deriving_Substitution_Scores",
    9: "S09_Clustal_MSA",
    10: "S10_Profile_HMMs_with_HMMER",
    11: "S11_Distance_Trees_and_NJ",
    12: "S12_PhyML_Phylogeny",
    13: "S13_RNA_Secondary_Structure",
    14: "S14_Mini_Project_Session",
    15: "S15_Practical_Exam_Viva",
}

OBS_TEXT = ("""
**Your observations (Part A).** Write what you saw on the website here: the numbers you were asked to note, anything that differed from the "what you should see" notes, and the date you ran it.

- ...
""")

FASTA_READER = '''
def read_fasta(path):
    """Return a dict {name: sequence}; name = first word of the header line."""
    seqs, name = {}, None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:].split()[0]; seqs[name] = []
            elif name is not None and line:
                seqs[name].append(line)
    return {k: "".join(v) for k, v in seqs.items()}
'''


def build(sid: int, title: str, unit: int, goes_with: str, minutes: int, blocks: List[Union[str, tuple, Exercise]],
          extra_setup: str = ""):
    """blocks: markdown strings, ("code", text) tuples, or Exercise objects."""
    nb_id = SESSIONS[sid].split("_")[0]
    stu, sol = nbf.v4.new_notebook(), nbf.v4.new_notebook()
    for nb, kind in ((stu, "Tutorial"), (sol, "Tutorial (solutions)")):
        nb.cells.append(header(nb_id, title + (" — Solutions" if nb is sol else ""), unit, kind, minutes,
                               "★★☆", goes_with, "the matching lecture"))
        nb.cells.append(setup(nb_id, extra_setup))
    for b in blocks:
        if isinstance(b, Exercise):
            m = md(f"""
            ### {b.ex_id} {b.stars} — {b.title}
            **Why:** {b.biology}
            **Task:** {b.task}
            **Expected:** {b.expected}
            """)
            stu.cells += [m, code("# TODO: replace the ... with your code\n" + clean(b.student)),
                          code("# Check — do not edit\n" + clean(b.check))]
            sol.cells += [m, code(clean(b.solution)), code("# Check — do not edit\n" + clean(b.check))]
        elif isinstance(b, tuple):
            for nb in (stu, sol):
                nb.cells.append(code(b[1]))
        elif b == "OBS":
            for nb in (stu, sol):
                nb.cells.append(md(OBS_TEXT))
        else:
            for nb in (stu, sol):
                nb.cells.append(md(b))
    return stu, sol


# ============================================================================================ S01
def s01():
    return build(1, "The NCBI Site and Entrez Literature Search (P1 + P2)", 1, "Lectures L1–L2", 120, [
        """
        ## Aim
        Find your way around the NCBI resources this course uses, and search PubMed for the original papers of the algorithms you will implement this semester — on the website and from Python through E-utilities.

        ## The question
        Who first published global alignment, local alignment, affine gaps, BLAST, neighbour joining, PhyML and ViennaRNA, and where? You will cite these papers in the mini-project, so get the PMIDs right now.

        ## Background (one paragraph)
        Entrez is NCBI's search system across about 35 databases (PubMed, Nucleotide, Protein, Structure, Taxonomy, …). A query is a Boolean expression of terms with **field tags**: `[au]` author, `[ti]` title, `[dp]` publication date, `[ta]` journal. E-utilities are the same searches as web addresses: `esearch` returns IDs for a query, `esummary` returns titles and dates for IDs. Biopython's `Bio.Entrez` wraps them.
        """,
        """
        ## Part A — on the website (about 60 min)
        1. Open **https://www.ncbi.nlm.nih.gov/**. In the database menu note the databases we will use: *Protein*, *Nucleotide*, *Structure*, *Taxonomy*, *Conserved Domains*, and the *BLAST* page.
        2. In **Taxonomy**, search `Lupinus luteus`. *What you should see:* the taxonomy ID 3873 and the lineage down to Fabaceae. This is the source of leghaemoglobin LGB2 (UniProt P02240).
        3. In **Structure**, search `1EHZ`. *What you should see:* yeast tRNA-Phe, X-ray, 1.93 Å — our Unit 5 molecule.
        4. In **PubMed**, run these queries exactly and note the number of results and the PMID of the original paper:
           - `Needleman SB[au] AND 1970[dp] AND similarities[ti]`
           - `Smith TF[au] AND Waterman MS[au] AND 1981[dp]` (several results — which one is "Identification of common molecular subsequences"?)
           - `Gotoh O[au] AND 1982[dp] AND improved[ti]`
           - `Altschul SF[au] AND 1990[dp] AND basic local alignment[ti]`
           - `Saitou N[au] AND Nei M[au] AND 1987[dp]`
        5. Open the BLAST paper record and note the journal and the "Cited by" count shown on the page.
        """,
        "OBS",
        """
        ## Part B — the same searches from Python
        The data build ran these searches through E-utilities (December 2026) and saved the results in `data/expected/entrez_algorithm_papers.json`. The next cell can repeat a search live if you set `USE_NETWORK = True` and put **your own** e-mail address in `Entrez.email` (NCBI asks for one; it is not sent anywhere else). Otherwise it uses the saved file, so the notebook works offline.
        """,
        ("code", '''
import json
from Bio import Entrez

USE_NETWORK = False                 # set True to query NCBI live
Entrez.email = "your.name@example.org"   # put your own address here before using the network

saved = json.load(open(DATA_DIR / "expected" / "entrez_algorithm_papers.json"))

def search(query):
    """PubMed IDs for a query: live if USE_NETWORK, else from the saved results."""
    if USE_NETWORK:
        try:
            with Entrez.esearch(db="pubmed", term=query, retmax=20) as h:
                return Entrez.read(h)["IdList"]
        except Exception as err:            # no network, NCBI down, ...
            print("live search failed, using saved results:", err)
    for rec in saved.values():
        if rec["query"] == query:
            return rec["ids"]
    return []

print(search("Needleman SB[au] AND 1970[dp] AND similarities[ti]"))
'''),
        """
        **What the code does.** `json.load` reads the saved file into nested dictionaries: one entry per paper, each with the `query`, the `count`, the list of `ids` and their `titles`. `search()` tries the network only if you asked for it and falls back to the saved IDs.
        """,
        ("code", '''
for key, rec in saved.items():
    first = rec["ids"][0]
    t = rec["titles"][first]
    print(f"{key:24s} n={rec['count']}  PMID {first}  {t['pubdate'][:4]}  {t['source']:12s} {t['title'][:60]}")
'''),
        Exercise("Ex 1.1", "★☆☆", "Pick the right Smith–Waterman paper",
                 "Author-and-year searches return several papers; you must check titles.",
                 "From `saved['smith_waterman']`, store in `sw_pmid` the PMID whose title starts with 'Identification of common molecular subsequences'.",
                 "a string of digits.",
                 "rec = saved['smith_waterman']\nsw_pmid = ...",
                 "rec = saved['smith_waterman']\nsw_pmid = next(i for i, t in rec['titles'].items() if t['title'].startswith('Identification of common molecular subsequences'))",
                 """t = saved["smith_waterman"]["titles"][sw_pmid]["title"]
                 assert t.startswith("Identification of common molecular subsequences"), "check the title of your PMID"
                 print("Ex 1.1 passed:", sw_pmid)"""),
        Exercise("Ex 1.2", "★☆☆", "Oldest and newest",
                 "A timeline of the methods in this course.",
                 "Using the first ID of each search, store the earliest publication year in `first_year` and the latest in `last_year` (integers).",
                 "1967 and 2011.",
                 "years = ...\nfirst_year = ...\nlast_year = ...",
                 "years = [int(r['titles'][r['ids'][0]]['pubdate'][:4]) for r in saved.values()]\nfirst_year = min(years)\nlast_year = max(years)",
                 """assert (first_year, last_year) == (1967, 2011), "take the year (first 4 characters of pubdate) of the first ID of each search"
                 print("Ex 1.2 passed")"""),
        Exercise("Ex 1.3", "★★☆", "Which searches were ambiguous?",
                 "A good query returns exactly the paper you want.",
                 "Store in `ambiguous` the sorted list of keys whose search returned more than one PMID.",
                 "a list of keys.",
                 "ambiguous = ...",
                 "ambiguous = sorted(k for k, r in saved.items() if r['count'] > 1)",
                 """assert ambiguous == sorted(k for k, r in saved.items() if len(r["ids"]) > 1), "use count or the length of ids"
                 print("Ex 1.3 passed:", ambiguous)"""),
        """
        ## Interpretation questions
        1. Rewrite the ambiguous Smith–Waterman query so that it returns only the 1981 *J. Mol. Biol.* paper. Which field tag did you add?
        2. Why does `Saitou N[au] AND Nei M[au] AND 1987[dp]` work without a title term?
        3. What is the difference between the `count` from `esearch` and the number of IDs returned when `retmax` is small?

        ## Common mistakes
        - Searching author names without the `[au]` tag: "Smith" then matches any field.
        - Taking the first PubMed hit without reading the title.
        - Running E-utilities in a loop without pausing: NCBI allows about 3 requests per second without an API key.

        ## Summary
        - NCBI databases share one search system (Entrez) and one identifier scheme per database.
        - Field tags make queries precise; E-utilities make them reproducible.
        - You now have the PMIDs of the core algorithm papers for this course.
        """,
    ])


# ============================================================================================ S02
def s02():
    return build(2, "A GenBank Nucleotide Record and its Formats (P3)", 1, "Lectures L2–L3", 120, [
        """
        ## Aim
        Read a GenBank flat file field by field, locate the coding sequence, and see the same record as FASTA, ASN.1 and XML.

        ## The question
        Human cytochrome c (gene *CYCS*) is the Unit 4 tree protein. Where in its 5.4-kb mRNA (RefSeq NM_018947) is the protein encoded, and does translating that region give the protein sequence in UniProt (P99999)?

        ## Background
        A GenBank record has a header (LOCUS, DEFINITION, ACCESSION.VERSION, SOURCE, REFERENCE), a FEATURES table (gene, exon, CDS … with locations like `70..387`), and the sequence (ORIGIN). Locations are 1-based and inclusive. The CDS includes the stop codon; its `/translation` qualifier does not.
        """,
        """
        ## Part A — on the website (about 50 min)
        1. NCBI **Nucleotide** → search `NM_018947`. *What you should see:* "Homo sapiens cytochrome c, somatic (CYCS), mRNA", 5432 bp in the version saved for this course (NM_018947.6).
        2. In the FEATURES table find the **CDS**. Note its location and `/protein_id`.
        3. Use "Send to → File" (or the format menu) to view the record as **FASTA**, **ASN.1** and **XML**. Note one thing each format shows that FASTA does not.
        4. Click the CDS feature link to highlight it in the sequence view. *What you should see:* it starts with ATG and ends with a stop codon.
        """,
        "OBS",
        """
        ## Part B — parse the saved record with Biopython
        `SeqIO.read(path, "genbank")` returns one `SeqRecord`: `.id`, `.description`, `.seq`, `.annotations` (header fields) and `.features` (the FEATURES table as objects with `.type`, `.location` and `.qualifiers`).
        """,
        ("code", '''
from Bio import SeqIO
rec = SeqIO.read(DATA_DIR / "sequences" / "cycs_human_mrna.gb", "genbank")
print(rec.id, "|", rec.description, "|", len(rec.seq), "bp")
print("molecule:", rec.annotations["molecule_type"], "| organism:", rec.annotations["organism"])
from collections import Counter
print("feature types:", Counter(f.type for f in rec.features))
'''),
        """
        **Python note.** Biopython stores locations 0-based and end-exclusive (like Python slices), so GenBank `70..387` becomes `[69:387]`. Always convert when you compare with the web page.
        """,
        Exercise("Ex 2.1", "★☆☆", "Find the CDS",
                 "The CDS feature tells you where the protein is encoded.",
                 "Store the CDS feature in `cds`, and its GenBank-style (1-based) start and end in `start1`, `end1`.",
                 "70 and 387.",
                 "cds = ...\nstart1 = ...\nend1 = ...",
                 "cds = next(f for f in rec.features if f.type == 'CDS')\nstart1 = int(cds.location.start) + 1\nend1 = int(cds.location.end)",
                 """assert (start1, end1) == (70, 387), "remember Biopython starts are 0-based"
                 print("Ex 2.1 passed")"""),
        Exercise("Ex 2.2", "★★☆", "Translate and compare with UniProt",
                 "The RefSeq CDS should encode exactly the UniProt protein P99999.",
                 "Translate the CDS (`cds.extract(rec.seq).translate(to_stop=True)`) into `protein` (a str). Compare it with CYC_HUMAN in `nonglobin_controls.fasta` and store True/False in `same`.",
                 "a 105-residue protein (with the initiator Met); same = True.",
                 "protein = ...\nfrom Bio import SeqIO\nuni = {r.id.split('|')[-1]: str(r.seq) for r in SeqIO.parse(DATA_DIR / 'sequences' / 'nonglobin_controls.fasta', 'fasta')}\nsame = ...",
                 "protein = str(cds.extract(rec.seq).translate(to_stop=True))\nfrom Bio import SeqIO\nuni = {r.id.split('|')[-1]: str(r.seq) for r in SeqIO.parse(DATA_DIR / 'sequences' / 'nonglobin_controls.fasta', 'fasta')}\nsame = protein == uni['CYC_HUMAN']",
                 """assert protein == cds.qualifiers["translation"][0], "your translation should equal the /translation qualifier"
                 assert same is True, "compare with uni['CYC_HUMAN']"
                 print(len(protein), "residues; Ex 2.2 passed")"""),
        Exercise("Ex 2.3", "★★☆", "How much of the mRNA codes for protein?",
                 "Most of this mRNA is untranslated region (UTR).",
                 "Compute the lengths of the 5' UTR (`utr5`), the CDS including the stop (`cds_len`) and the 3' UTR (`utr3`).",
                 "69, 318 and 5045 nt.",
                 "utr5 = ...\ncds_len = ...\nutr3 = ...",
                 "utr5 = start1 - 1\ncds_len = end1 - start1 + 1\nutr3 = len(rec.seq) - end1",
                 """assert (utr5, cds_len, utr3) == (69, 318, 5045) and utr5 + cds_len + utr3 == len(rec.seq)
                 print("Ex 2.3 passed")"""),
        ("code", '''
# The same record in FASTA: only the header line and the sequence survive
print(open(DATA_DIR / "sequences" / "cycs_human_mrna.fasta").read()[:300])
'''),
        """
        ## Interpretation questions
        1. Name three kinds of information present in the GenBank (or ASN.1) view that are lost in FASTA.
        2. The CDS is 318 nt and the translation has 105 residues. Explain the arithmetic. The mature protein lacks the initiator Met: how long is it?
        3. Why do RefSeq records carry a version (`.6`), and what changes when the version increases?

        ## Common mistakes
        - Mixing 1-based (GenBank) and 0-based (Python) coordinates.
        - Translating the whole mRNA from position 1 instead of the CDS.
        - Forgetting that `/translation` omits the stop codon.

        ## Summary
        - GenBank = header + features + sequence; FASTA keeps only the sequence.
        - The NM_018947 CDS (70..387) encodes the 104-residue cytochrome c identical to UniProt P99999.
        """,
    ])


# ============================================================================================ S03
def s03():
    return build(3, "Predicting Open Reading Frames (P8)", 1, "Lecture L3", 120, [
        """
        ## Aim
        Find ORFs in the *CYCS* mRNA with NCBI ORFfinder, reproduce them with your own six-frame scanner, and compare with EMBOSS `getorf`.

        ## The question
        ORFfinder reports many ORFs in a 5.4-kb mRNA. Which one is the real protein, and how could you tell without the annotation?

        ## Background
        An ORF is a stretch from a start codon (ATG) to the next in-frame stop (TAA, TAG, TGA). Six reading frames: three on the given strand, three on the reverse complement. Long ORFs are unlikely by chance (a random codon is a stop with probability 3/64), so a length cut-off separates candidates from noise — but in long UTRs some long ORFs still arise by chance. Gene finders add a coding-potential score (a Markov chain, Lecture 3).
        """,
        """
        ## Part A — NCBI ORFfinder (about 45 min)
        1. Open **https://www.ncbi.nlm.nih.gov/orffinder/**, enter `NM_018947`.
        2. Settings: minimal ORF length **150 nt**, genetic code 1, start codon "ATG only", ignore nested ORFs. Submit.
        3. *What you should see:* a list of ORFs on both strands; the longest on the + strand starting at 70.
        4. Repeat with minimal length 75 nt. Note how many ORFs appear.
        """,
        "OBS",
        """
        ## Part B — the saved `getorf` output and your own scanner
        EMBOSS `getorf -minsize 150 -find 1` (ATG to stop, both strands) was run in the data build. Its FASTA headers give `[start - end]` (the stop codon excluded) and mark reverse-strand ORFs.
        """,
        ("code", '''
import re
from Bio import SeqIO
mrna = str(SeqIO.read(DATA_DIR / "sequences" / "cycs_human_mrna.gb", "genbank").seq)
getorf = []
for rec in SeqIO.parse(DATA_DIR / "expected" / "getorf_cycs_mrna_min150.fasta", "fasta"):
    a, b = map(int, re.search(r"\\[(\\d+) - (\\d+)\\]", rec.description).groups())
    getorf.append((a, b, "REVERSE" in rec.description, len(rec.seq)))
for a, b, rev, n in getorf:
    print(f"{a:5d}-{b:5d} {'-' if rev else '+'} {n:4d} aa")
'''),
        """
        **What the code does.** `re.search` with the pattern `\\[(\\d+) - (\\d+)\\]` captures the two numbers inside the square brackets of each header. On the reverse strand getorf writes the larger coordinate first.
        """,
        Exercise("Ex 3.1", "★★☆", "Write a forward-strand ORF scanner",
                 "Knowing exactly what an ORF finder does makes its output easy to read.",
                 "Complete `orfs_forward(seq, min_nt)` returning (start, end) 1-based for ATG…stop ORFs on the + strand, end = last base before the stop (getorf convention), length ≥ min_nt including the stop. Take the first ATG after the previous stop in each frame (no nested ORFs).",
                 "your + strand list equals getorf's + strand ORFs.",
                 """STOPS = {"TAA", "TAG", "TGA"}
                 def orfs_forward(seq, min_nt):
                     out = []
                     for frame in range(3):
                         start = None
                         for i in range(frame, len(seq) - 2, 3):
                             codon = seq[i:i + 3]
                             if start is None and codon == "ATG":
                                 start = i
                             elif start is not None and codon in STOPS:
                                 ...      # if long enough, append (start + 1, i); then reset start
                     return sorted(out)""",
                 """STOPS = {"TAA", "TAG", "TGA"}
                 def orfs_forward(seq, min_nt):
                     out = []
                     for frame in range(3):
                         start = None
                         for i in range(frame, len(seq) - 2, 3):
                             codon = seq[i:i + 3]
                             if start is None and codon == "ATG":
                                 start = i
                             elif start is not None and codon in STOPS:
                                 if i + 3 - start >= min_nt:
                                     out.append((start + 1, i))
                                 start = None
                     return sorted(out)""",
                 """mine = orfs_forward(mrna, 150)
                 theirs = sorted((a, b) for a, b, rev, n in getorf if not rev)
                 print("yours:", mine); print("getorf:", theirs)
                 assert mine == theirs, "compare frames, the length cut-off and the 1-based start"
                 print("Ex 3.1 passed")"""),
        Exercise("Ex 3.2", "★☆☆", "Which ORF is the CDS?",
                 "The annotated CDS (70..387) should be one of the ORFs.",
                 "Store in `cds_orf` the (start, end) tuple from your list that starts at 70, and in `rank` its rank by length among all getorf ORFs (1 = longest).",
                 "(70, 384); rank: see the check output.",
                 "cds_orf = ...\nrank = ...",
                 "cds_orf = next(o for o in mine if o[0] == 70)\nlengths = sorted((n for a, b, rev, n in getorf), reverse=True)\nrank = lengths.index(next(n for a, b, rev, n in getorf if a == 70)) + 1",
                 """lengths = sorted((n for a, b, rev, n in getorf), reverse=True)
                 assert cds_orf == (70, 384) and rank == lengths.index(next(n for a, b, rev, n in getorf if a == 70)) + 1
                 print("the annotated CDS is ORF number", rank, "by length"); print("Ex 3.2 passed")"""),
        Exercise("Ex 3.3", "★★☆", "How many long ORFs by chance?",
                 "In random sequence a codon is a stop with probability about 3/64.",
                 "Compute `p_no_stop`, the probability that 49 consecutive random codons contain no stop (a 150-nt ORF needs ATG + 48 sense codons + stop; use 49 non-stop codons after ATG as an approximation).",
                 "about 0.094.",
                 "p_no_stop = ...",
                 "p_no_stop = (61 / 64) ** 49",
                 """assert abs(p_no_stop - (61 / 64) ** 49) < 1e-12
                 print(f"p = {p_no_stop:.3f}: with ~5000/3 ATG-like positions per strand, chance ORFs are expected")
                 print("Ex 3.3 passed")"""),
        """
        ## Interpretation questions
        1. getorf found 11 ORFs ≥ 150 nt, ten of them in UTR or on the reverse strand. Give two pieces of evidence (without the annotation) that the ORF at 70–384 is the real one.
        2. Why does ORFfinder ask whether to ignore nested ORFs?
        3. How would a Markov-chain coding score (Lecture 3) help rank these ORFs?

        ## Common mistakes
        - Counting the ORF length without the stop codon (getorf) vs with it (ORFfinder): check conventions.
        - Forgetting the reverse strand.
        - Treating every long ORF as a gene.

        ## Summary
        - Six frames, ATG to stop; a length cut-off removes most chance ORFs but not all.
        - The *CYCS* CDS is not the longest ORF: a reverse-strand ORF in the 3' UTR is longer. Length alone does not identify the gene.
        """,
    ])


# ============================================================================================ S04
def s04():
    return build(4, "A UniProtKB Protein Record and its Formats (P4)", 2, "Lecture L4", 120, [
        """
        ## Aim
        Read a Swiss-Prot entry line by line, download Durbin's six globins, and compute the composition and scores that Unit 2 builds on.

        ## The question
        What does UniProt know about human haemoglobin α (P69905), and how is that stored? Which parts of the entry matter for sequence analysis?

        ## Background
        The UniProtKB text format uses two-letter line codes: ID (name, status, length), AC (accessions), DE (names), GN (gene), OS/OC/OX (organism), RN–RL (references), CC (comments), DR (cross-references), KW (keywords), FT (features), SQ (sequence header), then the sequence and `//`. Swiss-Prot entries are reviewed by curators; TrEMBL entries are automatic.
        """,
        """
        ## Part A — on the website (about 45 min)
        1. Open **https://www.uniprot.org/uniprotkb/P69905/entry**. *What you should see:* HBA_HUMAN, Reviewed, 142 aa.
        2. Use **Download** to view Text, FASTA, JSON, XML and GFF. In GFF, find the features "Binding site" for haem.
        3. Search UniProtKB for `globin AND reviewed:true AND organism_id:9606` and note how many reviewed human globin entries there are.
        4. Retrieve the six Durbin globins in one FASTA: P69905, P68871, P02185, P02208, P02240, P02216 (ID mapping or the search `accession:P69905 OR accession:P68871 …`).
        """,
        "OBS",
        """
        ## Part B — parse the saved text entry
        The entry was downloaded on 11 December 2026 (entry version 220). Line codes are the first two characters of each line.
        """,
        ("code", '''
from collections import Counter
lines = open(DATA_DIR / "sequences" / "P69905_hba_human.txt").read().splitlines()
codes = Counter(l[:2] for l in lines if l.strip() and l != "//")
print(codes.most_common())
print(lines[0])
'''),
        Exercise("Ex 4.1", "★☆☆", "Accessions",
                 "Old accessions (merged entries) stay searchable as secondary accessions.",
                 "From the AC lines, store the list of accessions in `acc` (strip the ';'), and the primary accession in `primary`.",
                 "primary = 'P69905'.",
                 "acc = ...\nprimary = ...",
                 "acc = [a.strip() for l in lines if l.startswith('AC') for a in l[5:].split(';') if a.strip()]\nprimary = acc[0]",
                 """assert primary == "P69905" and "P01922" in acc
                 print(len(acc), "accessions; Ex 4.1 passed")"""),
        Exercise("Ex 4.2", "★★☆", "Sequence from the SQ block",
                 "The text format ends with the sequence in blocks of 10.",
                 "Rebuild the sequence from the lines after `SQ` (until `//`), removing spaces, into `hba`. Check its length against the ID line.",
                 "142 residues.",
                 "i = next(k for k, l in enumerate(lines) if l.startswith('SQ'))\nhba = ...",
                 "i = next(k for k, l in enumerate(lines) if l.startswith('SQ'))\nhba = ''.join(l.replace(' ', '') for l in lines[i + 1:] if l != '//')",
                 """assert len(hba) == 142 and hba.startswith("MVLSPADKTN")
                 print("Ex 4.2 passed")"""),
        Exercise("Ex 4.3", "★★☆", "Ungapped BLOSUM62 score",
                 "Lecture 4 scores an ungapped stretch of HBA against HBB.",
                 "Using BLOSUM62, score HBA residues 2–11 against HBB residues 3–12 (1-based) without gaps. Store the total in `score`.",
                 "18.",
                 "from Bio.Align import substitution_matrices\nB62 = substitution_matrices.load('BLOSUM62')\nfrom Bio import SeqIO\nhbb = str(list(SeqIO.parse(DATA_DIR / 'sequences' / 'globins_durbin6.fasta', 'fasta'))[1].seq)\nscore = ...",
                 "from Bio.Align import substitution_matrices\nB62 = substitution_matrices.load('BLOSUM62')\nfrom Bio import SeqIO\nhbb = str(list(SeqIO.parse(DATA_DIR / 'sequences' / 'globins_durbin6.fasta', 'fasta'))[1].seq)\nscore = sum(B62[a][b] for a, b in zip(hba[1:11], hbb[2:12]))",
                 """assert score == 18, "slices: hba[1:11] and hbb[2:12]"
                 print("Ex 4.3 passed")"""),
        ("code", '''
from Bio import SeqIO
for r in SeqIO.parse(DATA_DIR / "sequences" / "globins_durbin6.fasta", "fasta"):
    print(f"{r.id:24s} {len(r.seq):4d} aa  {r.description.split(' OS=')[0].split(' ', 1)[1]}")
'''),
        """
        ## Interpretation questions
        1. Which line codes would you need to rebuild a FASTA file? Which would you need to find the haem-binding residues?
        2. Why does P69905 list secondary accessions such as P01922?
        3. Why is "Reviewed" important when you build a training set (e.g. for a substitution matrix)?

        ## Common mistakes
        - Copying a TrEMBL entry when a Swiss-Prot entry exists.
        - Using the entry name (HBA_HUMAN) as if it were stable; the accession (P69905) is the stable identifier.

        ## Summary
        - UniProt text = line codes; FT and DR hold features and cross-references.
        - You now have the six Durbin globins used in Units 1–3.
        """,
    ])


# ============================================================================================ S05
def s05():
    return build(5, "Pairwise Alignment by Dynamic Programming and EMBOSS (A1)", 2, "Lectures L5–L7", 120, [
        """
        ## Aim
        Run EMBOSS Needle (global) and Water (local) on two globin pairs, then reproduce their scores with your own code and with Biopython.

        ## The question
        HBA vs HBB is an easy homologous pair; HBA vs LGB2 is in the twilight zone. How do global and local alignment, and the gap parameters, change what we see?

        ## Background
        Needle implements Needleman–Wunsch with affine gaps (Gotoh); Water implements Smith–Waterman. Both default to EBLOSUM62, gap open 10, gap extend 0.5, and do not penalise end gaps (Needle) — the details that decide whether your score matches theirs.
        """,
        """
        ## Part A — EMBOSS at EBI (about 50 min)
        1. Open **https://www.ebi.ac.uk/jdispatcher/psa/emboss_needle**. Paste UniProt P69905 and P68871 (or their FASTA), keep defaults (EBLOSUM62, open 10, extend 0.5). Submit.
        2. *What you should see:* Score 292.5, Identity 65/149 (43.6 %).
        3. Repeat with P69905 vs P02240 (LGB2). *What you should see:* Score 40.5, Identity 26/159 (16.4 %).
        4. Run **EMBOSS Water** on both pairs. *What you should see:* 293.5 (HBA/HBB) and 48.5 (HBA/LGB2).
        5. For HBA/LGB2, change gap open to 15 and then 5. Note the scores and the number of gaps.
        """,
        "OBS",
        """
        ## Part B — reproduce the numbers
        The four EMBOSS 6.6.0 reports from the data build are in `data/expected/`. First read their headers.
        """,
        ("code", '''
import re
def emboss_summary(name):
    txt = open(DATA_DIR / "expected" / name).read()
    get = lambda key: re.search(rf"# {key}:\\s+(.+)", txt).group(1).strip()
    return {"file": name, "score": float(get("Score")), "identity": get("Identity"), "gaps": get("Gaps")}
for n in ("needle_hba_hbb.txt", "needle_hba_lgb2.txt", "water_hba_hbb.txt", "water_hba_lgb2.txt"):
    print(emboss_summary(n))
'''),
        ("code", FASTA_READER + '''
from Bio.Align import PairwiseAligner, substitution_matrices
B62 = substitution_matrices.load("BLOSUM62")
g = read_fasta(DATA_DIR / "sequences" / "globins_durbin6.fasta")
names = list(g)
hba, hbb, lgb2 = g[names[0]], g[names[1]], g[names[4]]
'''),
        """
        ### Step 1 — Biopython with EMBOSS's settings
        `PairwiseAligner` uses scores, not penalties: open –10, extend –0.5. `end_gap_score = 0` makes end gaps free, as in Needle.
        """,
        Exercise("Ex 5.1", "★☆☆", "Match Needle with Biopython",
                 "Every tool number should be reproducible once you know its conventions.",
                 "Configure `al` (global, BLOSUM62, open –10, extend –0.5, free end gaps) and store the HBA/HBB and HBA/LGB2 scores in `s_hbb`, `s_lgb2`.",
                 "292.5 and 40.5.",
                 "al = PairwiseAligner()\n...\ns_hbb = ...\ns_lgb2 = ...",
                 "al = PairwiseAligner()\nal.substitution_matrix = B62; al.mode = 'global'\nal.open_gap_score = -10; al.extend_gap_score = -0.5; al.end_gap_score = 0\ns_hbb = al.score(hba, hbb)\ns_lgb2 = al.score(hba, lgb2)",
                 """assert (s_hbb, s_lgb2) == (emboss_summary("needle_hba_hbb.txt")["score"], emboss_summary("needle_hba_lgb2.txt")["score"])
                 print("Ex 5.1 passed")"""),
        """
        ### Step 2 — your own Gotoh
        The recurrence from Lecture 6 (Biopython convention, both gap scores negative): M from the diagonal of all three matrices plus s(x_i, y_j); X (x_i against a gap) opens from M or Y with o, extends X with e; Y symmetrically.
        """,
        Exercise("Ex 5.2", "★★★", "Local Gotoh (Water)",
                 "Water = Smith–Waterman with affine gaps.",
                 "Complete the M line of `local_gotoh` (a local alignment may start at any pair: include 0) and return the best M. Check against Water's HBA/HBB score.",
                 "293.5.",
                 """import numpy as np
                 NEG = float("-inf")
                 def local_gotoh(x, y, mat, o, e):
                     n, m = len(x), len(y)
                     M = np.full((n + 1, m + 1), NEG); X = np.full((n + 1, m + 1), NEG); Y = np.full((n + 1, m + 1), NEG)
                     best = 0.0
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             M[i, j] = ...
                             X[i, j] = max(M[i - 1, j] + o, X[i - 1, j] + e, Y[i - 1, j] + o)
                             Y[i, j] = max(M[i, j - 1] + o, Y[i, j - 1] + e, X[i, j - 1] + o)
                             best = max(best, M[i, j])
                     return best""",
                 """import numpy as np
                 NEG = float("-inf")
                 def local_gotoh(x, y, mat, o, e):
                     n, m = len(x), len(y)
                     M = np.full((n + 1, m + 1), NEG); X = np.full((n + 1, m + 1), NEG); Y = np.full((n + 1, m + 1), NEG)
                     best = 0.0
                     for i in range(1, n + 1):
                         for j in range(1, m + 1):
                             M[i, j] = mat[x[i - 1]][y[j - 1]] + max(0.0, M[i - 1, j - 1], X[i - 1, j - 1], Y[i - 1, j - 1])
                             X[i, j] = max(M[i - 1, j] + o, X[i - 1, j] + e, Y[i - 1, j] + o)
                             Y[i, j] = max(M[i, j - 1] + o, Y[i, j - 1] + e, X[i, j - 1] + o)
                             best = max(best, M[i, j])
                     return best""",
                 """assert local_gotoh(hba, hbb, B62, -10, -0.5) == emboss_summary("water_hba_hbb.txt")["score"]
                 assert local_gotoh(hba, lgb2, B62, -10, -0.5) == emboss_summary("water_hba_lgb2.txt")["score"]
                 print("Ex 5.2 passed: both Water scores reproduced")"""),
        """
        ### Step 3 — gap parameters
        Run the next cell to see how the HBA/LGB2 local score depends on the gap-open score.
        """,
        ("code", '''
for o in (-5, -10, -15):
    print(f"open {o:4d}, extend -0.5: local score {local_gotoh(hba, lgb2, B62, o, -0.5):6.1f}")
'''),
        """
        ## Interpretation questions
        1. Why is Water's HBA/HBB score (293.5) higher than Needle's (292.5)?
        2. HBA/LGB2 identity is 16.4 % in Needle but 18.4 % in Water. Why do the two numbers differ?
        3. Cheaper gaps always raise the score. Why is that not a reason to choose them?

        ## Common mistakes
        - Entering EMBOSS's positive penalties as positive scores in Biopython.
        - Forgetting that Needle does not charge end gaps.
        - Comparing identities computed over different denominators.

        ## Summary
        - EMBOSS Needle/Water = Gotoh global/local with stated conventions; you reproduced all four scores.
        - Twilight-zone alignments depend strongly on gap parameters.
        """,
    ])


# ============================================================================================ S06
def s06():
    return build(6, "Protein Database Search with BLASTp (P5)", 2, "Lectures L8–L10", 120, [
        """
        ## Aim
        Search Swiss-Prot with BLASTp for human haemoglobin α and lupin leghaemoglobin, and relate every number in the report — raw score, bit score, E-value, λ, K — to Lecture 10.

        ## The question
        BLAST finds hundreds of haemoglobins for HBA. Does a search with leghaemoglobin find the animal globins, and how confident is it?

        ## Background
        BLASTp: neighbourhood words (W = 3, threshold T), two-hit seeding, X-drop ungapped and gapped extension. Bit score S' = (λS – ln K)/ln 2; E ≈ m n 2^{–S'} with effective lengths.
        """,
        """
        ## Part A — NCBI BLASTp (about 50 min)
        1. Open **https://blast.ncbi.nlm.nih.gov/** → Protein BLAST. Query: `P69905`. Database: **UniProtKB/Swiss-Prot (swissprot)**.
        2. Algorithm parameters: max target sequences 100, expect 10, word size 3, matrix BLOSUM62, gap costs existence 11 extension 1, compositional adjustment off if you want numbers to match the saved run exactly.
        3. *What you should see:* the top hit is P69905 itself (bit score about 287, E about 1e-100); the list is all haemoglobins.
        4. Repeat with `P02240` (leghaemoglobin). Note where (if at all) animal globins appear and with what E-values.
        5. In each report open "Search summary" / "Statistics" and note λ, K and the database size.
        """,
        "OBS",
        """
        ## Part B — read the saved reports
        `blastp_hba_human_swissprot.xml` (BLASTP 2.18.0+, run through the NCBI URL API on 11 December 2026) is parsed with `Bio.Blast.NCBIXML`. The LGB2 report is read if present.
        """,
        ("code", '''
import math, re
from Bio.Blast import NCBIXML
def load_blast(tag):
    path = DATA_DIR / "expected" / f"blastp_{tag}_swissprot.xml"
    if not path.exists():
        print("no saved report for", tag); return None, None
    with open(path) as fh:
        rec = NCBIXML.read(fh)
    db_len = int(re.search(r"<Statistics_db-len>(\\d+)<", path.read_text()).group(1))
    return rec, db_len
hba_rec, db_len = load_blast("hba_human")
lam, K = hba_rec.ka_params[0], hba_rec.ka_params[1]
print(hba_rec.version, "| db", hba_rec.database, hba_rec.database_sequences, "sequences,", db_len, "letters")
print("lambda", lam, "K", K, "| hits", len(hba_rec.alignments))
for al in hba_rec.alignments[:5]:
    h = al.hsps[0]
    print(f"{al.accession:8s} S={h.score:5.0f} bits={h.bits:6.1f} E={h.expect:.2g} id={h.identities}/{h.align_length}")
'''),
        Exercise("Ex 6.1", "★☆☆", "Recompute bit scores",
                 "Bit scores remove λ and K so scores from different searches are comparable.",
                 "Write `bits(S)` = (λS – ln K)/ln 2 and store the largest absolute difference from BLAST's bits over all hits in `max_diff`.",
                 "below 0.1.",
                 "def bits(S):\n    return ...\nmax_diff = ...",
                 "def bits(S):\n    return (lam * S - math.log(K)) / math.log(2)\nmax_diff = max(abs(bits(a.hsps[0].score) - a.hsps[0].bits) for a in hba_rec.alignments)",
                 """assert max_diff < 0.1, "use lambda and K from ka_params"
                 print(f"max difference {max_diff:.3f} bits; Ex 6.1 passed")"""),
        Exercise("Ex 6.2", "★★☆", "E-value from the bit score",
                 "E ≈ m n 2^(–S'); BLAST uses slightly shorter effective lengths.",
                 "For the last hit in the list, compute the naive E with m = 142 and n = `db_len`; store in `E_naive`, and BLAST's value in `E_blast`.",
                 "compare the two numbers: they differ enormously (see the interpretation questions).",
                 "h = hba_rec.alignments[-1].hsps[0]\nE_naive = ...\nE_blast = ...",
                 "h = hba_rec.alignments[-1].hsps[0]\nE_naive = 142 * db_len * 2 ** (-h.bits)\nE_blast = h.expect",
                 """assert abs(E_naive - 142 * db_len * 2 ** (-h.bits)) <= 1e-12 * E_naive, "use 142 * db_len * 2 ** (-bits)"
                 print(f"naive {E_naive:.3g} vs BLAST {E_blast:.3g} (ratio {E_naive / E_blast:.1e}); Ex 6.2 passed")"""),
        Exercise("Ex 6.3", "★★☆", "Identity range of the hits",
                 "Are all 100 hits close relatives?",
                 "Store the lowest percent identity among the HBA hits in `min_id` (identities / align_length × 100).",
                 "a number between 0 and 100.",
                 "min_id = ...",
                 "min_id = min(100 * a.hsps[0].identities / a.hsps[0].align_length for a in hba_rec.alignments)",
                 """assert 0 < min_id < 100
                 print(f"lowest identity {min_id:.1f} %; Ex 6.3 passed")"""),
        ("code", '''
lgb_rec, _ = load_blast("lgb2_luplu")
if lgb_rec is not None:
    for al in lgb_rec.alignments:
        if any(t in al.hit_def for t in ("Hemoglobin subunit", "Myoglobin", "Globin")):
            h = al.hsps[0]
            print("first animal globin:", al.accession, al.hit_def[:60], f"bits {h.bits:.1f} E {h.expect:.2g}")
            break
    else:
        print("no animal globin among the", len(lgb_rec.alignments), "LGB2 hits")
    human = [al.accession for al in lgb_rec.alignments if "Homo sapiens" in al.hit_def]
    print("human proteins among the LGB2 hits:", human or "none")
'''),
        """
        ## Interpretation questions
        1. All 100 HBA hits have tiny E-values. Why does BLAST stop at 100?
        2. Your naive E from the bit score is about 10²⁰ times BLAST's printed E for these strong hits (for the weak LGB2 hits the factor is only 3–10). BLAST's bit scores matched yours exactly, so the difference is in how BLAST computes E (effective lengths, composition-based statistics). Look up "composition-based statistics" in the BLAST help and write two sentences on what it changes.
        3. Using your LGB2 search, how far down the list are the first animal globins, and what does that say about pairwise search in the twilight zone?
        4. Swiss-Prot will grow next year. What happens to the bit score and the E-value of the same hit?

        ## Common mistakes
        - Comparing raw scores across matrices or gap settings.
        - Reading E as a probability for large values (E = 5 means about five chance hits).
        - Forgetting compositional adjustment changes scores slightly between runs.

        ## Summary
        - Bit score = (λS – ln K)/ln 2; reproduced for every hit.
        - In the textbook model E depends on the search space (doubling the database doubles E); blastp's printed E-values include further corrections.
        """,
    ])


# ============================================================================================ S07
def s07():
    return build(7, "Database Search with the FASTA Program and Shuffle Statistics (P6)", 2, "Lectures L8, L10–L11", 120, [
        """
        ## Aim
        Run FASTA and SSEARCH, compare their hit lists with a heuristic vs exact search, and estimate significance by shuffling.

        ## The question
        Leghaemoglobin (LGB2) against the 90-sequence course library (73 Pfam globin domains, 9 human globins, 8 non-globin controls): does the k-tuple heuristic of FASTA miss globins that the full Smith–Waterman of SSEARCH finds?

        ## Background
        FASTA (ktup 2 for proteins) finds diagonals with many k-tuple hits and runs banded Smith–Waterman around them; SSEARCH runs full Smith–Waterman. Both estimate E-values from the score distribution of the unrelated sequences in the search. `ssearch36 -k 1000` aligns one pair and 1000 shuffles of the second sequence (formerly PRSS).
        """,
        """
        ## Part A — FASTA at EBI (about 45 min)
        1. Open **https://www.ebi.ac.uk/jdispatcher/sss/fasta** (protein). Query: UniProt `P02240`. Database: UniProtKB/Swiss-Prot. Defaults (BLOSUM50, ktup 2). Submit.
        2. *What you should see:* plant leghaemoglobins and non-symbiotic plant haemoglobins at the top.
        3. Syllabus wording ("a nucleotide sequence"): run **FASTA (nucleotide)** with `NM_018947` against ENA coding sequences (or "EMBL standard"); note the top hits' organisms.
        4. Open **SSEARCH** (same page family) with P02240 against Swiss-Prot and compare the first 20 hits with FASTA's.
        """,
        "OBS",
        """
        ## Part B — compare the saved local runs
        FASTA36/SSEARCH36 version 36.3.8i, `-m 8C` (BLAST-like tabular): query, subject, % identity, alignment length, mismatches, gap opens, q.start, q.end, s.start, s.end, E-value, bit score.
        """,
        ("code", '''
def read_m8(name):
    hits = {}
    for line in open(DATA_DIR / "expected" / name):
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\\n").split("\\t")
        hits.setdefault(f[1], (float(f[2]), float(f[10]), float(f[11])))   # keep the best HSP per subject
    return hits
fasta = read_m8("fasta36_lgb2_vs_course_library.m8")
ssearch = read_m8("ssearch36_lgb2_vs_course_library.m8")
print(len(fasta), "FASTA subjects,", len(ssearch), "SSEARCH subjects (E <= 10)")
CONTROLS = ("CYC_HUMAN", "LYSC_HUMAN", "INS_HUMAN", "CALM1_HUMAN", "THIO_HUMAN", "RNAS1_BOVIN", "GFP_AEQVI", "LYSC_CHICK")
'''),
        Exercise("Ex 7.1", "★★☆", "Significant hits in each search",
                 "A search is judged by what it finds at a strict threshold.",
                 "Store in `sig_fasta` and `sig_ssearch` the sets of subjects with E < 0.001.",
                 "two sets.",
                 "sig_fasta = ...\nsig_ssearch = ...",
                 "sig_fasta = {s for s, v in fasta.items() if v[1] < 1e-3}\nsig_ssearch = {s for s, v in ssearch.items() if v[1] < 1e-3}",
                 """assert sig_fasta == {s for s, v in fasta.items() if v[1] < 1e-3}
                 assert not any(c in s for s in sig_fasta | sig_ssearch for c in CONTROLS), "no control protein should be significant"
                 print(len(sig_fasta), "FASTA vs", len(sig_ssearch), "SSEARCH significant hits")
                 print("only SSEARCH:", sorted(sig_ssearch - sig_fasta)[:10])
                 print("Ex 7.1 passed")"""),
        Exercise("Ex 7.2", "★★☆", "Where is human HBA?",
                 "HBA is a distant relative of LGB2 (Lecture 11).",
                 "Find the key containing 'HBA_HUMAN' in `ssearch` and store its E-value in `e_hba` (None if absent).",
                 "a number above 0.001 or None.",
                 "e_hba = ...",
                 "key = next((s for s in ssearch if 'HBA_HUMAN' in s), None)\ne_hba = ssearch[key][1] if key else None",
                 """key = next((s for s in ssearch if "HBA_HUMAN" in s), None)
                 assert e_hba == (ssearch[key][1] if key else None)
                 print("SSEARCH E-value of HBA_HUMAN:", e_hba); print("Ex 7.2 passed")"""),
        """
        ### Shuffle statistics for one pair
        The saved `ssearch36 -k 1000` output for HBA vs LGB2 reports the fitted λ, K and the statistics of the observed score.
        """,
        ("code", '''
for line in open(DATA_DIR / "expected" / "ssearch36_shuffle_hba_lgb2.txt"):
    if "Statistics:" in line or "s-w opt" in line or "Smith-Waterman score" in line:
        print(line.rstrip())
'''),
        Exercise("Ex 7.3", "★★☆", "From E(1) to a probability",
                 "SSEARCH's E(1) is the expected number of shuffles scoring this high in one comparison.",
                 "Compute `p` = 1 – exp(–0.032) and say whether it passes P < 0.01 (`passes` = True/False).",
                 "p ≈ 0.031, passes = False.",
                 "import math\np = ...\npasses = ...",
                 "import math\np = 1 - math.exp(-0.032)\npasses = p < 0.01",
                 """assert abs(p - 0.0315) < 1e-3 and passes is False
                 print("Ex 7.3 passed")"""),
        """
        ## Interpretation questions
        1. Which globins did SSEARCH find significantly but FASTA did not? Why might ktup = 2 miss them?
        2. FASTA estimates E-values from the library itself. Why is a 90-sequence library a poor basis for that estimate?
        3. Your U02_C5 notebook gave P ≈ 0.05 with 200 shuffles under BLOSUM62; SSEARCH gave E(1) = 0.032 under BLOSUM50. Do they agree?

        ## Common mistakes
        - Treating FASTA's and BLAST's E-values as identical; both estimate the same quantity by different methods.
        - Concluding "not homologous" from a non-significant score: absence of evidence is not evidence of absence.

        ## Summary
        - Heuristic (FASTA) vs exact (SSEARCH) search differ at the low-similarity end.
        - Shuffle statistics give the same weak verdict for HBA vs LGB2.
        """,
    ])


# ============================================================================================ S08
def s08():
    return build(8, "Deriving Substitution Scores from Alignments (A2)", 2, "Lecture L12", 120, [
        """
        ## Aim
        Carry out the BLOSUM recipe step by step on the Pfam globin seed alignment and compare the result with BLOSUM62.

        ## The question
        Is BLOSUM62 a good matrix for globins, or would a globin-specific matrix look different?

        ## Background
        BLOSUM: cluster sequences above L % identity (each cluster weight 1), count weighted residue pairs per column between clusters, q_ab = pair frequency, p_a = q_aa + Σ_{b≠a} q_ab/2, e_aa = p_a², e_ab = 2 p_a p_b, s = round(2 log₂ q/e).
        """,
        """
        ## Part A — look at the alignment (about 40 min)
        1. Open **https://www.ebi.ac.uk/interpro/entry/pfam/PF00042/** → "Alignment" → seed. *What you should see:* 73 sequences (Pfam release used in December 2026).
        2. Load the seed into **Jalview** (or Jalview online) and colour by "Clustal". Find the column with the conserved proximal histidine.
        3. In Jalview, use "Calculate → Sort by pairwise identity" and note the most similar pair.
        """,
        "OBS",
        ("code", '''
import math
from collections import Counter
from Bio import AlignIO
from Bio.Align import substitution_matrices
B62 = substitution_matrices.load("BLOSUM62")
seed = AlignIO.read(DATA_DIR / "alignments" / "pf00042_globin_seed.sto", "stockholm")
rows = [str(r.seq).upper().replace(".", "-") for r in seed]
AA = "ARNDCQEGHILKMFPSTWYV"
print(len(rows), "sequences x", len(rows[0]), "columns")
'''),
        """
        ### Step 1 — percent identity and clustering
        Identity of two aligned rows = identical residue pairs / pairs where both have a residue. Single-linkage clustering at 62 %: any two rows ≥ 62 % identical end up in the same cluster.
        """,
        Exercise("Ex 8.1", "★★☆", "Pairwise identity",
                 "Clustering needs identities between all pairs of rows.",
                 "Complete `identity(a, b)` (ignore columns where either row has a gap or a non-standard residue).",
                 "a fraction between 0 and 1; identity(row, row) = 1.",
                 "def identity(a, b):\n    pairs = ...\n    return ...",
                 "def identity(a, b):\n    pairs = [(x, y) for x, y in zip(a, b) if x in AA and y in AA]\n    return sum(x == y for x, y in pairs) / len(pairs) if pairs else 0.0",
                 """assert identity(rows[0], rows[0]) == 1.0
                 assert identity("AC-D", "AE-D") == 2 / 3
                 print("Ex 8.1 passed")"""),
        ("code", '''
n = len(rows)
parent = list(range(n))
def find(i):
    while parent[i] != i:
        i = parent[i]
    return i
for i in range(n):
    for j in range(i + 1, n):
        if identity(rows[i], rows[j]) >= 0.62:
            parent[find(i)] = find(j)
clusters = Counter(find(i) for i in range(n))
print(len(clusters), "clusters; sizes:", sorted(clusters.values(), reverse=True)[:10])
'''),
        """
        **What the code does.** `parent` is a union–find structure: `find(i)` follows parents to the cluster representative, and joining two rows points one representative at the other. Students who took Data Structures in C will recognise it.

        ### Step 2 — weighted pair counts and log-odds
        """,
        Exercise("Ex 8.2", "★★★", "Count weighted pairs",
                 "Each cluster contributes weight 1 in total.",
                 "Fill `pair` (dict (a, b) sorted → weighted count) over all columns, for rows in different clusters, with weight w_i w_j, w = 1/cluster size.",
                 "the I–L pair is among the most frequent non-identical pairs.",
                 """cid = [find(i) for i in range(n)]
                 w = [1 / clusters[c] for c in cid]
                 pair = {}
                 for col in range(len(rows[0])):
                     for i in range(n):
                         a = rows[i][col]
                         if a not in AA:
                             continue
                         for j in range(i + 1, n):
                             b = rows[j][col]
                             if b in AA and cid[i] != cid[j]:
                                 key = tuple(sorted((a, b)))
                                 ...""",
                 """cid = [find(i) for i in range(n)]
                 w = [1 / clusters[c] for c in cid]
                 pair = {}
                 for col in range(len(rows[0])):
                     for i in range(n):
                         a = rows[i][col]
                         if a not in AA:
                             continue
                         for j in range(i + 1, n):
                             b = rows[j][col]
                             if b in AA and cid[i] != cid[j]:
                                 key = tuple(sorted((a, b)))
                                 pair[key] = pair.get(key, 0.0) + w[i] * w[j]""",
                 """assert len(pair) == 210, "all 210 unordered residue pairs should be observed"
                 print("Ex 8.2 passed")"""),
        ("code", '''
total = sum(pair.values())
q = {k: v / total for k, v in pair.items()}
p = {a: 0.0 for a in AA}
for (a, b), v in q.items():
    p[a] += v / 2; p[b] += v / 2
score = {}
for (a, b), v in q.items():
    e = p[a] * p[b] if a == b else 2 * p[a] * p[b]
    score[(a, b)] = round(2 * math.log2(v / e))
import numpy as np
xs = [B62[a][b] for (a, b) in score]; ys = list(score.values())
print("correlation with BLOSUM62:", round(np.corrcoef(xs, ys)[0, 1], 2))
for k in (("W", "W"), ("I", "L"), ("C", "W"), ("H", "H")):
    print(k, "globin", score[k], "| BLOSUM62", int(B62[k[0]][k[1]]))
'''),
        """
        ## Interpretation questions
        1. Why does the globin matrix give C–W a much lower score than BLOSUM62?
        2. Which clustering threshold would make a matrix for closer relatives: 80 % or 45 %?
        3. Would you use your globin matrix to search for new globins? Why might a profile HMM be better?

        ## Common mistakes
        - Comparing rows within a cluster (inflates identities).
        - Using e_ab = p_a p_b for a ≠ b (forgets that (a, b) and (b, a) are pooled).

        ## Summary
        - You reproduced the BLOSUM recipe on real data; correlation with BLOSUM62 ≈ 0.84.
        - Family-specific matrices are noisy for rare residues.
        """,
    ])


# ============================================================================================ S09
def s09():
    return build(9, "Multiple Sequence Alignment with Clustal and MUSCLE (P7)", 3, "Lectures L13–L15", 120, [
        """
        ## Aim
        Align the nine human globins with Clustal Omega and MUSCLE (and ClustalW 2.1, the program named in the syllabus), compare the alignments, and mark the conserved haem-pocket columns.

        ## The question
        Do three programs agree on the alignment of α, β, δ, γ, ε, ζ globins, myoglobin, neuroglobin and cytoglobin? Where do they disagree?

        ## Background
        All three are progressive aligners (distances → guide tree → profile merges); MUSCLE adds iterative refinement and Clustal Omega aligns HMM profiles. ClustalW2's EBI web form has been retired; ClustalW 2.1 (2010) still runs locally and was run once in the data build.
        """,
        """
        ## Part A — EBI Job Dispatcher (about 50 min)
        1. Get the nine sequences (UniProt: P69905, P68871, P02042, P69891, P02100, P02008, P02144, Q9NPG2, Q8WWM9) as one FASTA file.
        2. **Clustal Omega**: https://www.ebi.ac.uk/jdispatcher/msa/clustalo — output format ClustalW with character counts. Submit; download the alignment and the guide tree.
        3. **MUSCLE**: https://www.ebi.ac.uk/jdispatcher/msa/muscle — same input.
        4. Open both in Jalview; colour by percentage identity. *What you should see:* the haemoglobins align almost without gaps; neuroglobin and cytoglobin bring gaps and extensions (cytoglobin has extra N- and C-terminal residues).
        """,
        "OBS",
        ("code", '''
from Bio import AlignIO, Phylo
from Bio.Align import substitution_matrices
B62 = substitution_matrices.load("BLOSUM62")
tools = {"Clustal Omega 1.2.4": ("clustalo_human_globins.aln", "clustal"),
         "ClustalW 2.1": ("clustalw2_human_globins.aln", "clustal"),
         "MUSCLE 5": ("muscle_human_globins.afa", "fasta")}
alns = {}
for t, (f, fmt) in tools.items():
    a = AlignIO.read(DATA_DIR / "expected" / f, fmt)
    alns[t] = {r.id.split("|")[-1]: str(r.seq) for r in a}
    print(f"{t:20s} {a.get_alignment_length()} columns")
'''),
        Exercise("Ex 9.1", "★★☆", "Sum-of-pairs score",
                 "One yardstick to compare the three alignments (Lecture 13).",
                 "Write `sp(rows)` with BLOSUM62, –8 for residue–gap, 0 for gap–gap; store the scores in dict `sps` (tool → score).",
                 "4689, 5117, 5014.",
                 "def sp(rows):\n    ...\nsps = {t: sp(list(r.values())) for t, r in alns.items()}",
                 "def sp(rows):\n    tot = 0\n    for c in range(len(rows[0])):\n        col = [r[c] for r in rows]\n        for i in range(len(col)):\n            for j in range(i + 1, len(col)):\n                a, b = col[i], col[j]\n                tot += 0 if a == b == '-' else (-8 if '-' in (a, b) else B62[a][b])\n    return tot\nsps = {t: sp(list(r.values())) for t, r in alns.items()}",
                 """assert [round(v) for v in sps.values()] == [4689, 5117, 5014], "gap-gap 0, residue-gap -8"
                 print(sps); print("Ex 9.1 passed")"""),
        Exercise("Ex 9.2", "★★☆", "Invariant columns",
                 "Columns identical in all nine globins mark structural or functional constraints.",
                 "For the Clustal Omega alignment, store in `inv` the string of residues in columns with no gap and a single residue type.",
                 "'WGRPFHVHF'.",
                 "rows = list(alns['Clustal Omega 1.2.4'].values())\ninv = ...",
                 "rows = list(alns['Clustal Omega 1.2.4'].values())\ninv = ''.join(rows[0][c] for c in range(len(rows[0])) if len({r[c] for r in rows}) == 1 and rows[0][c] != '-')",
                 """assert inv == "WGRPFHVHF"
                 print("Ex 9.2 passed")"""),
        Exercise("Ex 9.3", "★★★", "Do the tools agree on HBA vs HBB?",
                 "The induced pairwise alignment can differ between MSAs.",
                 "For each tool, list the (HBA position, HBB position) pairs aligned in the same column (residue positions counted from 1). Store in `agree` the fraction of Clustal Omega's pairs also present in MUSCLE's.",
                 "a fraction close to 1.",
                 "def induced(a, b):\n    ...\nagree = ...",
                 "def induced(a, b):\n    out, i, j = set(), 0, 0\n    for x, y in zip(a, b):\n        i += x != '-'; j += y != '-'\n        if x != '-' and y != '-':\n            out.add((i, j))\n    return out\nco = induced(alns['Clustal Omega 1.2.4']['HBA_HUMAN'], alns['Clustal Omega 1.2.4']['HBB_HUMAN'])\nmu = induced(alns['MUSCLE 5']['HBA_HUMAN'], alns['MUSCLE 5']['HBB_HUMAN'])\nagree = len(co & mu) / len(co)",
                 """assert 0.5 < agree <= 1.0
                 print(f"{agree:.1%} of Clustal Omega's HBA-HBB pairs are also in MUSCLE's; Ex 9.3 passed")"""),
        ("code", '''
for t, f in (("ClustalW 2.1", "clustalw2_human_globins.dnd"), ("Clustal Omega 1.2.4", "clustalo_human_globins.dnd")):
    print(t); Phylo.draw_ascii(Phylo.read(DATA_DIR / "expected" / f, "newick"))
'''),
        """
        ## Interpretation questions
        1. ClustalW has the highest SP score here. Does that make it the best alignment? What would you use to judge?
        2. The two invariant histidines are the distal (E7) and proximal (F8) haem ligands. Why are they invariant even in neuroglobin and cytoglobin?
        3. Compare the guide trees: do they group the haemoglobins in the same way?

        ## Common mistakes
        - Reading a guide tree as a phylogeny.
        - Comparing SP scores of alignments of different sequence sets.

        ## Summary
        - Three tools, three alignments; they agree in the core and differ near gaps and termini.
        - SP and invariant columns are quick quantitative checks.
        """,
    ])


# ============================================================================================ S10
def s10():
    return build(10, "Profile HMMs with HMMER (A3)", 3, "Lectures L16–L19", 120, [
        """
        ## Aim
        Build a profile HMM from the Pfam globin seed with `hmmbuild`, search the course library with `hmmsearch`, and read the model file and the hit table.

        ## The question
        Pairwise search found leghaemoglobin only weakly related to HBA. Does a profile built from 73 globins find every globin and no control protein?

        ## Background
        A profile HMM has match, insert and delete states for each consensus column; scores are log-odds (bits) against a background model; HMMER3 uses the forward algorithm and reports E-values.
        """,
        """
        ## Part A — HMMER web server (about 40 min)
        1. Open **https://www.ebi.ac.uk/Tools/hmmer/** → *hmmsearch*. Paste the Pfam PF00042 seed (Stockholm) or use the Pfam model `Globin`; database: Swiss-Prot. Submit.
        2. *What you should see:* thousands of globin hits with E-values far below 1e-10.
        3. Use *phmmer* with P02240 (LGB2) against Swiss-Prot and compare the E-value of HBA_HUMAN with your BLAST result from S06.
        4. Command line (if installed): `hmmbuild globin.hmm pf00042_globin_seed.sto`; `hmmsearch --tblout hits.tbl globin.hmm course_search_library.fasta`.
        """,
        "OBS",
        ("code", '''
hmm_lines = open(DATA_DIR / "expected" / "globin_pf00042_seed.hmm").read().splitlines()
header = {}
for l in hmm_lines:
    if l.startswith("HMM "):
        break
    key = l.split()[0]
    header[key] = l[6:].strip()
for k in ("NAME", "ACC", "LENG", "NSEQ", "EFFN", "GA"):
    print(f"{k:5s} {header.get(k)}")
'''),
        """
        **Reading the header.** LENG = match states; NSEQ = sequences in the seed; EFFN = effective number of sequences after weighting (73 sequences count as about 6.3 independent ones); GA = Pfam's gathering threshold in bits.
        """,
        ("code", '''
def read_tbl(name):
    hits = []
    for l in open(DATA_DIR / "expected" / name):
        if l.startswith("#"):
            continue
        f = l.split()
        hits.append({"target": f[0], "evalue": float(f[4]), "bits": float(f[5])})
    return hits
lib = read_tbl("hmmsearch_globin_vs_course_library.tbl")
six = read_tbl("hmmsearch_globin_vs_durbin6.tbl")
for h in six:
    print(f"{h['target']:22s} {h['bits']:6.1f} bits  E {h['evalue']:.1e}")
'''),
        Exercise("Ex 10.1", "★☆☆", "Model length",
                 "Match states correspond to consensus columns.",
                 "Store LENG as an int in `L` and the number of seed columns that are NOT match states in `n_insert_cols` (the seed has 141 columns).",
                 "117 and 24.",
                 "L = ...\nn_insert_cols = ...",
                 "L = int(header['LENG'])\nn_insert_cols = 141 - L",
                 """assert (L, n_insert_cols) == (117, 24)
                 print("Ex 10.1 passed")"""),
        Exercise("Ex 10.2", "★★☆", "Library search: sensitivity and specificity",
                 "The library holds 82 globins and 8 controls.",
                 "Store in `n_hits` the number of library hits, in `n_controls` how many are control proteins, and in `worst` the largest E-value among the hits.",
                 "82, 0, and a small E-value.",
                 "CONTROLS = ('CYC_HUMAN', 'LYSC_HUMAN', 'INS_HUMAN', 'CALM1_HUMAN', 'THIO_HUMAN', 'RNAS1_BOVIN', 'GFP_AEQVI', 'LYSC_CHICK')\nn_hits = ...\nn_controls = ...\nworst = ...",
                 "CONTROLS = ('CYC_HUMAN', 'LYSC_HUMAN', 'INS_HUMAN', 'CALM1_HUMAN', 'THIO_HUMAN', 'RNAS1_BOVIN', 'GFP_AEQVI', 'LYSC_CHICK')\nn_hits = len(lib)\nn_controls = sum(any(c in h['target'] for c in CONTROLS) for h in lib)\nworst = max(h['evalue'] for h in lib)",
                 """assert n_hits == 82 and n_controls == 0
                 print(f"worst E-value among hits: {worst:.1e}; Ex 10.2 passed")"""),
        Exercise("Ex 10.3", "★★☆", "From pairwise to profile",
                 "LGB2's significance against HBA rose dramatically with a profile.",
                 "Store LGB2's E-value from `six` in `e_profile`, and compute `orders` = log10(0.032 / e_profile), the number of orders of magnitude gained over SSEARCH's pairwise E(1).",
                 "about 26 orders of magnitude.",
                 "import math\ne_profile = ...\norders = ...",
                 "import math\ne_profile = next(h['evalue'] for h in six if 'LGB2' in h['target'])\norders = math.log10(0.032 / e_profile)",
                 """assert 25 < orders < 28
                 print(f"{orders:.1f} orders of magnitude; Ex 10.3 passed")"""),
        """
        ## Interpretation questions
        1. EFFN is about 6.3 for 73 sequences. Why does HMMER down-weight the seed?
        2. Why do HBA and HBB score highest even though the seed has many plant and invertebrate globins?
        3. Your own Viterbi model in U03_C4 ranked the globins similarly but with lower scores. Name two things HMMER does that your model does not.

        ## Common mistakes
        - Comparing HMMER bit scores between models of different length without E-values.
        - Building a model from an unweighted, redundant alignment.

        ## Summary
        - A profile HMM from 73 globins finds all 82 library globins and none of the 8 controls.
        - LGB2: E 0.032 pairwise → 3.4e-28 with the profile.
        """,
    ])


# ============================================================================================ S11
def s11():
    return build(11, "Distance Trees and Neighbour Joining (A4)", 4, "Lectures L20–L22", 120, [
        """
        ## Aim
        Build a cytochrome c tree by hand-coded distances and neighbour joining, check it against Biopython, root it on an outgroup and display it.

        ## The question
        Does a distance tree of 19 cytochromes c recover the familiar groups — primates, mammals, vertebrates, animals, fungi, plants?

        ## Background
        p-distance → Kimura protein correction → NJ (Q criterion) → unrooted tree; rooting with *Euglena* as outgroup for display only.
        """,
        """
        ## Part A — tools (about 40 min)
        1. Load `data/alignments/cytc_orthologues_clustalo.afa` into Jalview. Calculate → Tree → Neighbour Joining using BLOSUM62. Note which taxa group with the rattlesnake (CYC_CROAT).
        2. Export the tree as Newick and upload it to **iTOL** (https://itol.embl.de) to draw it with *Euglena* as root.
        3. *What you should see:* primates together; insects together; fungi and plants mixed in places (a short protein carries little deep signal).
        """,
        "OBS",
        ("code", FASTA_READER + '''
import math, io
from Bio import Phylo
cyt = read_fasta(DATA_DIR / "alignments" / "cytc_orthologues_clustalo.afa")
names = list(cyt)
print(len(names), "sequences,", len(cyt[names[0]]), "columns")
'''),
        Exercise("Ex 11.1", "★☆☆", "Distance matrix",
                 "Distances are the input of NJ.",
                 "Fill `D` (list of lists) with Kimura distances d = –ln(1 – p – 0.2p²), p computed over columns where neither sequence has a gap.",
                 "D symmetric with zeros on the diagonal; human–yeast ≈ 0.516.",
                 "def p_dist(a, b):\n    ...\nD = ...",
                 "def p_dist(a, b):\n    pr = [(x, y) for x, y in zip(a, b) if x != '-' and y != '-']\n    return sum(x != y for x, y in pr) / len(pr)\nD = [[0.0 if a == b else -math.log(1 - p_dist(cyt[a], cyt[b]) - 0.2 * p_dist(cyt[a], cyt[b]) ** 2) for b in names] for a in names]",
                 """i, j = names.index("CYC_HUMAN"), names.index("CYC1_YEAST")
                 assert abs(D[i][j] - 0.5164) < 1e-3 and D[j][i] == D[i][j]
                 print("Ex 11.1 passed")"""),
        Exercise("Ex 11.2", "★★☆", "The first NJ join",
                 "NJ picks the pair minimising Q, not the smallest distance.",
                 "Compute r_i, then Q(i, j) = (n–2) d_ij – r_i – r_j for all pairs; store the first pair joined as a sorted tuple of names in `first`.",
                 "two names.",
                 "n = len(names)\nr = ...\nfirst = ...",
                 "n = len(names)\nr = [sum(row) for row in D]\nbest = min(((n - 2) * D[i][j] - r[i] - r[j], i, j) for i in range(n) for j in range(i + 1, n))\nfirst = tuple(sorted((names[best[1]], names[best[2]])))",
                 """n = len(names); rr = [sum(row) for row in D]
                 qmin = min((n - 2) * D[i][j] - rr[i] - rr[j] for i in range(n) for j in range(i + 1, n))
                 i, j = names.index(first[0]), names.index(first[1])
                 assert abs((n - 2) * D[i][j] - rr[i] - rr[j] - qmin) < 1e-9
                 print("first join:", first); print("Ex 11.2 passed")"""),
        ("code", '''
from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor
lower = [[D[i][j] for j in range(i + 1)] for i in range(len(names))]
nj = DistanceTreeConstructor().nj(DistanceMatrix(names, lower))
nj.root_with_outgroup("CYC_EUGGR"); nj.ladderize()
Phylo.draw_ascii(nj)
'''),
        Exercise("Ex 11.3", "★★☆", "Is a clade present?",
                 "Reading a tree means reading its clades.",
                 "Store True/False in `primates` (is there a clade of exactly CYC_HUMAN and CYC_MACMU?) and in `mammals` (a clade containing exactly the seven mammals CYC_HUMAN, CYC_MACMU, CYC_HORSE, CYC_BOVIN, CYC_CANLF, CYC_RABIT, CYC_MOUSE?).",
                 "primates True; check what you get for mammals.",
                 "clades = [set(t.name for t in c.get_terminals()) for c in nj.find_clades() if not c.is_terminal()]\nprimates = ...\nmammals = ...",
                 "clades = [set(t.name for t in c.get_terminals()) for c in nj.find_clades() if not c.is_terminal()]\nprimates = {'CYC_HUMAN', 'CYC_MACMU'} in clades\nmammals = {'CYC_HUMAN', 'CYC_MACMU', 'CYC_HORSE', 'CYC_BOVIN', 'CYC_CANLF', 'CYC_RABIT', 'CYC_MOUSE'} in clades",
                 """clades = [set(t.name for t in c.get_terminals()) for c in nj.find_clades() if not c.is_terminal()]
                 assert primates is True and mammals == ({"CYC_HUMAN", "CYC_MACMU", "CYC_HORSE", "CYC_BOVIN", "CYC_CANLF", "CYC_RABIT", "CYC_MOUSE"} in clades)
                 print("mammals form a clade:", mammals); print("Ex 11.3 passed")"""),
        """
        ## Interpretation questions
        1. If the mammals do not form a clade, which taxon breaks them up, and why might that happen with cytochrome c?
        2. Why is the root placed on *Euglena* only "for display"?
        3. Would UPGMA give the same tree? Which assumption would it add?

        ## Common mistakes
        - Rooting at the midpoint and then reading the root as the ancestor of all life.
        - Using raw p-distances for distant pairs.

        ## Summary
        - Distances → NJ gives an unrooted tree identical to Biopython's NJ.
        - Short proteins carry limited signal: some expected clades are broken.
        """,
    ])


# ============================================================================================ S12
def s12():
    return build(12, "Phylogenetic Analysis with PhyML (P9)", 4, "Lectures L23–L24", 120, [
        """
        ## Aim
        Run a maximum-likelihood analysis with PhyML (LG model, 100 bootstraps), read its output, and compare the ML tree with the NJ tree.

        ## The question
        Which cytochrome c relationships are supported by bootstrap, and where do ML and NJ disagree?

        ## Background
        PhyML searches tree space for the maximum likelihood under a substitution model (LG with gamma rates here), then repeats the analysis on bootstrap replicates and writes the support of each branch as a label.
        """,
        """
        ## Part A — PhyML server (about 50 min)
        1. Open **http://www.atgc-montpellier.fr/phyml/** (if it is down, use **https://ngphylogeny.fr** → PhyML, or a local `phyml`).
        2. Upload `data/expected/cytc_orthologues.phy` (PHYLIP). Data type: amino acids; model: **LG**; branch support: **bootstrap, 100**; leave the rest at defaults.
        3. *What you should see:* a log-likelihood near –1756.7 and a tree with support values; the run takes a few minutes.
        4. Download the tree and the statistics file.
        """,
        "OBS",
        ("code", '''
import re, io
from Bio import Phylo
stats = open(DATA_DIR / "expected" / "cytc_phyml_stats.txt").read()
for key in ("Model of amino acids substitution", "Number of taxa", "Log-likelihood", "Parsimony", "Tree size", "Version"):
    m = re.search(rf"\\. {key}:\\s+(.+)", stats)
    print(f"{key:35s} {m.group(1).strip() if m else '-'}")
ml = Phylo.read(DATA_DIR / "expected" / "cytc_phyml_tree.txt", "newick")
ml.root_with_outgroup("CYC_EUGGR"); ml.ladderize()
Phylo.draw_ascii(ml)
'''),
        Exercise("Ex 12.1", "★☆☆", "Read the log-likelihood",
                 "Log-likelihoods compare models or trees on the same data.",
                 "Store the log-likelihood as a float in `lnL`.",
                 "about –1756.74.",
                 "lnL = ...",
                 "lnL = float(re.search(r'\\. Log-likelihood:\\s+(\\S+)', stats).group(1))",
                 """assert abs(lnL + 1756.737) < 0.01
                 print("Ex 12.1 passed")"""),
        Exercise("Ex 12.2", "★★☆", "Support values",
                 "Bootstrap support is stored as the confidence of internal nodes.",
                 "Store the list of support values in `sup` and the number ≥ 70 in `n_strong`.",
                 "16 values for 19 taxa (an unrooted binary tree has n – 3 internal branches).",
                 "sup = ...\nn_strong = ...",
                 "sup = [c.confidence for c in ml.get_nonterminals() if c.confidence is not None]\nn_strong = sum(s >= 70 for s in sup)",
                 """assert len(sup) >= 15 and n_strong == sum(s >= 70 for s in sup)
                 print(len(sup), "supported branches,", n_strong, ">= 70"); print("Ex 12.2 passed")"""),
        Exercise("Ex 12.3", "★★★", "Robinson–Foulds distance to NJ",
                 "How different are the ML and NJ topologies?",
                 "Complete `splits(tree)` returning the set of frozensets of leaf names on the side of each internal branch that does not contain CYC_EUGGR (excluding trivial splits). Compute `rf` between `ml` and the NJ tree built in the cell provided.",
                 "6.",
                 """import math
                 from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor
                 lines = open(DATA_DIR / "alignments" / "cytc_orthologues_clustalo.afa").read().split(">")[1:]
                 cyt = {b.split("\\n")[0].split()[0]: "".join(b.split("\\n")[1:]) for b in lines}
                 names = list(cyt)
                 def kd(a, b):
                     pr = [(x, y) for x, y in zip(a, b) if x != "-" and y != "-"]
                     p = sum(x != y for x, y in pr) / len(pr)
                     return -math.log(1 - p - 0.2 * p * p)
                 lower = [[0.0 if i == j else kd(cyt[names[i]], cyt[names[j]]) for j in range(i + 1)] for i in range(len(names))]
                 nj = DistanceTreeConstructor().nj(DistanceMatrix(names, lower))
                 def splits(tree):
                     allv = {t.name for t in tree.get_terminals()}
                     out = set()
                     for c in tree.get_nonterminals():
                         side = ...      # leaf names under c; flip to the complement if it contains CYC_EUGGR
                         if 1 < len(side) < len(allv) - 1:
                             out.add(frozenset(side))
                     return out
                 rf = ...""",
                 """import math
                 from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor
                 lines = open(DATA_DIR / "alignments" / "cytc_orthologues_clustalo.afa").read().split(">")[1:]
                 cyt = {b.split("\\n")[0].split()[0]: "".join(b.split("\\n")[1:]) for b in lines}
                 names = list(cyt)
                 def kd(a, b):
                     pr = [(x, y) for x, y in zip(a, b) if x != "-" and y != "-"]
                     p = sum(x != y for x, y in pr) / len(pr)
                     return -math.log(1 - p - 0.2 * p * p)
                 lower = [[0.0 if i == j else kd(cyt[names[i]], cyt[names[j]]) for j in range(i + 1)] for i in range(len(names))]
                 nj = DistanceTreeConstructor().nj(DistanceMatrix(names, lower))
                 def splits(tree):
                     allv = {t.name for t in tree.get_terminals()}
                     out = set()
                     for c in tree.get_nonterminals():
                         side = {t.name for t in c.get_terminals()}
                         if "CYC_EUGGR" in side:
                             side = allv - side
                         if 1 < len(side) < len(allv) - 1:
                             out.add(frozenset(side))
                     return out
                 rf = len(splits(ml) ^ splits(nj))""",
                 """assert rf == 6, "count splits in one tree but not the other"
                 print("Ex 12.3 passed")"""),
        """
        ## Interpretation questions
        1. Which splits differ between NJ and ML? What is their bootstrap support in the PhyML tree?
        2. PhyML groups *Arabidopsis* with *Neurospora* with support 73. Do you believe it? What would you do to test it?
        3. The statistics file reports a parsimony score. What does it count?

        ## Common mistakes
        - Reading support values on the wrong branch after re-rooting in a viewer.
        - Comparing log-likelihoods across different alignments.

        ## Summary
        - PhyML (LG): lnL –1756.74, 100 bootstraps; NJ vs ML RF = 6.
        - Disagreements sit on weakly supported branches.
        """,
    ])


# ============================================================================================ S13
def s13():
    return build(13, "RNA Secondary Structure Prediction (P10: GeneBee → RNAfold WebServer)", 5, "Lectures L26–L28", 120, [
        """
        ## Aim
        Predict the secondary structure of yeast tRNA-Phe with the ViennaRNA RNAfold WebServer, read the MFE, ensemble and dot plot, and score predictions against the crystal structure.

        ## The question
        Does single-sequence folding recover the tRNA cloverleaf? How much better is an energy model than base-pair maximisation (Nussinov)?

        ## Background
        The syllabus names the GeneBee Molecular Biology Server, which no longer runs; RNAfold (ViennaRNA) is the standard replacement. RNAfold minimises free energy under the Turner 2004 nearest-neighbour model and computes the partition function (base-pair probabilities).
        """,
        """
        ## Part A — RNAfold WebServer (about 45 min)
        1. Open **http://rna.tbi.univie.ac.at/cgi-bin/RNAWebSuite/RNAfold.cgi**.
        2. Paste the 76-nt sequence of yeast tRNA-Phe (from `data/sequences/trna_phe_yeast.fasta` or PDB 1EHZ chain A):
           `GCGGAUUUAGCUCAGUUGGGAGAGCGCCAGACUGAAGAUCUGGAGGUCCUGUGUUCGAUCCACAGAAUUCGCACCA`
        3. Keep defaults (MFE and partition function, 37 °C). Submit.
        4. *What you should see:* MFE –22.40 kcal/mol with a cloverleaf; ensemble free energy about –24.13; frequency of the MFE structure about 0.06.
        5. Open the forna view and the dot plot. Which helix has the highest pair probabilities?
        """,
        "OBS",
        ("code", '''
seq = "".join(l.strip() for l in open(DATA_DIR / "sequences" / "trna_phe_yeast.fasta") if not l.startswith(">"))
ref = open(DATA_DIR / "structures" / "trna_phe_reference.dbn").read().splitlines()[2]
out = open(DATA_DIR / "expected" / "rnafold_trna_phe.txt").read().splitlines()
print(seq); print(ref, "reference (1EHZ)")
print("\\n".join(out[2:]))
'''),
        Exercise("Ex 13.1", "★☆☆", "Parse dot-bracket",
                 "Base pairs are the unit of comparison.",
                 "Write `pairs(db)` returning a set of 0-based (i, j) pairs, and store the RNAfold MFE structure in `mfe_db` (first token of `out[2]`).",
                 "21 pairs in both the reference and the MFE.",
                 "def pairs(db):\n    ...\nmfe_db = ...",
                 "def pairs(db):\n    st, res = [], set()\n    for k, c in enumerate(db):\n        if c == '(':\n            st.append(k)\n        elif c == ')':\n            res.add((st.pop(), k))\n    return res\nmfe_db = out[2].split()[0]",
                 """assert len(pairs(ref)) == 21 and len(pairs(mfe_db)) == 21
                 print("Ex 13.1 passed")"""),
        Exercise("Ex 13.2", "★★☆", "Sensitivity and PPV",
                 "Accuracy against the crystal structure.",
                 "Write `accuracy(pred, ref)` returning (sensitivity, PPV). Store the RNAfold result in `acc_rnafold`.",
                 "(1.0, 1.0).",
                 "def accuracy(pred, ref):\n    ...\nacc_rnafold = accuracy(mfe_db, ref)",
                 "def accuracy(pred, ref):\n    P, R = pairs(pred), pairs(ref)\n    tp = len(P & R)\n    return tp / len(R), tp / len(P)\nacc_rnafold = accuracy(mfe_db, ref)",
                 """assert acc_rnafold == (1.0, 1.0)
                 nus = "(((((((((((...)))(((((((((.((((.(((...))(...)))).)))))))..))).)))).))))).... "[:76]
                 print("Nussinov (U05_C1):", tuple(round(x, 2) for x in accuracy(nus, ref)))
                 print("Ex 13.2 passed")"""),
        Exercise("Ex 13.3", "★★☆", "MFE frequency from the energies",
                 "P(MFE) = exp(–(E_MFE – G_ensemble)/RT).",
                 "Read E_MFE (in round brackets on line 2) and G (square brackets on line 3) from `out`; compute `p_mfe` with RT = 0.61632.",
                 "≈ 0.060 (RNAfold prints 0.0607).",
                 "import math, re\nE_mfe = ...\nG = ...\np_mfe = ...",
                 "import math, re\nE_mfe = float(re.search(r'\\(\\s*(-?\\d+\\.\\d+)\\)\\s*$', out[2]).group(1))\nG = float(re.search(r'\\[\\s*(-?\\d+\\.\\d+)\\]', out[3]).group(1))\np_mfe = math.exp(-(E_mfe - G) / 0.61632)",
                 """assert abs(p_mfe - 0.0607) < 0.002
                 print("Ex 13.3 passed")"""),
        """
        ## Interpretation questions
        1. RNAfold's MFE equals the crystal cloverleaf, yet the MFE has only 6 % of the ensemble. How can both be true?
        2. The tertiary pair G19–C56 is in the crystal but not in any prediction. Why?
        3. GeneBee assembled stems greedily. What does RNAfold do differently?

        ## Common mistakes
        - Pasting DNA (T) instead of RNA (U) — RNAfold accepts it, but check the alphabet.
        - Reading the ensemble bracket line ({ , |) as a structure.

        ## Summary
        - RNAfold (Turner 2004) recovers the tRNA-Phe cloverleaf exactly; Nussinov does not.
        - Partition-function output measures how well defined the fold is.
        """,
    ])


# ============================================================================================ S14
def s14():
    return build(14, "Mini-Project Work Session", 5, "All units", 60, [
        """
        ## Aim
        Plan and start your mini-project: one protein family (or RNA family) taken through retrieval → BLAST → MSA → profile HMM search → tree with bootstrap (or RNA consensus structure). The brief and rubric are in `assessments/mini_project/`.

        ## How to use this notebook
        It shows the pipeline on the course's own globin data, using only saved files, so you can copy the steps for your family. Replace the inputs with your downloads.
        """,
        """
        ## Checklist for today
        1. Family chosen from the list in `assessments/mini_project/families.md`; Pfam or Rfam accession noted.
        2. 10–30 reviewed UniProt sequences downloaded (FASTA), with accessions recorded.
        3. One BLASTp search run with a representative member; report saved.
        4. MSA built with Clustal Omega or MUSCLE; inspected in Jalview.
        5. Plan for the tree (NJ + PhyML) and the profile-HMM search.
        """,
        "OBS",
        ("code", FASTA_READER + '''
from Bio import AlignIO
fam = read_fasta(DATA_DIR / "sequences" / "globins_human.fasta")
aln = AlignIO.read(DATA_DIR / "expected" / "clustalo_human_globins.aln", "clustal")
print(len(fam), "sequences;", aln.get_alignment_length(), "alignment columns")
gap_frac = [sum(r.seq[c] == "-" for r in aln) / len(aln) for c in range(aln.get_alignment_length())]
print("columns with < 50 % gaps (would be match states):", sum(g < 0.5 for g in gap_frac))
'''),
        Exercise("Ex 14.1", "★☆☆", "Record your family",
                 "Every number in the report must be traceable to an accession.",
                 "Fill the dictionary `project` with your family's name, Pfam/Rfam accession and the list of UniProt accessions you downloaded (the solution shows the globin example).",
                 "a dict with keys 'family', 'accession', 'members'.",
                 "project = {'family': ..., 'accession': ..., 'members': [...]}",
                 "project = {'family': 'Globin', 'accession': 'PF00042', 'members': ['P69905', 'P68871', 'P02042', 'P69891', 'P02100', 'P02008', 'P02144', 'Q9NPG2', 'Q8WWM9']}",
                 """assert set(project) >= {"family", "accession", "members"} and isinstance(project["members"], list)
                 print("Ex 14.1 passed")"""),
        """
        ## Common mistakes
        - Mixing fragments and full-length sequences in the MSA.
        - Including near-identical sequences that dominate the alignment.
        - Reporting a tree without saying which alignment and model produced it.

        ## Summary
        Leave today with sequences, an MSA and a plan; the report is due in week 15.
        """,
    ])


# ============================================================================================ S15
def s15():
    return build(15, "Practical Examination and Viva — Practice Tasks", 5, "All units", 60, [
        """
        ## Aim
        Practise the two parts of the practical exam: one **tool task** (read a saved output and explain it) and one **algorithm task** (complete a short function). The full pool is in `assessments/exams/practical_exam_pool.md`.

        ## Rules in the exam
        Open notebook, closed internet except for the named server; 60 minutes; viva of 10 minutes on what you did.
        """,
        """
        ## Tool task (sample)
        From the saved EMBOSS Needle output for HBA vs HBB, report the score, identity, similarity and gaps, and explain what each number counts.
        """,
        ("code", '''
import re
txt = open(DATA_DIR / "expected" / "needle_hba_hbb.txt").read()
for key in ("Matrix", "Gap_penalty", "Extend_penalty", "Length", "Identity", "Similarity", "Gaps", "Score"):
    m = re.search(rf"# {key}:\\s+(.+)", txt)
    print(f"{key:15s} {m.group(1).strip()}")
'''),
        Exercise("Ex 15.1", "★☆☆", "Identity as a fraction",
                 "Know what the denominator is.",
                 "Store Needle's identity as a fraction in `ident` (identical positions / alignment length).",
                 "65/149.",
                 "ident = ...",
                 "m = re.search(r'# Identity:\\s+(\\d+)/(\\d+)', txt)\nident = int(m.group(1)) / int(m.group(2))",
                 """assert abs(ident - 65 / 149) < 1e-12
                 print("Ex 15.1 passed")"""),
        """
        ## Algorithm task (sample)
        Complete one cell of a Nussinov matrix.
        """,
        Exercise("Ex 15.2", "★★☆", "Nussinov in five lines",
                 "Base-pair maximisation is the simplest RNA DP.",
                 "Complete `nus(s)` (min hairpin 3, pairs AU, GC, GU) and return N(0, n–1).",
                 "nus('GGGAAAUCC') = 3.",
                 """def nus(s):
                     ok = {"AU", "UA", "GC", "CG", "GU", "UG"}
                     n = len(s); N = [[0] * n for _ in range(n)]
                     for L in range(4, n):
                         for i in range(n - L):
                             j = i + L
                             N[i][j] = ...
                     return N[0][n - 1]""",
                 """def nus(s):
                     ok = {"AU", "UA", "GC", "CG", "GU", "UG"}
                     n = len(s); N = [[0] * n for _ in range(n)]
                     for L in range(4, n):
                         for i in range(n - L):
                             j = i + L
                             N[i][j] = max(N[i + 1][j], N[i][j - 1], N[i + 1][j - 1] + (s[i] + s[j] in ok),
                                           max(N[i][k] + N[k + 1][j] for k in range(i + 1, j)))
                     return N[0][n - 1]""",
                 """assert nus("GGGAAAUCC") == 3 and nus("GGGAAAUCCCAAAGGG") == 4
                 print("Ex 15.2 passed")"""),
        """
        ## Viva questions to prepare
        1. Why does Needle not charge end gaps, and how did you reproduce its score?
        2. What is λ in a BLAST report?
        3. Why does a profile HMM find leghaemoglobin when pairwise search barely does?
        4. What does 70 % bootstrap support mean and not mean?
        5. Why does RNAfold beat Nussinov on tRNA?

        ## Summary
        Practise reading outputs aloud: say which algorithm produced each number.
        """,
    ])


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15]


def generate(sessions=None):
    """Write student and solution notebooks for the given session numbers (default: all)."""
    paths = []
    for k, fn in enumerate(ALL, start=1):
        if sessions and k not in sessions:
            continue
        folder = PRACTICALS_DIR / SESSIONS[k]
        stu, sol = fn()
        sid = SESSIONS[k].split("_")[0]
        save(stu, folder / f"{sid}_Tutorial.ipynb", clear=True)
        save(sol, folder / f"{sid}_Tutorial_Solutions.ipynb", clear=True)
        paths += [folder / f"{sid}_Tutorial.ipynb", folder / f"{sid}_Tutorial_Solutions.ipynb"]
    return paths
