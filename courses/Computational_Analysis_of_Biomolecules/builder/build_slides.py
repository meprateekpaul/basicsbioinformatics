"""build_slides.py - make one Marp slide deck per lecture from the "SLIDE n:" blocks in the lecture notes.

    python builder/build_slides.py

Reads lectures/U0x_*/Lxx_*.md and writes slides/U0x_*/Lxx_slides.md. Edit the lecture notes, not the decks.
"""

import re
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1]
LECT, SLIDES = COURSE / "lectures", COURSE / "slides"

FRONT = """---
marp: true
theme: default
paginate: true
header: "CBBI-507 · Lecture {n}: {title}"
footer: "Computational Analysis of Biomolecules · B.Tech. Bioinformatics, Semester IV"
style: |
  section {{ font-family: 'Inter', sans-serif; font-size: 20px; padding: 32px; }}
  h1, h2 {{ color: #1d4ed8; }}
  pre {{ font-size: 15px; }}
  footer, header {{ font-size: 11px; color: #64748b; }}
---

<!-- _class: lead -->
# Lecture {n} — {title}
**{unit}**
{topic}
{lo}
Notes: `lectures/{folder}/{file}`

"""


def parse(path):
    text = path.read_text()
    title_line = text.splitlines()[0]
    n, title = re.match(r"# Lecture (\d+) — (.+)", title_line).groups()
    field = lambda key: (re.search(rf"\*\*{key}:?\*\*:?\s*(.+)", text) or [None, ""])[1].strip()
    unit_m = re.search(r"\*\*(Unit \d+:)\*\*\s*(.+)", text)
    unit = f"{unit_m.group(1)} {unit_m.group(2).strip()}" if unit_m else ""
    slides = []
    for block in re.findall(r"```\n=+\nSLIDE \d+: (.+?)\n=+\n(.*?)```", text, flags=re.S):
        stitle, body = block
        if "Speaker Bullets:" in body:
            content, bullets = body.split("Speaker Bullets:", 1)
        else:
            content, bullets = body, ""
        slides.append((stitle.strip(), content.rstrip(), bullets.strip()))
    return n, title, unit, field("Syllabus Topic"), field("Primary Learning Outcome"), slides


def deck(path):
    n, title, unit, topic, lo, slides = parse(path)
    out = FRONT.format(n=n, title=title.replace('"', "'"), unit=unit, topic=f"Syllabus topic: {topic}" if topic else "",
                       lo=f"Learning outcome: {lo}" if lo else "", folder=path.parent.name, file=path.name)
    for k, (st, content, bullets) in enumerate(slides, start=1):
        out += f"---\n\n## {k}. {st}\n\n"
        if content.strip():
            out += "```text\n" + content.strip("\n") + "\n```\n\n"
        if bullets:
            lines = [l.strip() for l in bullets.splitlines()]
            merged = []
            for l in lines:
                if l.startswith("* "):
                    merged.append(l[2:])
                elif merged and l:
                    merged[-1] += " " + l
            out += "\n".join(f"- {m}" for m in merged) + "\n\n"
    return out, len(slides)


def main():
    total = 0
    for lec in sorted(LECT.glob("U0*/L*.md")):
        text, k = deck(lec)
        dest = SLIDES / lec.parent.name / f"{lec.name.split('_')[0]}_slides.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
        total += 1
        assert k >= 5, f"{lec.name}: only {k} slides parsed"
    print(f"wrote {total} decks")


if __name__ == "__main__":
    main()
