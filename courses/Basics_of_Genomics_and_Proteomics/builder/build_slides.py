"""
build_slides.py - turn the "Slide deck outline" of every lecture note in lectures/
into a Marp deck in slides/<unit>/LNN_slides.md (same format as Concepts of Bioinformatics).

    python builder/build_slides.py

The lecture note is the single source: edit the outline there, then rebuild the deck.
"""

import re
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parents[1]
LECTURES = COURSE_ROOT / "lectures"
SLIDES = COURSE_ROOT / "slides"

FRONT = """---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture {num}: {title}"
footer: "Basics of Genomics & Proteomics · B.Tech. Bioinformatics, Semester III"
style: |
  section {{
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    padding: 30px;
    background: #0f172a;
    color: #f8fafc;
  }}
  h1, h2, h3 {{
    color: #38bdf8;
  }}
  pre {{
    background: #020617;
    color: #a5f3fc;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 12px;
    font-size: 14px;
  }}
  footer, header {{
    font-size: 11px;
    color: #64748b;
  }}
---

<!-- _class: lead -->
# Lecture {num} — {title}
### Basics of Genomics & Proteomics (CBBI-504)
**Unit {unit}:** {unit_name}
**Learning outcome:** {lo}
"""

SLIDE_RE = re.compile(r"SLIDE\s+(\d+):\s*([^\n]+)\n=+\n(.*?)```", re.S)


def build_one(path: Path) -> int:
    txt = path.read_text(encoding="utf-8")
    m = re.search(r"^#\s+Lecture\s+(\d+)\s+[—-]\s+(.+)$", txt, re.M)
    num, title = int(m.group(1)), m.group(2).strip()
    unit_m = re.search(r"\*\*Unit\s+(\d+):\*\*\s*(.+)", txt)
    lo_m = re.search(r"\*\*Primary Learning Outcome:\*\*\s*(.+)", txt)
    out = [FRONT.format(num=f"{num:02d}", title=title, unit=unit_m.group(1),
                        unit_name=unit_m.group(2).strip(), lo=lo_m.group(1).strip() if lo_m else "")]
    n = 0
    for sm in SLIDE_RE.finditer(txt):
        n += 1
        body = sm.group(3).rstrip()
        parts = re.split(r"\n\s*Speaker Bullets:\s*\n", body, maxsplit=1)
        main = parts[0].rstrip()
        notes = parts[1].strip() if len(parts) > 1 else ""
        out.append("\n---\n")
        out.append(f"## Slide {sm.group(1)}: {sm.group(2).strip()}\n")
        out.append("```text\n" + main + "\n```\n")
        if notes:
            out.append("**Speaker notes:**\n" + notes + "\n")
            out.append("<!--\n" + notes + "\n-->\n")
    dest = SLIDES / path.parent.name / f"L{num:02d}_slides.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(out), encoding="utf-8")
    return n


def main():
    total = 0
    for p in sorted(LECTURES.glob("U*/L*.md")):
        n = build_one(p)
        total += n
        print(f"{p.name}: {n} slides")
    print(f"{total} slides written")


if __name__ == "__main__":
    main()
