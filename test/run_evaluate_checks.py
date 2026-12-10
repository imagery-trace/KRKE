"""Test the agreement script extraction/evaluate.py.

1. Cohen's kappa, precision / recall / F1 and the field statistics on small hand-worked cases.
2. Image matching on invented lines: the best partner wins whatever the order of the ids, each
   realization is used once, and different lines never match.
3. The real tables: the per-group counts agree with extraction/adjudication/differences.md (--check),
   the committed results are what the script writes now, and two runs give the same files.

Usage (from the repository root):  python3 test/run_evaluate_checks.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "extraction"))

from evaluate import OUT_CSV, OUT_MD, align, field_stats, kappa, prf  # noqa: E402

failures = 0


def report(ok, label, detail=""):
    global failures
    print(f"{'PASS' if ok else 'FAIL'}  {label}{(' - ' + detail) if detail and not ok else ''}")
    failures += not ok


def close(a, b):
    return a is not None and abs(a - b) < 1e-9


# ---------------------------------------------------------------- 1. statistics

# 50 items: 20 yes/yes, 5 yes/no, 10 no/yes, 15 no/no. po = 0.70, pe = 0.25 + 0.25 = 0.50, kappa = 0.40
pairs = [("y", "y")] * 20 + [("y", "n")] * 5 + [("n", "y")] * 10 + [("n", "n")] * 15
report(close(kappa(pairs), 0.4), "kappa of a worked 2 x 2 table is 0.40", str(kappa(pairs)))
report(close(kappa([("a", "a"), ("b", "b"), ("c", "c")]), 1.0), "kappa of perfect agreement on three values is 1")
report(kappa([("a", "a")] * 5) is None, "kappa is undefined when both sides always wrote one value")
report(kappa([]) is None, "kappa of no items is undefined")
# opposite answers on two balanced values: po = 0, pe = 0.5, kappa = -1
report(close(kappa([("y", "n"), ("n", "y")] * 3), -1.0), "kappa of systematic disagreement is -1")

p, r, f = prf(8, 10, 16)
report(close(p, 0.8) and close(r, 0.5) and close(f, 2 * 0.8 * 0.5 / 1.3), "precision, recall and F1 of 8 / 10 / 16")
report(prf(0, 0, 5) == (0.0, 0.0, 0.0), "precision, recall and F1 with nothing found are 0")

rows = [({"tone": "Lonely"}, {"tone": "Lonely"}),
        ({"tone": "Lonely"}, {"tone": ""}),
        ({"tone": ""}, {"tone": ""}),
        ({"tone": "Sad"}, {"tone": "Lonely"})]
s = field_stats(rows, "tone")
report(s["n"] == 4 and s["agree"] == 2, "field statistics, all: 2 of 4 agree (empty = empty counts)", str(s))
report(s["n_filled"] == 2 and s["agree_filled"] == 1, "field statistics, both filled: 1 of 2 agree", str(s))


# ---------------------------------------------------------------- 2. matching

def item(rid, line, surface, label=None):
    return {"realization_id": rid, "line_id": line, "surface_form": surface, "label": label or surface}


def run(a_items, b_items):
    return align(None, None, a_items, b_items, label_a=lambda r: r["label"], label_b=lambda r: r["label"])


def ids(pairs):
    return sorted((x["realization_id"], y["realization_id"]) for x, y in pairs)


# 巴山 must go to 巴山, not to 巴山夜雨, even when 巴山夜雨 has the smaller id
for order in ("a", "z"):
    a = [item("x1", "L2", "巴山")]
    b = [item(f"{order}_long", "L2", "巴山夜雨"), item("m_short", "L2", "巴山")]
    pairs, only_a, only_b = run(a, b)
    report(ids(pairs) == [("x1", "m_short")] and [y["realization_id"] for y in only_b] == [f"{order}_long"],
           f"the same label wins over a longer surface (long id first: {order == 'a'})", str(ids(pairs)))

# one realization is used once: 寒江雪 against 寒江 + 雪 gives one pair and one unmatched
pairs, only_a, only_b = run([item("x1", "L4", "寒江雪", "雪")], [item("y1", "L4", "寒江"), item("y2", "L4", "雪")])
report(ids(pairs) == [("x1", "y2")] and len(only_b) == 1, "a realization is matched only once", str(ids(pairs)))

# shared characters on different lines never match
pairs, only_a, only_b = run([item("x1", "L1", "月")], [item("y1", "L2", "月")])
report(not pairs and len(only_a) == 1 and len(only_b) == 1, "different lines never match")

# no shared character, no match, even on the same line
pairs, _, _ = run([item("x1", "L1", "床")], [item("y1", "L1", "月")])
report(not pairs, "no shared character, no match")

# the result does not depend on the order of the input lists
a = [item("x1", "L1", "江枫"), item("x2", "L1", "渔火")]
b = [item("y1", "L1", "渔火"), item("y2", "L1", "枫")]
report(ids(run(a, b)[0]) == ids(run(a[::-1], b[::-1])[0]) == [("x1", "y2"), ("x2", "y1")],
       "matching does not depend on the order of the rows")


# ---------------------------------------------------------------- 3. the real tables

before = {p: p.read_bytes() if p.exists() else None for p in (OUT_MD, OUT_CSV)}
res = subprocess.run([sys.executable, str(ROOT / "extraction" / "evaluate.py"), "--check"],
                     capture_output=True, text=True, cwd=ROOT)
last = res.stdout.strip().splitlines()[-1] if res.stdout.strip() else res.stderr.strip()
report(res.returncode == 0 and last == "check: all counts agree",
       "the counts agree with extraction/adjudication/differences.md", last)
for p, old in before.items():
    report(old == p.read_bytes(), f"{p.relative_to(ROOT)} is up to date (re-run extraction/evaluate.py and commit it)")

# the output must not depend on Python's string hashing, which changes from run to run
import os  # noqa: E402
outputs = []
for seed in ("1", "2"):
    subprocess.run([sys.executable, str(ROOT / "extraction" / "evaluate.py")], capture_output=True, cwd=ROOT,
                   env={**os.environ, "PYTHONHASHSEED": seed})
    outputs.append([p.read_bytes() for p in (OUT_MD, OUT_CSV)])
report(outputs[0] == outputs[1], "two runs with different hash seeds write the same files")

# --check must notice a wrong count: change one count and one explained tie, and expect a failure each time
import contextlib  # noqa: E402
import io  # noqa: E402
import evaluate  # noqa: E402
captured = {}
real_check = evaluate.check
evaluate.check = lambda rep: captured.setdefault("rep", rep) and 0
with contextlib.redirect_stdout(io.StringIO()):
    evaluate.main(["--check"])
evaluate.check = real_check
rep = captured["rep"]
with contextlib.redirect_stdout(io.StringIO()):
    real_result = real_check(rep)
report(real_result == 0, "--check passes on the real counts")
for key in (("Group 1", "outcome"), ("Group 2", "symbolism")):
    saved = rep.check[key]
    rep.check[key] = {**saved, "agree": saved["agree"] - 1}
    with contextlib.redirect_stdout(io.StringIO()):
        result = real_check(rep)
    rep.check[key] = saved
    report(result == 1, f"--check fails when the {key[0]} {key[1]} count is changed")

for p, old in before.items():
    if old is not None:
        p.write_bytes(old)

print(f"\n{failures} failure(s)" if failures else "\nall checks passed")
sys.exit(1 if failures else 0)
