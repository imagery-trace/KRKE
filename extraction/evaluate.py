"""Measure how far the annotations agree (standard library only).

Run from the repository root:

    python3 extraction/evaluate.py            # writes extraction/agreement-results.md and
                                              #        extraction/agreement-disagreements.csv
    python3 extraction/evaluate.py --check    # also re-checks the counts against
                                              #        extraction/adjudication/differences.md

What is compared

1. Main annotation (16 poems). Each poem was annotated by two annotators
   (extraction/annotations/main/annotator-*). Their tables are compared pair by
   pair, on the poems both annotated: which images they marked, and the values
   they gave to the images both marked.
2. Effect of adjudication. Each annotator's table is compared with the final
   data in data/ on that annotator's poems.
3. Pilot (4 poems): the pilot draft (claude-v0.3) and the pilot tables of B and C,
   with each other and with the final data.
4. Baseline. A dictionary lookup finds images in the Chinese lines; its result
   is scored against the final data on all 20 poems.

How images are matched

The annotators used different image_ids, so images are not matched by id.
Two Chinese image realizations match when they are on the same line and their
surface forms share at least one character (江枫 / 枫 match). Among several
candidates the pair whose labels are the same or contain each other (an
identical label before a contained one), then the pair where one surface
contains the other (an identical surface first), then the pair sharing more
characters is taken first, over the whole line; each realization is used
once. This is the method of extraction/adjudication/differences.md, so the
counts can be checked against it (--check).

How agreement is measured

- Image identification: matched images, images only one side marked, and the
  positive specific agreement 2 x matched / (images of X + images of Y). When
  one side is the final data, the same counts give precision, recall and F1.
- Values of matched images: observed agreement and Cohen's kappa. Two
  conventions are reported. "All": an empty cell counts as a value of its own,
  so filling against leaving empty is a disagreement. "Both filled": only items
  where both sides wrote a value (the convention of the adjudication records).
  Kappa is undefined (shown as -) when the expected agreement is 1, for example
  when both sides always wrote the same single value. With a few dozen items,
  kappa is only a rough guide.
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANN = ROOT / "extraction" / "annotations"
FINAL = ROOT / "data"
OUT_MD = ROOT / "extraction" / "agreement-results.md"
OUT_CSV = ROOT / "extraction" / "agreement-disagreements.csv"
DIFF_REPORT = ROOT / "extraction" / "adjudication" / "differences.md"

GROUPS = [
    # name, annotator X, annotator Y, adjudicator, poems
    ("Group 1", "A", "B", "C", ("denggao", "chunwang", "yueyeyishedi", "xiangsi")),
    ("Group 2", "B", "C", "A", ("shanjuqiuming", "niaomingjian", "zhulikuan", "chunxiao", "jiangxue", "huanghelousong")),
    ("Group 3", "A", "C", "B", ("chan", "yeyujibei", "yongliu", "guohuaqinggong", "qiuxi", "zaofabaidicheng")),
]
PILOT = ("jingyesi", "shangshanzaoxing", "fengqiaoyebo", "xiariannantingxinda")

# Values of a matched image that are compared, in report order.
FIELDS = [
    ("label_zh", "label (label_zh)"),
    ("surface", "surface form"),
    ("modality_zh", "modality, Chinese"),
    ("tone_zh", "tone, Chinese"),
    ("presence_zh", "presence, Chinese"),
    ("borderline", "BORDERLINE flag"),
    ("en_counterpart", "has an English counterpart"),
    ("modality_en", "modality, English"),
    ("tone_en", "tone, English"),
    ("presence_en", "presence, English"),
    ("outcome", "outcome"),
    ("symbolism_lost", "symbolism_lost"),
    ("symbolism_explained", "symbolism_explained"),
    ("symbolism", "symbolism (image)"),
    ("conventional_connotation", "conventional_connotation (image)"),
    ("referent_category", "referent_category (image)"),
]
# Fields for which kappa is not meaningful (free text, not a category).
TEXT_FIELDS = {"label_zh", "surface"}
LINE_FIELDS = [
    ("connection_mode", "connection_mode"),
    ("has_emotional_turn", "emotional turn"),
]
LR_FIELDS = [
    ("juxtaposition_broken", "juxtaposition_broken"),
    ("added_connective", "added_connective"),
    ("turn_lost", "turn_lost"),
]
STOP = {"a", "an", "the", "of", "my", "his", "her", "your", "their", "our", "its", "is", "are", "was", "and", "in", "on", "to"}


# ---------------------------------------------------------------- loading

def read(folder, name):
    with open(folder / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def poem_of(line_id):
    return line_id.split("_")[0]


def line_no(line_id):
    return int(line_id.rsplit("_L", 1)[1])


def presence(real):
    """Presence: its own column in data/; at the start of the note in the annotators' tables."""
    if real is None:
        return ""
    if real.get("presence"):
        return real["presence"]
    m = re.match(r"\s*PRESENCE\??:\s*(Perceived|Remembered|Imagined)", real.get("note") or "")
    return m.group(1) if m else "Perceived"


