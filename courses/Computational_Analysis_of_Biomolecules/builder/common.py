"""
common.py - shared helpers for generating, executing and checking the CBBI-507 notebooks.

Follows ../../../NOTEBOOK_GUIDE.md: header cell, setup cell, C/P/Q templates, salted SHA-256 quiz checker.
Algorithm code shown in notebooks is copied from builder/algos.py with `src()`, so it is the tested code.
"""

import hashlib
import inspect
import textwrap
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List

import nbformat as nbf
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

from . import algos

COURSE_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = COURSE_ROOT / "data"
NOTEBOOKS_DIR = COURSE_ROOT / "notebooks"
COURSE = "Computational Analysis of Biomolecules (CBBI-507)"

UNITS = {
    1: ("U01_Introduction", "Introduction: Similarity, Homology and Probabilistic Models"),
    2: ("U02_Pairwise_Alignment", "Pairwise Alignment"),
    3: ("U03_Multiple_Alignment", "Multiple Sequence Alignment Methods"),
    4: ("U04_Phylogenetic_Trees", "Building Phylogenetic Trees"),
    5: ("U05_RNA_Structure", "RNA Structure Analysis"),
}


def digest_answer(salt: str, qid: str, answer: Any) -> str:
    text = str(answer).strip().lower()
    return hashlib.sha256((salt + qid + text).encode()).hexdigest()[:12]


def clean(text: str) -> str:
    """Dedent code written inside the builders.

    Handles strings whose first line is flush left while the following lines carry the builder's own
    indentation (8 spaces or more); ordinary Python bodies (4-space indents) are left alone."""
    text = text.strip("\n")
    lines = text.split("\n")
    rest = [ln for ln in lines[1:] if ln.strip()]
    if rest and not lines[0].startswith((" ", "\t")):
        m = min(len(ln) - len(ln.lstrip()) for ln in rest)
        if m >= 8:
            body = textwrap.dedent("\n".join(lines[1:]))
            first_indent = len(rest[0]) - len(rest[0].lstrip())
            if lines[0].rstrip().endswith(":") and first_indent == m:
                body = textwrap.indent(body, "    ")
            return (lines[0] + "\n" + body).strip()
        return text.strip()
    return textwrap.dedent(text).strip()


def md(text: str):
    return nbf.v4.new_markdown_cell(textwrap.dedent(text).strip())


def code(text: str):
    return nbf.v4.new_code_cell(clean(text))


def src(*names: str) -> str:
    """Source text of functions in algos.py, joined, for pasting into a notebook cell."""
    return "\n\n".join(inspect.getsource(getattr(algos, n)).rstrip() for n in names)


def header(nb_id: str, title: str, unit: int, nb_type: str, minutes: int, stars: str, goes_with: str,
           before: str = "None"):
    return md(f"""
    # {nb_id.replace('_', ' · ', 1)} — {title}
    **Course:** {COURSE} · **Unit {unit}:** {UNITS[unit][1]}
    **Type:** {nb_type} notebook · **Time:** {minutes} min · **Difficulty:** {stars}
    **Goes with:** {goes_with}
    **Before this:** {before}
    """)


def setup(nb_id: str, extra: str = ""):
    body = f'''import sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "biopython"], check=True)

NOTEBOOK_ID = "{nb_id}"
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "data").is_dir())
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs" / NOTEBOOK_ID
OUT_DIR.mkdir(parents=True, exist_ok=True)

import Bio
print("Python", sys.version.split()[0], "| Biopython", Bio.__version__)'''
    if extra:
        body += "\n\n" + textwrap.dedent(extra).strip()
    return nbf.v4.new_code_cell(body)


def checker(salt: str, key: Dict[str, str], revisit: Dict[str, str]):
    return nbf.v4.new_code_cell(f'''import hashlib

SALT = "{salt}"
KEY = {key!r}
REVISIT = {revisit!r}
results = {{}}

def _digest(qid, answer):
    text = str(answer).strip().lower()
    return hashlib.sha256((SALT + qid + text).encode()).hexdigest()[:12]

def check(qid, answer):
    """Record and report whether the answer to question qid is correct."""
    results[qid] = _digest(qid, answer) == KEY[qid]
    print(f"{{qid}}: {{'correct' if results[qid] else 'not yet — try again'}}")

def show_score():
    done = sum(results.values())
    print(f"Score: {{done}} / {{len(KEY)}}")
    for qid in KEY:
        if not results.get(qid, False):
            print(f"  revisit {{REVISIT[qid]}} for {{qid}}")''')


@dataclass
class Exercise:
    ex_id: str
    stars: str
    title: str
    biology: str
    task: str
    expected: str
    student: str
    solution: str
    check: str


@dataclass
class Question:
    qid: str
    prompt: str
    answer: Any
    revisit: str
    lo: str
    section: str = "A"          # A concept MCQ, B read the output, C compute it
    shown_code: str = ""        # code cell shown before the answer cell (output to read, or data to use)
    student_answer: str = ""    # answer cell for the student copy (default: check(qid, ""))
    key_answer: str = ""        # answer cell for the key


