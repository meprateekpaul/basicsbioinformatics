"""
build_all.py - generate, execute and verify every notebook of Basics of Genomics &
Proteomics (CBBI-504).

    python builder/build_all.py            # generate + execute + verify all units
    python builder/build_all.py --units 1 3

What it checks (NOTEBOOK_GUIDE.md section 8):
  * course (C) notebooks run top to bottom on a fresh kernel; saved with outputs cleared
  * practice solutions and quiz keys run top to bottom and pass every check; saved with outputs
  * student practice copies run without error up to the first TODO cell; saved cleared
  * student quiz copies run top to bottom (all answers blank); saved cleared
  * each notebook finishes in under two minutes
Run it from a machine without network access to confirm the offline fallbacks.
"""

import argparse
import shutil
import sys
import time
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COURSE_ROOT))

import nbformat as nbf  # noqa: E402
from builder.common import NOTEBOOKS_DIR, clear_outputs, execute  # noqa: E402
from builder import unit01, unit02, unit03, unit04  # noqa: E402

GENERATORS = {1: unit01.generate, 2: unit02.generate, 3: unit03.generate, 4: unit04.generate}


def kind(path: Path) -> str:
    n = path.name
    if "solutions" in path.parts:
        return "key" if n.endswith("_Key.ipynb") else "solution"
    part = n.split("_")[1]
    return {"C": "course", "P": "practice", "Q": "quiz"}[part[0]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", nargs="*", type=int, default=[1, 2, 3, 4])
    ap.add_argument("--no-exec", action="store_true")
    a = ap.parse_args()
    paths = []
    for u in a.units:
        print(f"Generating unit {u} ...")
        paths += GENERATORS[u]()
    if a.no_exec:
        return
    rows, failed = [], 0
    for p in paths:
        k = kind(p)
        try:
            if k in ("solution", "key"):
                dt = execute(p, keep_outputs=True)
            elif k == "practice":
                dt = execute(p, upto_todo=True, keep_outputs=False)
            else:  # course or quiz: run fully, then store cleared
                dt = execute(p, keep_outputs=False)
            status = "PASS" if dt < 120 else "SLOW"
        except Exception as e:  # noqa: BLE001
            dt, status = 0.0, f"FAIL: {str(e).splitlines()[-1][:120] if str(e) else e!r}"
            failed += 1
        if k not in ("solution", "key"):
            with open(p, encoding="utf-8") as fh:
                nb = nbf.read(fh, as_version=4)
            clear_outputs(nb)
            with open(p, "w", encoding="utf-8") as fh:
                nbf.write(nb, fh)
        rows.append((p.relative_to(COURSE_ROOT).as_posix(), k, status, dt))
        print(f"  {status:5} {dt:6.1f}s  {k:9} {p.name}")
    out = COURSE_ROOT / "outputs"
    if out.exists():
        shutil.rmtree(out)          # notebook outputs are not part of the repository
    print(f"\n{len(rows) - failed}/{len(rows)} notebooks passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