class Annotation:
    """One annotation set (a folder with the CSV tables), restricted to some poems."""

    def __init__(self, name, folder, poems, unannotated=()):
        self.name = name
        # fields the codebook this set followed did not have, or left empty: not compared for this set
        self.unannotated = set(unannotated)
        keep = lambda line_id: poem_of(line_id) in poems
        self.real = {r["realization_id"]: r for r in read(folder, "realizations") if keep(r["line_id"])}
        self.img = {r["image_id"]: r for r in read(folder, "images")}
        self.rend = []
        for r in read(folder, "renderings"):
            ref = self.real.get(r["source_realization_id"]) or self.real.get(r["target_realization_id"])
            if ref:
                self.rend.append(r)
        self.by_src = {r["source_realization_id"]: r for r in self.rend if r["source_realization_id"]}
        self.lines = {r["line_id"]: r for r in read(folder, "lines") if keep(r["line_id"])}
        self.lr = {r["source_line_id"]: r for r in read(folder, "line_renderings") if keep(r["source_line_id"])}
        self.zh = sorted((r for r in self.real.values() if r["lang"] == "zh"), key=lambda r: r["realization_id"])
        self.added = [r for r in self.rend if not r["source_realization_id"] and r["target_realization_id"]]
        self.poems = sorted({poem_of(r["line_id"]) for r in self.zh})

    def label(self, real):
        return self.img.get(real["image_id"], {}).get("label_zh", "")

    def values(self, real):
        """Everything compared for one Chinese image realization."""
        r = self.by_src.get(real["realization_id"])
        t = self.real.get(r["target_realization_id"]) if r and r["target_realization_id"] else None
        img = self.img.get(real["image_id"], {})
        return {
            "label_zh": img.get("label_zh", ""),
            "surface": real["surface_form"],
            "modality_zh": real["sensory_modality"],
            "tone_zh": real["contextual_tone"],
            "presence_zh": presence(real),
            "borderline": "yes" if "BORDERLINE" in (real.get("note") or "") else "",
            "en_counterpart": "yes" if t else "no",
            "modality_en": t["sensory_modality"] if t else "",
            "tone_en": t["contextual_tone"] if t else "",
            "presence_en": presence(t) if t else "",
            "outcome": r["outcome"] if r else "",
            "symbolism_lost": r["symbolism_lost"] if r else "",
            "symbolism_explained": r["symbolism_explained"] if r else "",
            "symbolism": img.get("symbolism", ""),
            "conventional_connotation": img.get("conventional_connotation", ""),
            "referent_category": img.get("referent_category", ""),
            "_target": t["surface_form"] if t else "",
        }


# ---------------------------------------------------------------- matching

