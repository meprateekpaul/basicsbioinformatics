#!/usr/bin/env python3
"""
build_web_assets.py - Index all notebooks, practicals, and assessments
into structured JS registries for the web portal.
"""

import json
import os
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
MYGITHUB_DIR = Path(os.environ["PORTAL_PARENT_DIR"]) if os.environ.get("PORTAL_PARENT_DIR") else Path("/nonexistent-portal-parent")  # opt-in: set PORTAL_PARENT_DIR to the folder holding meprateekpaul.github.io
NOTEBOOKS_DIR = REPO_ROOT / "notebooks"
PRACTICALS_DIR = REPO_ROOT / "practicals"
ASSESSMENTS_DIR = REPO_ROOT / "assessments"
JS_DIR = REPO_ROOT / "js"
JS_DIR.mkdir(parents=True, exist_ok=True)

GH_BASE = "https://github.com/meprateekpaul/basicsbioinformatics/blob/main/courses/Concepts_of_Bioinformatics"
RAW_BASE = "https://raw.githubusercontent.com/meprateekpaul/basicsbioinformatics/main/courses/Concepts_of_Bioinformatics"
COLAB_BASE = "https://colab.research.google.com/github/meprateekpaul/basicsbioinformatics/blob/main/courses/Concepts_of_Bioinformatics"

UNIT_NAMES = {
    1: "Bioinformatics and Internet",
    2: "Information Retrieval",
    3: "NCBI Data Model",
    4: "GenBank Sequence Database",
    5: "Sequence Alignment & FASTA/BLAST",
    6: "Multiple Sequence Alignment",
    7: "Phylogenetic Analysis",
    8: "Predictive Methods (Nucleotide)",
    9: "Predictive Methods (Protein)",
    10: "Macromolecular Structure Databases",
    11: "Comparative Genomics",
}

def build_notebooks():
    files = sorted(NOTEBOOKS_DIR.glob("**/*.ipynb"))
    notebooks = []

    for f in files:
        rel = f.relative_to(REPO_ROOT).as_posix()
        fname = f.name

        m_unit = re.search(r"U(\d+)", fname)
        unit_num = int(m_unit.group(1)) if m_unit else 1
        unit_name = UNIT_NAMES.get(unit_num, f"Unit {unit_num}")

        if re.search(r"_C\d+_", fname):
            nb_type = "C"
            type_label = "Course Example"
            badge_color = "blue"
        elif "Solutions" in fname:
            nb_type = "P_SOL"
            type_label = "Practice Solution Key"
            badge_color = "emerald"
        elif "_P_" in fname:
            nb_type = "P"
            type_label = "Practice Task"
            badge_color = "teal"
        elif "Key" in fname:
            nb_type = "Q_KEY"
            type_label = "Quiz Answer Key"
            badge_color = "purple"
        elif "_Q_" in fname:
            nb_type = "Q"
            type_label = "Quiz Self-Test"
            badge_color = "amber"
        else:
            nb_type = "OTHER"
            type_label = "Notebook"
            badge_color = "slate"

        title = fname.replace(".ipynb", "").replace("_", " ")
        summary = ""
        try:
            with open(f, encoding="utf-8") as nf:
                nb = json.load(nf)
            for cell in nb.get("cells", []):
                if cell.get("cell_type") == "markdown":
                    src = "".join(cell.get("source", [])).strip()
                    lines = src.split("\n")
                    for l in lines:
                        l = l.strip()
                        if l.startswith("# "):
                            title = l.replace("# ", "").strip()
                        elif not summary and l and not l.startswith("#"):
                            summary = l.replace("**", "").replace("*", "").strip()
                    if title != fname:
                        break
        except Exception:
            pass

        notebooks.append({
            "filename": fname,
            "unit": unit_num,
            "unit_name": unit_name,
            "type": nb_type,
            "type_label": type_label,
            "badge_color": badge_color,
            "title": title,
            "summary": summary[:140] if summary else f"Interactive notebook covering Unit {unit_num} computational topics.",
            "rel_path": rel,
            "colab_url": f"{COLAB_BASE}/{rel}",
            "github_url": f"{GH_BASE}/{rel}",
            "raw_url": f"{RAW_BASE}/{rel}"
        })

    type_order = {"C": 1, "P": 2, "P_SOL": 3, "Q": 4, "Q_KEY": 5, "OTHER": 6}
    notebooks.sort(key=lambda x: (x["unit"], type_order.get(x["type"], 9), x["filename"]))

    js = f"// Concepts of Bioinformatics (CBBI-501) - 59 Jupyter Notebooks Registry\n"
    js += f"window.CBBI_NOTEBOOKS = {json.dumps(notebooks, indent=2)};\n"

    out1 = JS_DIR / "notebooks_data.js"
    out1.write_text(js, encoding="utf-8")

    web_js_dir = MYGITHUB_DIR / "meprateekpaul.github.io" / "js"
    if web_js_dir.exists():
        (web_js_dir / "cbbi_notebooks_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written {len(notebooks)} notebooks to {web_js_dir / 'cbbi_notebooks_data.js'}")

    basics_js_dir = MYGITHUB_DIR / "basicsbioinformatics" / "Concepts_of_Bioinformatics" / "js"
    if basics_js_dir.exists():
        (basics_js_dir / "notebooks_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written copy to {basics_js_dir / 'notebooks_data.js'}")

    return len(notebooks)

