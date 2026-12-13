"""
build_all.py - generate every notebook, execute it on a fresh kernel, and check it.

    python builder/build_all.py            # all units
    python builder/build_all.py 2 3        # only units 2 and 3
    python builder/build_all.py p          # only the practical tutorials (practicals/Sxx_*/)

Rules checked (NOTEBOOK_GUIDE.md):
- course (C) notebooks and quiz student copies run without error; saved with outputs cleared;
- practice solutions and quiz keys run without error, every check passes; saved with outputs;
- practice student copies run without error up to the first TODO cell; saved with outputs cleared;
- every notebook finishes in under two minutes.
The `outputs/` folder the notebooks write is deleted at the end.
"""

import importlib
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from builder.common import COURSE_ROOT, NOTEBOOKS_DIR, UNITS, clear_outputs, execute, save  # noqa: E402


def check_one(path: Path):
    is_sol = "solutions" in path.parts or path.name.endswith("_Solutions.ipynb")
    kind = "P" if "_Tutorial" in path.name else path.name.split("_")[1][0]   # C, P or Q (tutorials act like P)
    if kind == "P" and not is_sol:
        secs, err, nb = execute(path, allow_errors=True)
        first_todo = next(k for k, c in enumerate(nb.cells) if c.cell_type == "code" and "TODO" in c.source)
        ok = err is None or err >= first_todo
        status = "ok (runs to first TODO)" if ok else f"FAIL: error in cell {err} before first TODO {first_todo}"
    else:
        try:
            secs, err, nb = execute(path)
            ok, status = True, "ok"
        except Exception as e:  # noqa: BLE001
            return False, 0.0, f"FAIL: {str(e).splitlines()[-1][:200] if str(e) else e!r}"
        if is_sol and kind == "Q":
            text = "".join(o.get("text", "") for c in nb.cells if c.cell_type == "code" for o in c.outputs)
            if "not yet" in text:
                ok, status = False, "FAIL: key has a wrong answer"
        if is_sol and kind == "P":
            text = "".join(o.get("text", "") for c in nb.cells if c.cell_type == "code" for o in c.outputs)
            n_checks = sum(1 for c in nb.cells if c.cell_type == "code" and c.source.startswith("# Check"))
            if text.count("passed") < n_checks:
                ok, status = False, f"FAIL: only {text.count('passed')} of {n_checks} checks passed"
    if secs > 120:
        ok, status = False, f"FAIL: took {secs:.0f} s"
    if is_sol:
        save(nb, path, clear=False)
    else:
        clear_outputs(nb)
        save(nb, path, clear=True)
    return ok, secs, status


def main(units, practicals=False):
    results = []
    if practicals:
        from builder import practicals as prac
        t0 = time.time()
        paths = prac.generate()
        print(f"Practical tutorials: generated in {time.time() - t0:.1f} s")
        for p in sorted(paths):
            ok, secs, status = check_one(p)
            results.append((p.relative_to(COURSE_ROOT).as_posix(), ok, secs, status))
            print(f"  {'PASS' if ok else 'FAIL'} {secs:6.1f}s  {p.name}  {status if not ok else ''}")
    for u in units:
        mod = importlib.import_module(f"builder.unit{u:02d}")
        t0 = time.time()
        mod.generate()
        print(f"Unit {u}: generated in {time.time() - t0:.1f} s")
        for p in sorted((NOTEBOOKS_DIR / UNITS[u][0]).rglob("*.ipynb")):
            ok, secs, status = check_one(p)
            results.append((p.relative_to(COURSE_ROOT).as_posix(), ok, secs, status))
            print(f"  {'PASS' if ok else 'FAIL'} {secs:6.1f}s  {p.name}  {status if not ok else ''}")
    shutil.rmtree(COURSE_ROOT / "outputs", ignore_errors=True)
    for p in COURSE_ROOT.rglob("__pycache__"):
        shutil.rmtree(p, ignore_errors=True)
    n_ok = sum(r[1] for r in results)
    print(f"\n{n_ok} / {len(results)} notebooks passed")
    (HERE / "last_build_report.tsv").write_text(
        "notebook\tok\tseconds\tstatus\n" + "\n".join(f"{a}\t{b}\t{c:.1f}\t{d}" for a, b, c, d in results) + "\n")
    return n_ok == len(results)


if __name__ == "__main__":
    args = sys.argv[1:]
    want_p = "p" in args or not args
    us = [int(a) for a in args if a != "p"] or ([] if args else sorted(UNITS))
    sys.exit(0 if main(us, want_p) else 1)