def align(a, b, a_items=None, b_items=None, label_a=None, label_b=None):
    """Match Chinese image realizations of two sets (see the module docstring).

    a_items / b_items: lists of dicts with line_id, surface_form, realization_id (default: the sets' zh lists).
    Returns (pairs, only_a, only_b)."""
    a_items = a.zh if a_items is None else a_items
    b_items = b.zh if b_items is None else b_items
    label_a = label_a or (lambda r: a.label(r))
    label_b = label_b or (lambda r: b.label(r))
    cand = []
    for i, x in enumerate(sorted(a_items, key=lambda r: r["realization_id"])):
        for j, y in enumerate(sorted(b_items, key=lambda r: r["realization_id"])):
            if x["line_id"] != y["line_id"]:
                continue
            sx, sy = x["surface_form"], y["surface_form"]
            common = len(set(sx) & set(sy))
            if not common:
                continue
            lx, ly = label_a(x), label_b(y)
            score = (bool(lx and ly and (lx == ly or lx in ly or ly in lx)), bool(lx and lx == ly),
                     sx in sy or sy in sx, sx == sy, common)
            cand.append((score, -i, -j, x, y))
    # best candidates first, so that a better partner is never taken by a weaker one
    cand.sort(key=lambda c: c[:3], reverse=True)
    pairs, used_a, used = [], set(), set()
    for _, _, _, x, y in cand:
        if x["realization_id"] in used_a or y["realization_id"] in used:
            continue
        pairs.append((x, y))
        used_a.add(x["realization_id"])
        used.add(y["realization_id"])
    pairs.sort(key=lambda p: p[0]["realization_id"])
    matched = {x["realization_id"] for x, _ in pairs}
    return (pairs, [x for x in a_items if x["realization_id"] not in matched],
            [y for y in b_items if y["realization_id"] not in used])


def overlaps_matched(item, pairs, side):
    """An unmatched image that shares characters with a matched one on the same line: a segmentation difference
    (one side split what the other kept together, as 寒江雪 against 寒江 + 雪)."""
    for p in pairs:
        other = p[side]
        if other["line_id"] == item["line_id"] and set(other["surface_form"]) & set(item["surface_form"]):
            return True
    return False