def build_practicals():
    dirs = sorted([d for d in PRACTICALS_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")])
    practicals = []

    for d in dirs:
        m_s = re.search(r"S(\d+)", d.name)
        s_num = int(m_s.group(1)) if m_s else 1
        s_id = f"S{str(s_num).zfill(2)}"

        files = {}
        for fname in ["lab_sheet.md", "worksheet.md", "answer_key.md"]:
            fp = d / fname
            if fp.exists():
                files[fname] = {
                    "rel_path": fp.relative_to(REPO_ROOT).as_posix(),
                    "github_url": f"{GH_BASE}/{fp.relative_to(REPO_ROOT).as_posix()}",
                    "content": fp.read_text(encoding="utf-8")
                }

        title = d.name.replace("_", " ")
        if "lab_sheet.md" in files:
            m_t = re.search(r"^#\s+Practical\s+\d+\s+[—\-:]\s+(.+)$", files["lab_sheet.md"]["content"], re.M)
            if m_t:
                title = m_t.group(1).strip()

        practicals.append({
            "id": s_id,
            "session_num": s_num,
            "folder": d.name,
            "title": title,
            "files": {
                k: {"rel_path": v["rel_path"], "github_url": v["github_url"], "content": v["content"]}
                for k, v in files.items()
            }
        })

    practicals.sort(key=lambda x: x["session_num"])

    js = f"// Concepts of Bioinformatics (CBBI-501) - 15 Practicals Registry\n"
    js += f"window.CBBI_PRACTICALS = {json.dumps(practicals, indent=2)};\n"

    out1 = JS_DIR / "practicals_data.js"
    out1.write_text(js, encoding="utf-8")

    web_js_dir = MYGITHUB_DIR / "meprateekpaul.github.io" / "js"
    if web_js_dir.exists():
        (web_js_dir / "cbbi_practicals_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written {len(practicals)} practicals to {web_js_dir / 'cbbi_practicals_data.js'}")

    basics_js_dir = MYGITHUB_DIR / "basicsbioinformatics" / "Concepts_of_Bioinformatics" / "js"
    if basics_js_dir.exists():
        (basics_js_dir / "practicals_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written copy to {basics_js_dir / 'practicals_data.js'}")

    return len(practicals)

def build_assessments():
    files = sorted(ASSESSMENTS_DIR.glob("**/*.md"))
    assessments = []

    for f in files:
        rel = f.relative_to(REPO_ROOT).as_posix()
        fname = f.name
        folder = f.parent.name
        txt = f.read_text(encoding="utf-8")

        m_t = re.search(r"^#\s+(.+)$", txt, re.M)
        title = m_t.group(1).strip() if m_t else fname.replace(".md", "").replace("_", " ")

        assessments.append({
            "filename": fname,
            "folder": folder,
            "title": title,
            "rel_path": rel,
            "github_url": f"{GH_BASE}/{rel}",
            "content": txt
        })

    js = f"// Concepts of Bioinformatics (CBBI-501) - Assessments Registry\n"
    js += f"window.CBBI_ASSESSMENTS = {json.dumps(assessments, indent=2)};\n"

    out1 = JS_DIR / "assessments_data.js"
    out1.write_text(js, encoding="utf-8")

    web_js_dir = MYGITHUB_DIR / "meprateekpaul.github.io" / "js"
    if web_js_dir.exists():
        (web_js_dir / "cbbi_assessments_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written {len(assessments)} assessments to {web_js_dir / 'cbbi_assessments_data.js'}")

    basics_js_dir = MYGITHUB_DIR / "basicsbioinformatics" / "Concepts_of_Bioinformatics" / "js"
    if basics_js_dir.exists():
        (basics_js_dir / "assessments_data.js").write_text(js, encoding="utf-8")
        print(f"✓ Written copy to {basics_js_dir / 'assessments_data.js'}")

    return len(assessments)

if __name__ == "__main__":
    n_nb = build_notebooks()
    n_pr = build_practicals()
    n_as = build_assessments()
    print(f"Done: {n_nb} notebooks, {n_pr} practicals, {n_as} assessments.")