def build_practice(nb_id, title, unit, goes_with, before, intro_cells, exercises: List[Exercise],
                   reflection, extra_setup=""):
    stu, sol = nbf.v4.new_notebook(), nbf.v4.new_notebook()
    for nb, kind in ((stu, "Practice"), (sol, "Practice (solutions)")):
        nb.cells.append(header(nb_id, title + (" — Solutions" if nb is sol else ""), unit, kind, 55, "★★☆",
                               goes_with, before))
        nb.cells.append(setup(nb_id, extra_setup))
        nb.cells.extend(intro_cells)
    for ex in exercises:
        m = md(f"""
        ### {ex.ex_id} {ex.stars} — {ex.title}
        **Biology:** {ex.biology}
        **Task:** {ex.task}
        **Expected:** {ex.expected}
        """)
        stu.cells += [m, code("# TODO: replace the ... with your code\n" + clean(ex.student)),
                      code("# Check — do not edit\n" + clean(ex.check))]
        sol.cells += [m, code(clean(ex.solution)),
                      code("# Check — do not edit\n" + clean(ex.check))]
    refl = md("## Reflection\n" + textwrap.dedent(reflection).strip())
    stu.cells.append(refl)
    sol.cells.append(refl)
    return stu, sol


def build_quiz(nb_id, title, unit, goes_with, before, questions: List[Question], extra_setup=""):
    salt = nb_id
    key = {q.qid: digest_answer(salt, q.qid, q.answer) for q in questions}
    mcq = [q.answer for q in questions if q.answer in ("a", "b", "c", "d")]
    for opt in "abcd":
        if mcq and mcq.count(opt) > max(2, round(len(mcq) / 3 + 0.01)):
            raise ValueError(f"{nb_id}: option ({opt}) is correct for {mcq.count(opt)} of {len(mcq)} MCQs")
    rev = {q.qid: q.revisit for q in questions}
    stu, kn = nbf.v4.new_notebook(), nbf.v4.new_notebook()
    names = {"A": "Section A — concept questions", "B": "Section B — read the output",
             "C": "Section C — compute it"}
    for nb, kind in ((stu, "Quiz"), (kn, "Quiz (key)")):
        nb.cells.append(header(nb_id, title + (" — Key" if nb is kn else ""), unit, kind, 20, "★☆☆",
                               goes_with, before))
        nb.cells.append(setup(nb_id, extra_setup))
        nb.cells.append(checker(salt, key, rev))
    current = None
    for q in questions:
        if q.section != current:
            current = q.section
            for nb in (stu, kn):
                nb.cells.append(md(f"## {names[q.section]}"))
        for nb in (stu, kn):
            nb.cells.append(md(f"**{q.qid}.** {q.prompt}"))
            if q.shown_code:
                nb.cells.append(code(q.shown_code))
        stu.cells.append(code(q.student_answer or f'check("{q.qid}", "")     # {q.lo}'))
        kn.cells.append(code(q.key_answer or f'check("{q.qid}", "{q.answer}")     # {q.lo}'))
    for nb in (stu, kn):
        nb.cells.append(md("## Score"))
        nb.cells.append(code("show_score()"))
    kn.cells.append(md("### Instructor: regenerate the key\nChanging `SALT` or any answer means pasting the "
                       "printed dictionary into `KEY` in the student copy."))
    kn.cells.append(code(f"answers = {({q.qid: q.answer for q in questions})!r}\n"
                         "print({q: _digest(q, a) for q, a in answers.items()})\n"
                         "assert all(_digest(q, a) == KEY[q] for q, a in answers.items()), 'key mismatch'"))
    return stu, kn


def clear_outputs(nb):
    for c in nb.cells:
        if c.cell_type == "code":
            c.outputs = []
            c.execution_count = None
    nb.metadata.pop("widgets", None)


def save(nb, path: Path, clear: bool):
    path.parent.mkdir(parents=True, exist_ok=True)
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.metadata["language_info"] = {"name": "python"}
    if clear:
        clear_outputs(nb)
    nbf.write(nb, str(path))


def execute(path: Path, timeout=120, allow_errors=False):
    """Execute a notebook in its own folder. Returns (seconds, first_error_cell_index or None, nb)."""
    nb = nbf.read(str(path), as_version=4)
    client = NotebookClient(nb, timeout=timeout, kernel_name="python3", allow_errors=allow_errors,
                            resources={"metadata": {"path": str(path.parent)}})
    t0 = time.time()
    client.execute()
    first_err = None
    for k, c in enumerate(nb.cells):
        if c.cell_type == "code" and any(o.get("output_type") == "error" for o in c.get("outputs", [])):
            first_err = k
            break
    return time.time() - t0, first_err, nb
