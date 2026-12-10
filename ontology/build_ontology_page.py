"""Generate imagery/index.html, the human-readable page served at the ontology IRI.

Run from the repository root:  python3 ontology/build_ontology_page.py
Entries carry id="LocalName", so https://.../imagery#Image opens at that entry.
"""
import html
import os
import sys
sys.path.insert(0, "ontology")
from build_overview import svg as overview_svg
from rdflib import BNode, Graph, RDF, RDFS, OWL, URIRef, Namespace
from rdflib.collection import Collection

NS = "https://imagery-trace.github.io/KRKE/imagery#"
N = Namespace(NS)
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
g = Graph().parse("ontology/imagery.ttl")


def ln(u):
    return str(u).split("#")[-1] if str(u).startswith(NS) else str(u).rsplit("/", 1)[-1].replace("#", ":")


def lit(s, p):
    for o in g.objects(s, p):
        return str(o)
    return ""


def e(x):
    return html.escape(x)


def ref(u):
    if isinstance(u, BNode):  # an anonymous class: show a union of named classes, never the blank node id
        for lst in g.objects(u, OWL.unionOf):
            return " or ".join(sorted(ref(m) for m in Collection(g, lst)))
        return "(anonymous class)"
    return f'<a href="#{ln(u)}">{ln(u)}</a>' if str(u).startswith(NS) else f"<code>{e(ln(u))}</code>"


own = lambda s: str(s).startswith(NS)
classes = sorted((c for c in g.subjects(RDF.type, OWL.Class) if own(c)), key=ln)
vocab_classes = {c for c in classes if any(own(s) and (s, RDF.type, c) in g for s in g.subjects(RDF.type, c))}
props = sorted((p for t in (OWL.ObjectProperty, OWL.DatatypeProperty) for p in g.subjects(RDF.type, t) if own(p)), key=ln)

out = []
for c in classes:
    if c in vocab_classes:
        continue
    sup = [o for o in g.objects(c, RDFS.subClassOf) if own(o)]
    out.append(
        f'<div class="ent" id="{ln(c)}"><div class="nm">{ln(c)}</div><div class="bd">'
        f'<p>{e(lit(c, SKOS.definition))}</p>'
        + (f'<p class="x">{e(lit(c, SKOS.example))}</p>' if lit(c, SKOS.example) else "")
        + (f'<p class="x">Note: {e(lit(c, RDFS.comment))}</p>' if lit(c, RDFS.comment) else "")
        + (f'<p class="r">subclass of {", ".join(ref(o) for o in sup)}</p>' if sup else "")
        + "</div></div>"
    )
classes_html = "\n".join(out)

out = []
for p in props:
    d = ", ".join(sorted(ref(o) for o in g.objects(p, RDFS.domain)))
    r = ", ".join(sorted(ref(o) for o in g.objects(p, RDFS.range)))
    func = " · functional" if (p, RDF.type, OWL.FunctionalProperty) in g else ""
    kind = "object" if (p, RDF.type, OWL.ObjectProperty) in g else "datatype"
    out.append(
        f'<div class="ent" id="{ln(p)}"><div class="nm">{ln(p)}</div><div class="bd">'
        f'<p>{e(lit(p, SKOS.definition))}</p>'
        + (f'<p class="x">{e(lit(p, SKOS.example))}</p>' if lit(p, SKOS.example) else "")
        + (f'<p class="x">Note: {e(lit(p, RDFS.comment))}</p>' if lit(p, RDFS.comment) else "")
        + f'<p class="r">{kind}{func} · {d or "—"} → {r or "—"}</p></div></div>'
    )
props_html = "\n".join(out)

out = []
for c in sorted(vocab_classes, key=ln):
    vals = sorted((s for s in g.subjects(RDF.type, c) if own(s)), key=ln)
    items = "".join(
        f'<li id="{ln(v)}"><code>{ln(v)}</code><span>{e(lit(v, SKOS.definition))}</span></li>' for v in vals
    )
    out.append(f'<div class="ent" id="{ln(c)}"><div class="nm">{ln(c)}<br><small>{len(vals)} values</small></div>'
               f'<div class="bd"><p>{e(lit(c, SKOS.definition))}</p><ul>{items}</ul></div></div>')
