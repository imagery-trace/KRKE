#!/usr/bin/env python3
"""Build queries/index.html: every SPARQL query with its question, expected result,
code and the first rows of its result on the real data.

Everything comes from files in the repository:
  queries/*.rq                 header comments (question, purpose, pattern, expected result) and the query
  analysis/results/*.csv       the result of each query on data/imagery-data.ttl
  analysis/results/query_summary.csv   row counts and status

Run `python3 analysis/run_real_queries.py` first when the data has changed, then this script.
Usage: python3 analysis/build_queries_page.py
"""
import csv
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NS = "https://imagery-trace.github.io/KRKE/imagery#"
SHOW_ROWS = 5
MAX_CELL = 60


def parse_rq(path):
    head, body, in_head = {}, [], True
    first = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if in_head and line.startswith("#"):
            text = line[1:].strip()
            if first is None:
                first = text
                continue
            if ":" in text:
                k, v = text.split(":", 1)
                head[k.strip()] = v.strip()
            continue
        if in_head and not line.strip():
            continue
        in_head = False
        body.append(line)
    m = re.match(r"(N?CQ)\s+(\w+):\s*(.*)", first or "")
    kind, qid, question = (m.group(1), m.group(2), m.group(3)) if m else ("", path.stem, first or "")
    return {"id": qid, "kind": kind, "question": question, "head": head,
            "code": "\n".join(body).strip(), "stem": path.stem}


def short(cell):
    cell = cell.replace(NS, ":")
    return cell if len(cell) <= MAX_CELL else cell[: MAX_CELL - 1] + "…"


def result_table(stem):
    f = ROOT / "analysis" / "results" / f"{stem}.csv"
    if not f.exists():
        return None, 0
    rows = list(csv.reader(f.open(encoding="utf-8")))
    if not rows:
        return None, 0
    header, data = rows[0], rows[1:]
    th = "".join(f"<th>{html.escape(h)}</th>" for h in header)
    tr = "".join("<tr>" + "".join(f"<td>{html.escape(short(c))}</td>" for c in r) + "</tr>"
                 for r in data[:SHOW_ROWS])
    table = f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>" if data else ""
    return table, len(data)


def build():
    summary = {}
    sf = ROOT / "analysis" / "results" / "query_summary.csv"
    for r in csv.DictReader(sf.open(encoding="utf-8")):
        summary[r["query_id"]] = r
    queries = [parse_rq(p) for p in sorted((ROOT / "queries").glob("*.rq"))]
    index = " ".join(f'<a href="#{q["id"]}">{q["id"]}</a>' for q in queries)
    blocks = []
    for q in queries:
        h = q["head"]
        s = summary.get(q["stem"], {})
        table, n = result_table(q["stem"])
        n = int(s["result_rows"]) if s.get("result_rows", "").isdigit() else n
        negative = q["kind"] == "NCQ"
        expected = h.get("Expected result") or h.get("Expected answer", "")
        meta = [("Purpose", h.get("Purpose", "")), ("Graph pattern", h.get("KG pattern", "")),
                ("Expected", expected)]
        if negative:
            meta.append(("Test checks", f"{h.get('Test data rows', '?')} rows on the valid test data, "
                                        f"{h.get('Bad data rows', '?')} on the deliberately wrong test data"))
        else:
            meta.append(("Test checks", f"{h.get('Test data rows', '?')} rows on the invented test data"))
        dl = "".join(f"<dt>{k}</dt><dd>{html.escape(v)}</dd>" for k, v in meta if v)
        if negative:
            res = (f'<p class="res"><b>Real data:</b> {n} rows. '
                   f'{"Passes: nothing is wrong." if n == 0 else "Fails: see the rows below."}</p>')
        else:
            res = f'<p class="res"><b>Real data:</b> {n} rows' + (f", first {min(n, SHOW_ROWS)} shown" if n > SHOW_ROWS else "") + "</p>"
        blocks.append(f'''<section id="{q["id"]}">
  <div class="lab"><b>{q["id"]}</b></div>
  <div class="body">
    <h2>{html.escape(q["question"])}</h2>
    <dl>{dl}</dl>
    <pre><code>{html.escape(q["code"])}</code></pre>
    {res}
    {table or ""}
  </div>
</section>''')
    return INDEX_HTML.replace("{{INDEX}}", index).replace("{{BLOCKS}}", "\n".join(blocks)) \
        .replace("{{N}}", str(len(queries)))


INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Queries and expected results — Imagery Trace</title>
<style>
:root{--paper:#f5f2eb;--ink:#1c1b18;--mute:#76726a;--rule:#cfc9bc;--seal:#b23a1c;--code:#ebe6da;
  --serif:"Newsreader","Songti SC","Noto Serif SC",Georgia,serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;--u:8px}