def words(text):
    return {w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


def align_added(a, b):
    """Match Added images (English only) by English line and shared content words."""
    def items(s):
        out = []
        for r in s.added:
            t = s.real[r["target_realization_id"]]
            out.append((t["line_id"].replace("_en_", "_"), t["surface_form"], r))
        return out
    ia, ib = items(a), items(b)
    pairs, used = [], set()
    for la, sa, ra in ia:
        for k, (lb, sb, rb) in enumerate(ib):
            if k not in used and la == lb and words(sa) & words(sb):
                pairs.append((sa, sb))
                used.add(k)
                break
    return ia, ib, pairs


# ---------------------------------------------------------------- statistics

def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(x == y for x, y in pairs) / n
    ca, cb = Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    if pe == 1:
        return None
    return (po - pe) / (1 - pe)


def fmt_k(k):
    return "–" if k is None else f"{k:.2f}"


def pct(a, n):
    return "–" if not n else f"{100 * a / n:.0f}%"


def field_stats(rows, key):
    """rows: list of (values X, values Y). Returns a dict of counts for one field."""
    both = [(vx[key], vy[key]) for vx, vy in rows]
    filled = [(x, y) for x, y in both if x and y]
    text = key in TEXT_FIELDS
    return dict(
        n=len(both), agree=sum(x == y for x, y in both),
        kappa_all=None if text else kappa([(x or "∅", y or "∅") for x, y in both]),
        n_filled=len(filled), agree_filled=sum(x == y for x, y in filled),
        kappa_filled=None if text else kappa(filled),
    )


def prf(tp, n_pred, n_gold):
    p = tp / n_pred if n_pred else 0.0
    r = tp / n_gold if n_gold else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f


# ---------------------------------------------------------------- baseline

def baseline(final_all):
    """Dictionary lookup: for each poem, the surface forms and labels of all images annotated in the other poems
    are searched in its Chinese lines, longest first, without overlaps. Scored against the final data."""
    by_poem = defaultdict(list)
    for r in final_all.zh:
        by_poem[poem_of(r["line_id"])].append(r)
    lines = {lid: r["text_zh"] for lid, r in final_all.lines.items()}
    results, tp_all, pred_all, gold_all = [], 0, 0, 0
    examples = {"missed": [], "false": []}
    for poem in sorted(by_poem):
        lexicon = set()
        for other, reals in by_poem.items():
            if other == poem:
                continue
            for r in reals:
                lexicon.add(r["surface_form"])
                lab = final_all.label(r)
                if lab:
                    lexicon.add(lab)
        # longest first; words of the same length in a fixed order, so every run gives the same result
        lexicon = sorted((w for w in lexicon if w), key=lambda w: (-len(w), w))
        pred = []
        for lid, text in lines.items():
            if poem_of(lid) != poem:
                continue
            taken = [False] * len(text)
            for w in lexicon:
                start = text.find(w)
                while start != -1:
                    if not any(taken[start:start + len(w)]):
                        for i in range(start, start + len(w)):
                            taken[i] = True
                        pred.append({"line_id": lid, "surface_form": w, "realization_id": f"{lid}#{start}"})
                    start = text.find(w, start + 1)
        pred.sort(key=lambda r: (line_no(r["line_id"]), int(r["realization_id"].split("#")[1])))
        gold = by_poem[poem]
        pairs, only_pred, only_gold = align(None, final_all, pred, gold,
                                            label_a=lambda r: r["surface_form"], label_b=final_all.label)
        tp_all += len(pairs)
        pred_all += len(pred)
        gold_all += len(gold)
        results.append((poem, len(gold), len(pred), len(pairs)))
        examples["missed"] += [f"{poem} L{line_no(r['line_id'])} {r['surface_form']}" for r in only_gold]
        examples["false"] += [f"{poem} L{line_no(r['line_id'])} {r['surface_form']}" for r in only_pred]
    return results, (tp_all, pred_all, gold_all), examples


# ---------------------------------------------------------------- report

class Report:
    def __init__(self):
        self.md = []
        self.dis = []      # disagreement rows for the CSV
        self.check = {}    # (group, field) -> stats, for --check

    def w(self, text=""):
        self.md.append(text)

    def table(self, header, rows):
        self.w("| " + " | ".join(header) + " |")
        self.w("|" + "---|" * len(header))
        for r in rows:
            self.w("| " + " | ".join(str(c) for c in r) + " |")
        self.w()


def short(real):
    return f"{poem_of(real['line_id'])} L{line_no(real['line_id'])} {real['surface_form']}"


def compare_sets(rep, title, X, Y, final=None, group=None, record_check=False):
    """Pairwise comparison of two annotation sets on the poems they share."""
    pairs, only_x, only_y = align(X, Y)
    seg_x = [r for r in only_x if overlaps_matched(r, pairs, 1)]
    seg_y = [r for r in only_y if overlaps_matched(r, pairs, 0)]
    nx, ny, m = len(X.zh), len(Y.zh), len(pairs)
    rep.w(f"**Image identification.** {X.name}: {nx} Chinese image realizations; {Y.name}: {ny}; matched {m}; "
          f"only {X.name}: {len(only_x)} (of which {len(seg_x)} segmentation differences); "
          f"only {Y.name}: {len(only_y)} (of which {len(seg_y)} segmentation differences). "
          f"Positive specific agreement: {2 * m / (nx + ny):.2f}.")
    rep.w()
    if only_x or only_y:
        rep.w(f"Only {X.name}: " + (", ".join(short(r) + (" (segmentation)" if r in seg_x else "") for r in only_x) or "none") + ".  ")
        rep.w(f"Only {Y.name}: " + (", ".join(short(r) + (" (segmentation)" if r in seg_y else "") for r in only_y) or "none") + ".")
        rep.w()
    fin_pairs = {}
    if final is not None:
        fp, _, _ = align(X, final)
        fin_pairs = {x["realization_id"]: y for x, y in fp}
    rows = [(X.values(x), Y.values(y)) for x, y in pairs]
    skip = X.unannotated | Y.unannotated
    out = []
    for key, name in FIELDS:
        if key in skip:
            who = ", ".join(S.name for S in (X, Y) if key in S.unannotated)
            out.append([name, "–", f"not annotated ({who})", "–", "–", "–", "–"])
            continue
        s = field_stats(rows, key)
        out.append([name, s["n"], f"{s['agree']} ({pct(s['agree'], s['n'])})", fmt_k(s["kappa_all"]),
                    s["n_filled"], f"{s['agree_filled']} ({pct(s['agree_filled'], s['n_filled'])})", fmt_k(s["kappa_filled"])])
        if record_check:
            rep.check[(group, key)] = s
    rep.w(f"**Values of the {m} matched images.**")
    rep.w()
    rep.table(["field", "n", "agree (all)", "kappa (all)", "both filled", "agree (both filled)", "kappa (both filled)"], out)
    # disagreement rows
    for (x, y), (vx, vy) in zip(pairs, rows):
        fv = final.values(fin_pairs[x["realization_id"]]) if final is not None and x["realization_id"] in fin_pairs else None
        for key, _ in FIELDS:
            if key not in skip and vx[key] != vy[key]:
                rep.dis.append([title, X.name, Y.name, poem_of(x["line_id"]), line_no(x["line_id"]),
                                x["surface_form"], y["surface_form"], key, vx[key], vy[key],
                                "" if fv is None else fv[key]])
    # Added images
    ia, ib, ap = align_added(X, Y)
    rep.w(f"**Added images** (English only): {X.name} {len(ia)}, {Y.name} {len(ib)}, matched {len(ap)}"
          + (": " + ", ".join(f"{a} / {b}" for a, b in ap) if ap else "") + ".")
    rep.w()
    # line level
    common = sorted(set(X.lines) & set(Y.lines), key=lambda l: (poem_of(l), line_no(l)))
    lrows = []
    for key, name in LINE_FIELDS:
        vals = []
        for l in common:
            vx, vy = X.lines[l][key], Y.lines[l][key]
            if key == "has_emotional_turn":
                vx, vy = ("true" if vx == "true" else ""), ("true" if vy == "true" else "")
            vals.append((vx, vy))
            if vx != vy:
                rep.dis.append([title, X.name, Y.name, poem_of(l), line_no(l), "", "", key, vx, vy,
                                "" if final is None else final.lines.get(l, {}).get(key, "")])
        k = kappa([(a or "∅", b or "∅") for a, b in vals])
        lrows.append([name, len(vals), f"{sum(a == b for a, b in vals)} ({pct(sum(a == b for a, b in vals), len(vals))})", fmt_k(k)])
    both_lr = sorted(set(X.lr) & set(Y.lr))
    for key, name in LR_FIELDS:
        vals = [(X.lr[l][key], Y.lr[l][key]) for l in both_lr if X.lr[l][key] or Y.lr[l][key]]
        k = None if key == "added_connective" else kappa([(a or "∅", b or "∅") for a, b in vals])
        lrows.append([name + " (lines both have a row for)", len(vals), f"{sum(a == b for a, b in vals)} ({pct(sum(a == b for a, b in vals), len(vals))})", fmt_k(k)])
    rep.w(f"**Line level** ({len(common)} lines; line_renderings: {X.name} {len(X.lr)} rows, {Y.name} {len(Y.lr)} rows, {len(both_lr)} lines in both).")
    rep.w()
    rep.table(["field", "n", "agree", "kappa (empty as a value)"], lrows)
    return dict(nx=nx, ny=ny, m=m, rows=rows, pairs=pairs)


def against_final(rep, A, F, label):
    """One annotation set against the final data on the same poems: identification and changed values."""
    pairs, only_a, only_f = align(A, F)
    p, r, f = prf(len(pairs), len(A.zh), len(F.zh))
    unchanged = changed = 0
    per_field = Counter()
    # fields the set could not annotate are left out: their emptiness says nothing about the adjudication
    filled = {k for k, _ in FIELDS} - A.unannotated
    per_field["_unfilled"] = set(A.unannotated)
    for x, y in pairs:
        va, vf = A.values(x), F.values(y)
        diff = [k for k, _ in FIELDS if k in filled and va[k] != vf[k]]
        per_field.update(diff)
        if diff:
            changed += 1
        else:
            unchanged += 1
    row = [label, len(A.zh), len(F.zh), len(pairs), unchanged, changed, len(only_a), len(only_f),
           f"{p:.2f}", f"{r:.2f}", f"{f:.2f}"]
    return row, per_field, len(pairs)


def main(argv):
    rep = Report()
    final_all = Annotation("final", FINAL, set(p for g in GROUPS for p in g[4]) | set(PILOT))
    sets = {k: ANN / "main" / f"annotator-{k}" for k in "ABC"}

    rep.w("# Agreement results")
    rep.w()
    rep.w("Generated by `python3 extraction/evaluate.py`; do not edit by hand. How the numbers are computed is "
          "explained at the top of the script. Every disagreement is listed in `extraction/agreement-disagreements.csv`.")
    rep.w()
    rep.w("Reading the tables: *n* is the number of items compared. *All* counts an empty cell as a value of its own; "
          "*both filled* keeps only items where both sides wrote a value. Kappa is Cohen's kappa (– = undefined: "
          "the expected agreement is 1). Label, surface form and added_connective are free text, so they get no kappa.")
    rep.w()
    rep.w("Caveats. (1) The final data was built from one annotator's table per group (group 1 from B, groups 2 "
          "and 3 from C) and then corrected by the adjudication, so in section 2 the base annotator is expected to "
          "agree more with the final data. (2) In the pilot, the final data was built from the pilot draft "
          "(claude-v0.3) checked against B and C, and B and C used codebook v0.2, the draft v0.3; differences "
          "there mix disagreement with the change of rules; fields that v0.2 did not have are not compared (section 3). "
          "(3) The annotators' tables record presence in the note (`PRESENCE:` or `PRESENCE?:`, both read as the "
          "value; no note means Perceived).")
    rep.w()

    # 1. inter-annotator
    rep.w("## 1. Main annotation: agreement between the two annotators of each group")
    rep.w()
    pooled = []
    ident = []
    for name, x, y, adj, poems in GROUPS:
        X = Annotation(x, sets[x], set(poems))
        Y = Annotation(y, sets[y], set(poems))
        F = Annotation("final", FINAL, set(poems))
        rep.w(f"### {name}: {x} and {y} (adjudicated by {adj}); {', '.join(poems)}")
        rep.w()
        res = compare_sets(rep, name, X, Y, final=F, group=name, record_check=True)
        ident.append([name, f"{x} + {y}", res["nx"], res["ny"], res["m"], f"{2 * res['m'] / (res['nx'] + res['ny']):.2f}"])
        pooled += res["rows"]
    rep.w("### All three groups together")
    rep.w()
    rep.table(["group", "annotators", "images X", "images Y", "matched", "positive specific agreement"], ident)
    out = []
    for key, name in FIELDS:
        s = field_stats(pooled, key)
        out.append([name, s["n"], f"{s['agree']} ({pct(s['agree'], s['n'])})", fmt_k(s["kappa_all"]),
                    s["n_filled"], f"{s['agree_filled']} ({pct(s['agree_filled'], s['n_filled'])})", fmt_k(s["kappa_filled"])])
    rep.table(["field", "n", "agree (all)", "kappa (all)", "both filled", "agree (both filled)", "kappa (both filled)"], out)

    # 2. against final
    rep.w("## 2. Effect of adjudication: each annotator against the final data")
    rep.w()
    rep.w("Per annotator and group, on that group's poems. *Unchanged*: a matched image whose compared values are all "
          "the same in the final data; *changed*: at least one value differs; *removed*: the annotator's image is not "
          "in the final data (ruled out, or merged into another); *added*: an image of the final data the annotator "
          "did not mark. Precision, recall and F1 treat the final data as the reference for image identification.")
    rep.w()
    rows, field_rows, totals = [], defaultdict(Counter), Counter()
    for name, x, y, adj, poems in GROUPS:
        F = Annotation("final", FINAL, set(poems))
        for k in (x, y):
            A = Annotation(k, sets[k], set(poems))
            row, per_field, m = against_final(rep, A, F, f"{name}, {k}")
            rows.append(row)
            field_rows[k].update({f: c for f, c in per_field.items() if f != "_unfilled"})
            totals[k] += m
    rep.table(["annotator", "images", "final", "matched", "unchanged", "changed", "removed", "added", "precision", "recall", "F1"], rows)
    rep.w("Share of matched images whose value the adjudication kept, per annotator over both of their groups:")
    rep.w()
    rep.table(["field"] + [f"{k} (n = {totals[k]})" for k in "ABC"],
              [[name] + [pct(totals[k] - field_rows[k][key], totals[k]) for k in "ABC"] for key, name in FIELDS])

    # 3. pilot
    rep.w("## 3. Pilot (4 poems): pilot draft and annotators")
    rep.w()
    # referent_category is not annotated in the pilot (codebook section 3); presence entered the codebook
    # in v0.3 (section 5.1), after B and C had annotated the pilot with v0.2
    P = {k: Annotation(k, ANN / "pilot" / d, set(PILOT), unannotated=u) for k, d, u in
         (("Draft", "claude-v0.3", {"referent_category"}),
          ("B", "annotator-B", {"referent_category", "presence_zh", "presence_en"}),
          ("C", "annotator-C", {"referent_category", "presence_zh", "presence_en"}))}
    Fp = Annotation("final", FINAL, set(PILOT))
    rows = []
    pf = {}
    for k in ("Draft", "B", "C"):
        row, per_field, m = against_final(rep, P[k], Fp, k)
        rows.append(row)
        pf[k] = (per_field, m)
    rep.w("### Against the final data")
    rep.w()
    rep.table(["set", "images", "final", "matched", "unchanged", "changed", "removed", "added", "precision", "recall", "F1"], rows)
    rep.w("Share of matched images whose value is the same in the final data:")
    rep.w()
    rep.table(["field"] + [f"{k} (n = {pf[k][1]})" for k in ("Draft", "B", "C")],
              [[name] + [("not annotated" if key in pf[k][0]["_unfilled"] else pct(pf[k][1] - pf[k][0][key], pf[k][1]))
                         for k in ("Draft", "B", "C")] for key, name in FIELDS])
    rep.w("*Not annotated*: the codebook leaves `referent_category` empty in the pilot (codebook section 3), and "
          "`presence` entered the codebook in v0.3 (section 5.1), after B and C had annotated the pilot with v0.2. "
          "These fields are left out of *unchanged* and *changed* above, of the pairwise tables below and of the "
          "disagreement list. The draft left `symbolism` empty for most images, where the final data writes a "
          "value; that row counts each of these as a change.")
    rep.w()
    for a, b in (("Draft", "B"), ("Draft", "C"), ("B", "C")):
        rep.w(f"### {a} and {b}")
        rep.w()
        compare_sets(rep, f"Pilot {a}-{b}", P[a], P[b], final=Fp)

    # 4. baseline
    rep.w("## 4. Baseline: dictionary lookup")
    rep.w()
    rep.w("For each poem, every surface form and label annotated in the other 19 poems of the final data is looked up "
          "in its Chinese lines (longest first, no overlaps). The hits are scored against the final data with the "
          "matching above. Only image identification is scored; the baseline gives no attributes.")
    rep.w()
    res, (tp, npred, ngold), ex = baseline(final_all)
    p, r, f = prf(tp, npred, ngold)
    rep.table(["poem", "final images", "found", "matched", "precision", "recall", "F1"],
              [[poem, g, n, m] + [f"{v:.2f}" for v in prf(m, n, g)] for poem, g, n, m in res]
              + [["**all 20**", ngold, npred, tp, f"{p:.2f}", f"{r:.2f}", f"{f:.2f}"]])
    rep.w(f"Missed by the baseline ({len(ex['missed'])}): " + ", ".join(ex["missed"]) + ".")
    rep.w()
    rep.w(f"Found but not an image of the final data ({len(ex['false'])}): " + ", ".join(ex["false"]) + ".")
    rep.w()

    OUT_MD.write_text("\n".join(rep.md).rstrip() + "\n", encoding="utf-8")
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["comparison", "X", "Y", "poem", "line", "surface X", "surface Y", "field", "value X", "value Y", "final"])
        w.writerows(rep.dis)
    print(f"wrote {OUT_MD.relative_to(ROOT)} and {OUT_CSV.relative_to(ROOT)} ({len(rep.dis)} disagreement rows)")

    if "--check" in argv:
        return check(rep)
    return 0


