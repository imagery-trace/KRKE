"""Test the CSV validator and the CSV-to-Turtle converter.

1. data/ (the real tables) must validate, and data/imagery-data.ttl must be up to date.
2. test/csv-fixtures/good must validate, convert, and give the expected query results
   (A1 finds one omitted image; the negative queries N1-N4 find nothing).
3. Each deliberately broken variant of the good fixture must be rejected with the
   expected error message.

Usage (from the repository root):  python3 test/run_data_checks.py
"""
import copy
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))

from check_data import check_tables, load_tables, vocabulary  # noqa: E402
from csv_to_rdf import build_graph, convert  # noqa: E402
from rdflib import Graph, Namespace  # noqa: E402

FIXTURE = ROOT / "test" / "csv-fixtures" / "good"
ONTOLOGY = ROOT / "ontology" / "imagery.ttl"
failures = 0


def report(ok, label, detail=""):
    global failures
    print(f"{'PASS' if ok else 'FAIL'}  {label}{(' - ' + detail) if detail and not ok else ''}")
    failures += 0 if ok else 1


def row(tables, name, key):
    idcol = {"poems": "poem_id", "lines": "line_id", "translation_lines": "line_id", "images": "image_id",
             "realizations": "realization_id", "renderings": "rendering_id", "line_renderings": "line_rendering_id",
             "translations": "translation_id"}[name]
    return next(r for r in tables[name]["rows"] if r[idcol] == key)


# (label, mutation, expected substring of an error)
def m_unknown_poem(t):     row(t, "lines", "jingyesi_zh_L1")["poem_id"] = "nope"
def m_duplicate_line(t):   t["lines"]["rows"][1]["line_id"] = "jingyesi_zh_L1"
def m_line_gap(t):         row(t, "lines", "jingyesi_zh_L4")["line_no"] = "6"
def m_bad_value(t):        row(t, "realizations", "z1_moon")["sensory_modality"] = "Smelly"
def m_bad_presence(t):     row(t, "realizations", "z1_moon")["presence"] = "Dreamt"
def m_omitted_target(t):   row(t, "renderings", "r3")["target_realization_id"] = "e1_light"
def m_added_source(t):     row(t, "renderings", "r5")["source_realization_id"] = "z1_moon"
def m_unknown_image(t):    row(t, "realizations", "z1_moon")["image_id"] = "nope"
def m_long_quote(t):       row(t, "translation_lines", "jingyesi_en_L1")["short_quote"] = "So bright a gleam on the foot of my bed"
def m_not_image_quote(t):  row(t, "translation_lines", "jingyesi_en_L2")["short_quote"] = "already"
def m_punctuation(t):      row(t, "lines", "jingyesi_zh_L1")["text_zh"] = "床前明月光，"
def m_bad_boolean(t):      row(t, "lines", "jingyesi_zh_L3")["has_parallelism"] = "yes"
def m_line_count(t):       row(t, "poems", "jingyesi")["line_count"] = "5"
def m_surface_form(t):     row(t, "realizations", "z2_frost")["surface_form"] = "雪"
def m_no_outcome(t):       row(t, "renderings", "r1")["outcome"] = ""
def m_no_annotator(t):     row(t, "realizations", "z1_moon")["annotator"] = ""
def m_bad_url(t):          row(t, "translations", "jingyesi_en")["source_url"] = "https://example.com/x"
def m_neither(t):          row(t, "renderings", "r5")["target_realization_id"] = ""
def m_bad_poet_wd(t):      row(t, "poems", "jingyesi")["poet_wikidata"] = "https://example.com/Q7071"
def m_symbol_unfilled(t):  row(t, "images", "moon")["symbolism"] = "ConventionalSymbol"
def m_flag_on_added(t):    row(t, "renderings", "r5")["symbolism_lost"] = "true"
def m_no_basis(t):         row(t, "translations", "jingyesi_en")["translator_basis"] = ""
def m_match_no_link(t):    row(t, "images", "moon")["wikidata_or_wordnet"] = ""
def m_link_no_match(t):    row(t, "images", "moon")["wikidata_match"] = ""
def m_bad_match(t):        row(t, "images", "moon")["wikidata_match"] = "narrow"


def m_double_exact(t):
    frost = row(t, "images", "frost")
    frost["wikidata_or_wordnet"], frost["wikidata_match"] = row(t, "images", "moon")["wikidata_or_wordnet"], "exact"

