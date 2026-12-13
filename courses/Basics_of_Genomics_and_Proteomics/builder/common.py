"""
common.py - shared helpers for generating, executing and checking the Jupyter
notebooks of Basics of Genomics & Proteomics (CBBI-504).

Follows ../../../NOTEBOOK_GUIDE.md: header cell, setup cell, C/P/Q templates and the
salted SHA-256 quiz checker.
"""

import hashlib
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import nbformat as nbf
from nbclient import NotebookClient

COURSE_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = COURSE_ROOT / "data"
NOTEBOOKS_DIR = COURSE_ROOT / "notebooks"
COURSE_NAME = "Basics of Genomics & Proteomics (CBBI-504)"

UNITS = {
    1: ("U01_Genome_Organization", "Organization and Structure of Genomes"),
    2: ("U02_Proteome_and_Proteomics_Tools", "The Proteome and Tools of Proteomics"),
    3: ("U03_Genome_Annotation", "Genome Annotation and Gene Function"),
    4: ("U04_Expression_Profiling", "Global Expression Profiling"),
}


def dedent(s: str) -> str:
    return textwrap.dedent(s).strip("\n")


def md(s: str):
    return nbf.v4.new_markdown_cell(dedent(s))


def code(s: str):
    return nbf.v4.new_code_cell(dedent(s))


def digest_answer(salt: str, qid: str, answer: Any) -> str:
    """Same hash as the checker cell (NOTEBOOK_GUIDE.md section 7): salt + question ID + answer."""
    text = str(answer).strip().lower()
    return hashlib.sha256((salt + qid + text).encode()).hexdigest()[:12]


def header_cell(nb_id: str, title: str, unit: int, nb_type: str, minutes: int,
                stars: str, goes_with: str, before: str = "None"):
    return md(f"""
    # {nb_id.replace('_', ' · ', 1)} — {title}
    **Course:** {COURSE_NAME} · **Unit {unit}:** {UNITS[unit][1]}
    **Type:** {nb_type} notebook · **Time:** {minutes} min · **Difficulty:** {stars}
    **Goes with:** {goes_with}
    **Before this:** {before}
    """)


def setup_cell(nb_id: str, extra_imports: str = ""):
    src = f'''
    import sys, subprocess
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
    print("Python", sys.version.split()[0], "| Biopython", Bio.__version__)
    '''
    s = dedent(src)
    if extra_imports:
        s += "\n\n" + dedent(extra_imports)
    return nbf.v4.new_code_cell(s)


def checker_cell(salt: str, key: Dict[str, str], revisit: Dict[str, str]):
    src = f'''import hashlib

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
            print(f"  revisit {{REVISIT[qid]}} for {{qid}}")'''
    return nbf.v4.new_code_cell(src)


# ---------------------------------------------------------------------------
# Practice notebooks
# ---------------------------------------------------------------------------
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
    section: str = ""         # optional section heading printed before this exercise


def build_practice(nb_id, title, unit, minutes, goes_with, before, intro, exercises: List[Exercise],
                   reflection, extra_setup="", reflection_answers=""):
    def base(kind):
        nb = nbf.v4.new_notebook()
        nb.cells.append(header_cell(nb_id, title + (" — Solutions" if kind == "sol" else ""), unit,
                                    "Practice" if kind == "stu" else "Practice (solutions)", minutes, "★★☆",
                                    goes_with, before))
        nb.cells.append(md(intro))
        nb.cells.append(setup_cell(nb_id, extra_setup))
        return nb
    stu, sol = base("stu"), base("sol")
    for ex in exercises:
        if ex.section:
            stu.cells.append(md(ex.section))
            sol.cells.append(md(ex.section))
        head = md(f"""
        ### {ex.ex_id} {ex.stars} — {ex.title}
        **Biology:** {ex.biology}
        **Task:** {ex.task}
        **Expected:** {ex.expected}
        """)
        stu.cells.append(head)
        sol.cells.append(md(head.source))
        stu.cells.append(code("# TODO: replace each ... with your code\n" + dedent(ex.student)))
        sol.cells.append(code(ex.solution))
        chk = "# Check — do not edit\n" + dedent(ex.check)
        stu.cells.append(code(chk))
        sol.cells.append(code(chk))
    stu.cells.append(md(reflection))
    sol.cells.append(md(reflection + ("\n\n**Model answers**\n\n" + dedent(reflection_answers) if reflection_answers else "")))
    return stu, sol


# ---------------------------------------------------------------------------
# Quiz notebooks
# ---------------------------------------------------------------------------
@dataclass
class Question:
    qid: str
    section: str              # "A", "B" or "C"
    prompt: str               # markdown (may contain a table or output to read)
    answer: Any               # plain answer, e.g. "c" or 52.4
    revisit: str
    lo: str
    options: Optional[List[str]] = None
    code_before: str = ""     # code shown above the answer (section B/C), runs in both copies
    student_line: str = ""    # answer line for the student copy (default: empty check)
    key_line: str = ""        # answer line for the key copy (default: check with the answer)