vocab_html = "\n".join(out)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Imagery Trace ontology v1.0 — reference</title>
<link rel="alternate" type="text/turtle" href="../ontology/imagery.ttl">
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;1,6..72,400&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<style>
:root{{--paper:#f5f2eb;--ink:#1c1b18;--mute:#76726a;--rule:#cfc9bc;--seal:#b23a1c;--serif:"Newsreader","Songti SC",Georgia,serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}}
@media (prefers-color-scheme:dark){{:root{{--paper:#161513;--ink:#ece8de;--mute:#968f82;--rule:#3a3732;--seal:#e0674a}}}}
*{{box-sizing:border-box;margin:0}}
html{{background:var(--paper);color:var(--ink);font-family:var(--serif);font-size:18px;line-height:24px}}
body{{padding:0 32px}} .wrap{{max-width:1120px;margin:0 auto}}
a{{color:inherit;text-decoration-thickness:1px;text-underline-offset:3px}} a:hover{{color:var(--seal)}}
code,.nm,.top,.lab{{font-family:var(--mono);font-size:13px}}
.top{{display:flex;justify-content:space-between;color:var(--mute);border-bottom:1px solid var(--ink);padding:40px 0 8px;font-size:12px}}
h1{{font-weight:400;font-size:clamp(48px,9vw,112px);line-height:.95;letter-spacing:-.035em;margin:72px 0 0}} h1 i{{color:var(--seal)}}
.intro{{margin:32px 0 0 calc(100%/12*5);max-width:560px;font-size:21px;line-height:32px}}
.meta{{margin:24px 0 0 calc(100%/12*5);font-family:var(--mono);font-size:12px;color:var(--mute);line-height:24px}}
section{{display:grid;grid-template-columns:repeat(12,1fr);column-gap:24px;padding-top:96px}}
.lab{{grid-column:1/3;color:var(--mute);font-size:12px;padding-top:6px}} .lab b{{color:var(--seal);font-weight:400}}
.list{{grid-column:3/13}}
h2{{font-weight:400;font-size:30px;line-height:40px;margin-bottom:24px}}
figure{{margin:72px 0 0}} figure svg{{display:block;width:100%;height:auto}}
figure svg text{{font-family:var(--mono);font-size:11px;fill:currentColor}}
figure svg .c{{font-family:var(--serif);font-size:18px}} figure svg .n{{font-family:var(--serif);font-size:14px;fill:var(--mute)}}
figure svg .l{{paint-order:stroke;stroke:var(--paper);stroke-width:4px}} figure svg .f{{fill:var(--seal)}}
figcaption{{font-size:15px;color:var(--mute);margin-top:16px}}
.ent{{display:grid;grid-template-columns:200px 1fr;column-gap:24px;border-top:1px solid var(--rule);padding:12px 0}}
.ent:target{{border-top-color:var(--seal)}} .ent:target .nm{{color:var(--seal)}}
.nm{{padding-top:2px;overflow-wrap:anywhere}} .nm small{{color:var(--mute);font-size:11px}}
.bd p+p{{margin-top:6px}} .x{{color:var(--mute);font-size:16px}} .r{{font-family:var(--mono);font-size:12px;color:var(--mute)}}
.bd ul{{list-style:none;padding:0;margin-top:8px}} .bd li{{display:grid;grid-template-columns:150px 1fr;column-gap:16px;padding:3px 0;font-size:16px}} .bd li span{{color:var(--mute)}}
li:target code{{color:var(--seal)}}
footer{{margin-top:96px;border-top:1px solid var(--ink);padding:24px 0 48px;font-family:var(--mono);font-size:12px;color:var(--mute)}}
@media (max-width:820px){{body{{padding:0 16px}}.intro,.meta{{margin-left:0}}section>*{{grid-column:1/-1}}.lab{{margin-bottom:8px}}.ent{{grid-template-columns:1fr}}.bd li{{grid-template-columns:1fr}}}}
</style></head><body><div class="wrap">
<div class="top"><span><a href="../">Imagery Trace</a></span><span>Ontology v1.0</span></div>
<h1>Imagery<br><i>Trace</i> ontology</h1>
<p class="intro">Classes, properties and controlled vocabularies for images (意象) in Tang poems and what an English translation does to them. Every entry below is addressable: <code>{NS}Image</code> opens at <em>Image</em>.</p>
<p class="meta">IRI {NS[:-1]}<br>Version IRI {NS[:-1]}/1.0<br>Serialisation <a href="../ontology/imagery.ttl">ontology/imagery.ttl</a> (Turtle)</p>
<figure>{overview_svg()}<figcaption>Overview. Arrows read from domain to range; the vocabularies are listed in section 03.</figcaption></figure>
<section><div class="lab"><b>01</b> Classes</div><div class="list"><h2>{len(classes)-len(vocab_classes)} classes</h2>
{classes_html}</div></section>
<section><div class="lab"><b>02</b> Properties</div><div class="list"><h2>{len(props)} properties</h2>
{props_html}</div></section>
<section><div class="lab"><b>03</b> Vocabularies</div><div class="list"><h2>{len(vocab_classes)} controlled vocabularies</h2>
{vocab_html}</div></section>
<footer>Authors: Haopu Yin, Xinrui Li, Yixuan Qu. © 2026 the authors; academic course project, no licence granted. The Chinese poems are in the public domain; the English translations are third-party and are not reproduced.<br>Generated from ontology/imagery.ttl by ontology/build_ontology_page.py. Do not edit by hand.</footer>
</div></body></html>
"""
os.makedirs("imagery/1.0", exist_ok=True)
open("imagery/index.html", "w").write(page)
open("imagery/1.0/index.html", "w").write(
    '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Imagery Trace ontology 1.0</title>'
    '<meta http-equiv="refresh" content="0; url=../"><p>Version 1.0 is the current version: <a href="../">reference</a>.</p></html>\n')
print("classes", len(classes) - len(vocab_classes), "props", len(props), "vocabs", len(vocab_classes))