# Differences from the report that are explained, not errors.
KNOWN = {
    # (group, field): (script counts n / agree / both filled / agree, explanation)
    ("Group 2", "symbolism"): ((42, 27, 29, 27), "a tie: B marked 风雨声 as one image, C marked 风, 雨 and 声; the report matched B's image with C's 雨, "
                              "this script with C's 风 (equal score; the first in id order). 风 has no symbolism in C's table, 雨 has NoSymbolism"),
}
CHECKED_ROWS = 33  # 11 fields in section 9 of each of the 3 groups


def check(rep):
    """Compare the per-group counts with section 9 of each group in differences.md."""
    text = DIFF_REPORT.read_text(encoding="utf-8")
    groups = re.split(r"\n## (Group \d)", text)
    name_map = {"modality_zh": "modality_zh", "tone_zh": "tone_zh", "presence_zh": "presence_zh",
                "modality_en": "modality_en", "tone_en": "tone_en", "outcome": "outcome",
                "symbolism_lost": "symbolism_lost", "symbolism_explained": "symbolism_explained",
                "referent_category": "referent_category", "symbolism": "symbolism",
                "conventional_connotation": "conventional_connotation"}
    bad = rows = 0
    for i in range(1, len(groups), 2):
        group, body = groups[i], groups[i + 1]
        sec = body.split("### 9.")[1] if "### 9." in body else ""
        for line in sec.splitlines():
            m = re.match(r"\| (\w+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| ([\d.—–-]+) \|", line)
            if not m or m.group(1) not in name_map:
                continue
            s = rep.check.get((group, name_map[m.group(1)]))
            want = tuple(int(m.group(k)) for k in (2, 3, 4, 5))
            got = (s["n"], s["agree"], s["n_filled"], s["agree_filled"])
            k_want = m.group(6)
            k_got = fmt_k(s["kappa_filled"]).replace("–", "—")
            ok = want == got and (k_want == k_got or (k_want in "—–-" and k_got in "—–-"))
            note = ""
            if not ok and want == got and k_want == "1.00" and k_got == "—" and s["agree_filled"] == s["n_filled"]:
                ok, note = True, "  (same counts; every value identical: the report wrote kappa 1.00, this script leaves it undefined)"
            elif not ok and (group, m.group(1)) in KNOWN and KNOWN[(group, m.group(1))][0] == got:
                ok, note = True, "  (" + KNOWN[(group, m.group(1))][1] + ")"
            rows += 1
            if not ok:
                bad += 1
            print(f"{'OK  ' if ok else 'DIFF'} {group} {m.group(1):26} report n/agree/filled/agree {want} kappa {k_want}"
                  f" | script {got} kappa {k_got}{note}")
    if rows != CHECKED_ROWS:
        print(f"DIFF found {rows} rows in section 9 of differences.md, expected {CHECKED_ROWS}")
        bad += 1
    print("check:", "all counts agree" if not bad else f"{bad} differences")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