SECTION_TITLES = {
    "A": "## Section A — Concept questions\nType the letter of the single best option between the quotes and run the cell.",
    "B": "## Section B — Read the output\nEach question shows a table or printed result. Answer from what you see.",
    "C": "## Section C — Compute it\nRun the code, finish the calculation, and give the number with the rounding stated.",
}


def build_quiz(nb_id, title, unit, minutes, goes_with, before, intro, questions: List[Question], extra_setup=""):
    salt = nb_id
    key = {q.qid: digest_answer(salt, q.qid, q.answer) for q in questions}
    mcq = [q.answer for q in questions if q.options]
    for letter in "abcd":
        assert mcq.count(letter) <= max(2, round(len(mcq) / 3 + 0.5)), \
            f"{nb_id}: option ({letter}) is correct for {mcq.count(letter)} of {len(mcq)} MCQs; spread the answers"
    revisit = {q.qid: q.revisit for q in questions}

    def base(kind):
        nb = nbf.v4.new_notebook()
        nb.cells.append(header_cell(nb_id, title + (" — Key" if kind == "key" else ""), unit,
                                    "Quiz" if kind == "stu" else "Quiz (key)", minutes, "★☆☆", goes_with, before))
        nb.cells.append(md(intro))
        nb.cells.append(setup_cell(nb_id, extra_setup))
        nb.cells.append(checker_cell(salt, key, revisit))
        return nb
    stu, kk = base("stu"), base("key")
    current = None
    for q in questions:
        if q.section != current:
            current = q.section
            stu.cells.append(md(SECTION_TITLES[q.section]))
            kk.cells.append(md(SECTION_TITLES[q.section]))
        text = f"**{q.qid}.** {dedent(q.prompt)}"
        if q.options:
            text += "\n\n" + "  \n".join(q.options)
        text += f"\n\n<sub>Learning outcome: {q.lo}</sub>"
        stu.cells.append(md(text))
        kk.cells.append(md(text))
        if q.code_before:
            stu.cells.append(code(q.code_before))
            kk.cells.append(code(q.code_before))
        if q.options:
            s_line = q.student_line or f'check("{q.qid}", "")     # type a, b, c or d between the quotes'
            k_line = q.key_line or f'check("{q.qid}", "{q.answer}")'
        else:
            s_line = q.student_line or f'check("{q.qid}", "")     # type your answer between the quotes'
            k_line = q.key_line or f'check("{q.qid}", "{q.answer}")'
        stu.cells.append(code(s_line))
        kk.cells.append(code(k_line))
    stu.cells.append(md("## Score\nRun the cell below. For each question you missed it names the notebook section to revisit."))
    kk.cells.append(md("## Score\nRun the cell below. For each question you missed it names the notebook section to revisit."))
    stu.cells.append(code("show_score()"))
    kk.cells.append(code("show_score()"))
    answers = {q.qid: (q.answer.item() if hasattr(q.answer, "item") else q.answer) for q in questions}
    kk.cells.append(md("## For the instructor: regenerate the key\nThe dictionary printed here must equal `KEY` in the checker cell."))
    kk.cells.append(code(f"answers = {answers!r}\nprint({{q: _digest(q, a) for q, a in answers.items()}})\n"
                         "assert {q: _digest(q, a) for q, a in answers.items()} == KEY, 'key mismatch'\n"
                         "assert all(results.values()) and len(results) == len(KEY), 'some key answers fail'\n"
                         "print('All', len(KEY), 'answers match the key')"))
    return stu, kk


# ---------------------------------------------------------------------------
# Saving and executing
# ---------------------------------------------------------------------------

def _kernel_meta(nb):
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.metadata["language_info"] = {"name": "python"}


def clear_outputs(nb):
    for c in nb.cells:
        if c.cell_type == "code":
            c.outputs = []
            c.execution_count = None


def save(nb, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    _kernel_meta(nb)
    for i, c in enumerate(nb.cells):          # stable cell ids keep diffs small
        c["id"] = f"cell-{i:03d}"
    with open(path, "w", encoding="utf-8") as fh:
        nbf.write(nb, fh)


def execute(path: Path, timeout: int = 120, upto_todo: bool = False, keep_outputs: bool = True):
    """Run a notebook on a fresh kernel in its own folder.

    upto_todo=True runs only the cells before the first '# TODO' cell (student practice copies).
    Returns elapsed seconds. Raises on any cell error.
    """
    import time
    with open(path, encoding="utf-8") as fh:
        nb = nbf.read(fh, as_version=4)
    run_nb = nb
    if upto_todo:
        cut = next((i for i, c in enumerate(nb.cells) if c.cell_type == "code" and "# TODO" in c.source), len(nb.cells))
        run_nb = nbf.v4.new_notebook(cells=nb.cells[:cut], metadata=nb.metadata)
    t0 = time.time()
    client = NotebookClient(run_nb, timeout=timeout, kernel_name="python3",
                            resources={"metadata": {"path": str(path.parent)}})
    client.execute()
    dt = time.time() - t0
    if keep_outputs and not upto_todo:
        with open(path, "w", encoding="utf-8") as fh:
            nbf.write(nb, fh)
    return dt