MUTATIONS = [
    ("unknown poem_id", m_unknown_poem, "unknown poem_id"),
    ("duplicate id", m_duplicate_line, "duplicate id"),
    ("line numbers with a gap", m_line_gap, "not 1..n"),
    ("value outside the vocabulary", m_bad_value, "not a SensoryModality"),
    ("presence outside the vocabulary", m_bad_presence, "not a Presence"),
    ("poet_wikidata not a Wikidata URL", m_bad_poet_wd, "poet_wikidata must be"),
    ("Omitted with a target (N1)", m_omitted_target, "(N1)"),
    ("Added with a source (N2)", m_added_source, "(N2)"),
    ("unknown image_id", m_unknown_image, "unknown image_id"),
    ("symbolic image without the two symbolism flags", m_symbol_unfilled, "must both be filled"),
    ("symbolism flag on an Added rendering", m_flag_on_added, "must be empty here"),
    ("quotation too long", m_long_quote, "store the image phrase only"),
    ("quotation that is not an image phrase", m_not_image_quote, "not an image phrase"),
    ("punctuation in Chinese text", m_punctuation, "Chinese characters only"),
    ("boolean written as yes", m_bad_boolean, "must be true, false"),
    ("line_count mismatch", m_line_count, "line_count 5"),
    ("surface form not in the line", m_surface_form, "does not occur in the line"),
    ("rendering without outcome (N4)", m_no_outcome, "missing value in 'outcome'"),
    ("annotation without annotator", m_no_annotator, "missing value in 'annotator'"),
    ("source_url not from cn-poetry.com", m_bad_url, "cn-poetry.com address"),
    ("neither source nor target (N3)", m_neither, "(N3)"),
    ("translation without translator_basis", m_no_basis, "missing value in 'translator_basis'"),
    ("wikidata_match without a link", m_match_no_link, "wikidata_match given without a link"),
    ("link without wikidata_match", m_link_no_match, "wikidata_match must be one of"),
    ("wikidata_match outside exact, close, broad", m_bad_match, "wikidata_match must be one of"),
    ("one link marked exact by two images", m_double_exact, "also marks exact"),
]


def main():
    vocab = vocabulary()

    # 1. real data
    real = load_tables(ROOT / "data")
    errs = check_tables(real, vocab)
    report(not errs, "data/ validates", "; ".join(errs[:3]))
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "out.ttl"
        convert(ROOT / "data", out)
        committed = ROOT / "data" / "imagery-data.ttl"
        same = committed.exists() and out.read_text(encoding="utf-8") == committed.read_text(encoding="utf-8")
        report(same, "data/imagery-data.ttl is up to date (run python3 data/csv_to_rdf.py)")

    # 2. good fixture
    good = load_tables(FIXTURE)
    errs = check_tables(good, vocab)
    report(not errs, "good fixture validates", "; ".join(errs[:3]))
    g = Graph()
    g.parse(ONTOLOGY, format="turtle")
    g += build_graph(good)
    a1 = list(g.query((ROOT / "queries" / "A1_omitted_images_per_poem.rq").read_text(encoding="utf-8")))
    report(len(a1) == 1 and int(a1[0][1]) == 1, "converted fixture: A1 finds 1 omitted image", f"got {a1}")
    skos = Namespace("http://www.w3.org/2004/02/skos/core#")
    img = Namespace("https://imagery-trace.github.io/KRKE/data/image/")
    wd = Namespace("https://www.wikidata.org/entity/")
    report((img.moon, skos.exactMatch, wd.Q405) in g and (img.frost, skos.closeMatch, wd.Q27948795) in g
           and (img.home, skos.broadMatch, wd.Q7743) in g
           and not any(g.triples((img.moon, skos.closeMatch, None))),
           "converted fixture: wikidata_match gives skos:exactMatch, closeMatch and broadMatch")
    for n in ("N1_omitted_with_target", "N2_added_with_source", "N3_rendering_without_realization", "N4_rendering_without_outcome"):
        rows = list(g.query((ROOT / "queries" / f"{n}.rq").read_text(encoding="utf-8")))
        report(len(rows) == 0, f"converted fixture: {n} finds nothing", f"got {len(rows)} rows")

    # 3. broken variants
    for label, mutate, expected in MUTATIONS:
        t = copy.deepcopy(good)
        mutate(t)
        errs = check_tables(t, vocab)
        report(any(expected in e for e in errs), f"rejects: {label}", f"errors were {errs}")

    # an invalid table is never written
    with tempfile.TemporaryDirectory() as tmp:
        t = copy.deepcopy(good)
        m_bad_value(t)
        import csv_to_rdf
        orig = csv_to_rdf.load_tables
        csv_to_rdf.load_tables = lambda _d: t
        errors, n = csv_to_rdf.convert(FIXTURE, Path(tmp) / "x.ttl")
        csv_to_rdf.load_tables = orig
        report(bool(errors) and not (Path(tmp) / "x.ttl").exists(), "converter writes nothing when validation fails")

    print("\nAll checks passed." if not failures else f"\n{failures} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
