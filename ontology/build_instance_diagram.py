#!/usr/bin/env python3
"""Draw one image rendering of the real data as a graph of instances and write it into
index.html between the markers <!--INSTANCE--> and <!--/INSTANCE-->.

Every value in the picture is read from data/imagery-data.ttl, so it cannot drift from the data.
Usage: python3 ontology/build_instance_diagram.py [rendering id]   (default jingyesi_r_L1_yue)
"""
import html
import re
import sys
from pathlib import Path

from rdflib import Graph, Literal, URIRef

ROOT = Path(__file__).resolve().parent.parent
NS = "https://imagery-trace.github.io/KRKE/imagery#"
D = "https://imagery-trace.github.io/KRKE/data/"
RID = sys.argv[1] if len(sys.argv) > 1 else "jingyesi_r_L1_yue"

g = Graph().parse(ROOT / "data" / "imagery-data.ttl")


def p(name):
    return URIRef(NS + name)


def one(s, name):
    return g.value(s, p(name))


def local(x):
    return str(x).rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def pref(x):
    s = str(x)
    for short, base in (("rend", "rendering/"), ("real", "realization/"), ("line", "line/"),
                        ("poem", "poem/"), ("txt", "text/"), ("tr", "translation/"), ("img", "image/")):
        if s.startswith(D + base):
            return f"{short}:{s[len(D + base):]}"
    return local(s)


def text(x):
    return str(x) if x is not None else ""


rend = URIRef(D + "rendering/" + RID)
assert (rend, None, None) in g, f"no such rendering: {RID}"
src, tgt = one(rend, "sourceRealization"), one(rend, "targetRealization")
img = one(src, "realizesImage")
line_zh, line_en = one(src, "inLine"), one(tgt, "inLine")
tr = one(rend, "inTranslation")
txt_zh = next(g.subjects(p("hasLine"), line_zh))
poem = next(g.subjects(p("hasText"), txt_zh))
label_zh = next(l for l in g.objects(poem, URIRef("http://www.w3.org/2000/01/rdf-schema#label"))
                if getattr(l, "language", None) == "zh")
img_label = next(iter(g.objects(img, URIRef("http://www.w3.org/2000/01/rdf-schema#label"))), None)
img_zh = next((l for l in g.objects(img, URIRef("http://www.w3.org/2000/01/rdf-schema#label"))
               if getattr(l, "language", None) == "zh"), img_label)


def vals(s, *names):
    out = []
    for n in names:
        v = one(s, n)
        if v is not None:
            out.append(local(v) if isinstance(v, URIRef) else text(v))
    return " · ".join(out)


W, H = 250, 82
NODES = {
    "poem": (400, 14, "Poem", pref(poem), [text(label_zh)]),
    "txt": (30, 128, "SourceText", pref(txt_zh), []),
    "tr": (770, 128, "Translation", pref(tr), []),
    "lz": (30, 242, "Line", pref(line_zh), [f"{text(one(line_zh, 'text'))}  ·  line {text(one(line_zh, 'lineNumber'))}"]),
    "le": (770, 242, "Line", pref(line_en), [f"{text(one(line_en, 'text'))}  ·  line {text(one(line_en, 'lineNumber'))}"]),
    "rz": (30, 356, "ImageRealization", pref(src),
           [f"surfaceForm: {text(one(src, 'surfaceForm'))}", vals(src, "sensoryModality", "presence", "contextualTone")]),
    "re": (770, 356, "ImageRealization", pref(tgt),
           [f"surfaceForm: {text(one(tgt, 'surfaceForm'))}", vals(tgt, "sensoryModality", "presence", "contextualTone")]),
    "rd": (400, 349, "ImageRendering", pref(rend),
           [f"outcome: {local(one(rend, 'outcome'))}",
            f"symbolismLost: {text(one(rend, 'symbolismLost'))}",
            f"symbolismExplained: {text(one(rend, 'symbolismExplained'))}"]),
    "im": (400, 486, "Image", pref(img),
           [f"{text(img_zh)} · {vals(img, 'symbolism', 'conventionalConnotation')}"]),
}


def height(key):
    return 44 + 15 * max(len(NODES[key][4]), 1) + 8


def box(key):
    x, y, cls, ident, lines = NODES[key]
    f = " f" if key == "rd" else ""
    h = height(key)
    out = [f'<rect x="{x}" y="{y}" width="{W}" height="{h}" rx="3" fill="none" stroke="currentColor" stroke-width="{1.6 if key == "rd" else 1}"/>',
           f'<text x="{x+10}" y="{y+16}" class="at{f}">{html.escape(cls)}</text>',
           f'<text x="{x+10}" y="{y+34}" class="c{f}">{html.escape(ident)}</text>']
    for i, t in enumerate(lines):
        out.append(f'<text x="{x+10}" y="{y+52+15*i}" class="at">{html.escape(t)}</text>')
    return "\n".join(out)


def mid(key, side):
    x, y, *_ = NODES[key]
    h = height(key)
    return {"t": (x + W / 2, y), "b": (x + W / 2, y + h), "l": (x, y + h / 2), "r": (x + W, y + h / 2)}[side]


def arrow(a, sa, b, sb, label, lx=0, ly=-6, anchor="middle"):
    (x1, y1), (x2, y2) = mid(a, sa), mid(b, sb)
    mx, my = (x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1" marker-end="url(#ar2)"/>'
            f'<text x="{mx}" y="{my}" text-anchor="{anchor}" class="l">{label}</text>')


edges = [
    arrow("poem", "b", "txt", "t", "hasText", -38, -4),
    arrow("poem", "b", "tr", "t", "hasText", 38, -4),
    arrow("txt", "b", "lz", "t", "hasLine", 24, 2, "start"),
    arrow("tr", "b", "le", "t", "hasLine", 24, 2, "start"),
    arrow("le", "l", "lz", "r", "alignsTo"),
    arrow("rz", "t", "lz", "b", "inLine", 24, 2, "start"),
    arrow("re", "t", "le", "b", "inLine", 24, 2, "start"),
    arrow("rd", "l", "rz", "r", "sourceRealization"),
    arrow("rd", "r", "re", "l", "targetRealization"),
    arrow("rz", "b", "im", "l", "realizesImage", -40, 28, "end"),
    arrow("re", "b", "im", "r", "realizesImage", 40, 28, "start"),
]

svg = (f'<svg viewBox="0 0 1050 560" role="img" aria-label="One image rendering followed through the data: {html.escape(pref(rend))}">'
       '<defs><marker id="ar2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
       '<path d="M0 0L8 4L0 8z" fill="currentColor"/></marker></defs>'
       + "".join(edges) + "".join(box(k) for k in NODES) + "</svg>")

block = (f"<!--INSTANCE-->{svg}<!--/INSTANCE-->")

if __name__ == "__main__":
    f = ROOT / "index.html"
    s = f.read_text(encoding="utf-8")
    if "<!--INSTANCE-->" not in s:
        raise SystemExit("index.html has no <!--INSTANCE--> markers")
    new = re.sub(r"<!--INSTANCE-->.*<!--/INSTANCE-->", lambda m: block, s, flags=re.S)
    f.write_text(new, encoding="utf-8")
    print("instance diagram written for", RID)