@media (prefers-color-scheme:dark){:root{--paper:#161513;--ink:#ece8de;--mute:#968f82;--rule:#3a3732;--seal:#e0674a;--code:#201f1c}}
*{box-sizing:border-box;margin:0}
html{background:var(--paper);color:var(--ink);font-family:var(--serif);font-size:18px;line-height:calc(var(--u)*3);-webkit-text-size-adjust:100%}
body{padding:0 calc(var(--u)*4)}
a{color:inherit;text-underline-offset:3px}
a:hover{color:var(--seal)}
.wrap{max-width:1120px;margin:0 auto;padding-bottom:calc(var(--u)*12)}
.nav{position:sticky;top:0;z-index:10;display:flex;flex-wrap:wrap;gap:var(--u) calc(var(--u)*4);align-items:baseline;padding:calc(var(--u)*2) 0;background:var(--paper);border-bottom:1px solid var(--rule);font-family:var(--mono);font-size:13px}
.nav .brand{margin-right:auto;color:var(--mute)}
.nav a{text-decoration:none}
.nav a:hover{color:var(--seal);text-decoration:underline}
h1{font-weight:400;font-size:clamp(40px,7vw,80px);line-height:1;letter-spacing:-.03em;margin-top:calc(var(--u)*8)}
h1 i{color:var(--seal)}
.lede{max-width:46em;font-size:20px;line-height:calc(var(--u)*4);margin-top:calc(var(--u)*4)}
.idx{font-family:var(--mono);font-size:13px;margin-top:calc(var(--u)*4);display:flex;flex-wrap:wrap;gap:var(--u) calc(var(--u)*2)}
section{display:grid;grid-template-columns:repeat(12,1fr);column-gap:calc(var(--u)*3);padding-top:calc(var(--u)*10);scroll-margin-top:calc(var(--u)*8)}
.lab{grid-column:1/3;font-family:var(--mono);font-size:13px;color:var(--seal);padding-top:6px}
.lab b{font-weight:400}
.body{grid-column:3/13;min-width:0}
h2{font-weight:400;font-size:28px;line-height:calc(var(--u)*4);letter-spacing:-.01em}
dl{display:grid;grid-template-columns:9em 1fr;gap:6px calc(var(--u)*2);margin-top:calc(var(--u)*3);font-size:15px;line-height:calc(var(--u)*3)}
dt{font-family:var(--mono);font-size:12px;color:var(--mute);padding-top:3px}
dd{margin:0}
pre{background:var(--code);padding:calc(var(--u)*2);margin-top:calc(var(--u)*3);overflow-x:auto;border-left:3px solid var(--rule)}
code{font-family:var(--mono);font-size:13px;line-height:calc(var(--u)*2.5)}
.res{font-size:15px;margin-top:calc(var(--u)*3)}
table{border-collapse:collapse;margin-top:var(--u);width:100%;font-size:14px;display:block;overflow-x:auto}
th{font-family:var(--mono);font-weight:400;font-size:12px;color:var(--mute);text-align:left;padding:6px 16px 6px 0;border-bottom:1px solid var(--ink);white-space:nowrap}
td{padding:6px 16px 6px 0;border-bottom:1px solid var(--rule);vertical-align:top}
footer{margin-top:calc(var(--u)*12);padding-top:calc(var(--u)*3);border-top:1px solid var(--ink);font-size:14px;color:var(--mute)}
@media (max-width:640px){.nav .brand{display:none}.nav{gap:var(--u) calc(var(--u)*3);font-size:12px}}
@media (max-width:760px){section{display:block}.lab{margin-bottom:var(--u)}dl{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="wrap">
<nav class="nav" aria-label="Sections">
  <a class="brand" href="../index.html">Imagery Trace</a>
  <a href="../imagery/index.html">Reference</a>
  <a href="../index.html#structure">Ontology</a>
  <a href="../index.html#graph">Graph</a>
  <a href="../index.html#queries">Query</a>
  <a href="../index.html#evaluation">Evaluation</a>
</nav>

<h1>Queries and <i>expected results</i></h1>
<p class="lede">{{N}} SPARQL queries answer the competency questions (A1 to E3) or check the data for mistakes (N1 to N4, which must return nothing). For each one: the question, what it should return, the query itself and its result on the real data. The queries are the files in <a href="https://github.com/imagery-trace/KRKE/tree/main/queries"><code>queries/</code></a>; the results are produced by <code>analysis/run_real_queries.py</code> and checked against the CSV files by <code>analysis/validate_results.py</code>. The prefix <code>:</code> is <code>https://imagery-trace.github.io/KRKE/imagery#</code>.</p>
<div class="idx">{{INDEX}}</div>

{{BLOCKS}}

<footer>Authors: Haopu Yin, Xinrui Li, Yixuan Qu. Academic course project; the English texts are third-party and are not reproduced, only the image phrases of each line.</footer>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    out = ROOT / "queries" / "index.html"
    out.write_text(build(), encoding="utf-8")
    print("wrote", out)
