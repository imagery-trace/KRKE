# Imagery Trace

Imagery in Tang poems and their English translations.

An ontology and knowledge graph for the course *Knowledge Representation and Extraction*.
It models **images (意象)** in Tang poems as language-neutral concepts, records how each image is expressed in the Chinese source and in its English translation (one translation per poem, from cn-poetry.com), and records **what happens to each image in translation** (retained, substituted, omitted, added, explained). Questions such as "which images are omitted in each poem?" can then be asked in SPARQL.

Status: draft v0.1. The ontology and queries are in place. The pilot set of 20 poems is chosen and their Chinese text, line structure and translation sources are in `data/`; all 20 poems are annotated (140 images, 179 image renderings; the final tables are built from the annotators' work in `extraction/`). Invented test data stays in `test/`.

## Repository contents

| Path | Description |
|------|-------------|
| `ontology/imagery.ttl` | The TBox: classes, controlled vocabularies, object and datatype properties. Schema labels are English only; Chinese appears in the instance data. |
| `data/` | The ABox as CSV files (one per ontology class), `check_data.py` (validator), `csv_to_rdf.py` (converter) and the generated `imagery-data.ttl`. All tables are filled: the 20 poems are annotated. See `data/README.md`. |
| `queries/` | One SPARQL file per competency question (`A1`, `B1`, ...) and per negative competency question (`N1`-`N4`). Each file has a header with the question, purpose, graph pattern and expected result. |
| `test/` | Invented test data, deliberately wrong data, a catalog for offline import resolution, a test runner and the stored results. See "Tests" below. |
| `case-notes/` | One note per annotated poem: which passages, which decisions, and why. Start from `_TEMPLATE.md`. |
| `docs/imagery-theory-synthesis.md` | Which parts of the imagery theory become labels, and where each label comes from. |
| `docs/competency-questions.md` | The competency questions, the pilot poems and open design points. |
| `extraction/` | Prompts, raw LLM output and evaluation of the extraction step, the script that fetches the English texts, the annotation codebook (`codebook.md`) and the pilot log. See "Extraction workflow". |
| `extraction/annotations/` | The tables of each annotator before adjudication (main annotation and pilot). See `extraction/annotations/README.md`. |
| `extraction/adjudication/` | The adjudication record of each group (`group1.md`-`group3.md`) and the differences between annotators they started from (`differences.md`). |
| `extraction/evaluate.py` | Agreement between the annotators, with the final data, in the pilot and for a dictionary baseline. Writes `extraction/agreement-results.md` (the numbers) and `extraction/agreement-disagreements.csv` (every disagreement). |
| `sources/` | Local copies of the source articles and books (PDF). Git-ignored: they are copyrighted and must not be published. |
| `CHANGELOG.md` | What changed in each version. |

## Opening the ontology

Open `ontology/imagery.ttl` in [Protégé](https://protege.stanford.edu/). To open the test data, open `test/example-test-data.ttl`; the file `test/catalog-v001.xml` lets Protégé resolve the import of the ontology locally, so keep the folder structure unchanged.

## Extraction workflow

1. **Collect**: the Chinese text is in `data/lines.csv`; `python3 extraction/fetch_translations.py` saves the English texts into `extraction/source-translations/` (local only, git-ignored).
2. **Draft**: an LLM proposes image realizations, labels and renderings from the ontology and a few worked examples. Keep the prompt in `extraction/prompts/` and the raw output in `extraction/raw/`.
3. **Verify**: a person checks every draft against the text. Disagreements are settled in the CSV files; only the final value goes into the graph (`HumanVerified`).
4. **Convert**: `python3 data/check_data.py` validates the CSV files and `python3 data/csv_to_rdf.py` writes `data/imagery-data.ttl` (nothing is written if validation fails).
5. **Evaluate**: compare drafts with the verified annotations and report agreement in `extraction/evaluation.md`. The numbers come from `python3 extraction/evaluate.py`, which writes `extraction/agreement-results.md`.

## Tests

```bash
python3 test/run_queries.py       # queries against the ontology and invented test data
python3 test/run_data_checks.py    # CSV validator and CSV-to-Turtle converter
python3 test/run_evaluate_checks.py   # agreement script: statistics, image matching, counts against the adjudication records
python3 test/run_shacl.py          # SHACL shapes on the data (needs: pip install pyshacl)
```

The runner needs `rdflib`. It runs every query in `queries/`:

- On `test/example-test-data.ttl` each query must return the row count stated in its header (`# Test data rows: N`). The results are written to `test/results/`.
- Each negative query (`N*.rq`) must also return the row count stated in `# Bad data rows: N` on `test/bad-test-data.ttl`, which breaks one rule per query. This shows that the negative queries really detect the violation.

`test/run_data_checks.py` checks that the real tables in `data/` are valid and that `data/imagery-data.ttl` is up to date, converts a small invented fixture (`test/csv-fixtures/good`) and runs A1 and N1-N4 on it, checks that `wikidata_match` becomes `skos:exactMatch`, `closeMatch` or `broadMatch`, and confirms that 23 deliberately broken variants are rejected.

The test data are invented. They exercise the schema and queries; they are not research results.

## Sources and acknowledgements

The modelling draws on three sources, summarized in `docs/imagery-theory-synthesis.md`:

- Zhou Lina, Hong Liang, Gao Ziyang. 唐诗知识图谱的构建及其智能知识服务设计. *图书情报工作* 2019, 63(2): 24-33.
- Yuan Xingpei (袁行霈). *中国诗歌艺术研究* (essays on 多义性, 意境, 意象).
- Sun Shaozhen (孙绍振). 中国古典诗歌的意象和意脉——评袁行霈古典诗学观念和文本解读. *文艺争鸣* 2015(5): 24-40.

The repository structure was informed by two earlier course projects (Lector in Graphula and PROTO).

## Textual materials and copyright

Chinese poems of the Tang period are in the public domain. The English translations come from cn-poetry.com, which publishes them under CC BY-NC 4.0 (check the licence statement in the site footer before publishing). That licence allows non-commercial reuse with credit, so each `Translation` records its web address (`dcterms:source`) and licence (`dcterms:license`), and any published text must credit the site. The translations are not all the site's own work: its Translators page names Witter Bynner, Kiang Kanghu, Arthur Waley and Herbert A. Giles. In our set two pages name a translator (李商隐《蝉》: Xu Yuan-chong; 夏日南亭怀辛大: Kiang Kanghu) and many others appear to be Bynner's *The Jade Mountain* (1929), still to be confirmed. `data/translations.csv` records the translator where known and, for every poem, how it was established (`translator_basis`). The English texts fetched by `extraction/fetch_translations.py` stay in a git-ignored local folder (`extraction/source-translations/`). The site states CC BY-NC 4.0, but it cannot license texts it does not own (Bynner's work, for example, is protected in the EU until the end of 2038), so the repository holds only links, the image phrases of each English line (1 to 3 words) and short quotations in the notes. A line-by-line quotation of every line, even at 8 words each, would add up to most of a translation, so `translation_lines.csv` keeps only the image phrases. Do not copy text from any other source into the repository without checking its licence.

## License and authors

**Authors:** Haopu Yin, Xinrui Li, Yixuan Qu.

**Academic statement.** This is a coursework project for *Knowledge Representation and Extraction*, made for study and research. It is not a product and carries no warranty.

**Copyright.** © 2026 Haopu Yin, Xinrui Li, Yixuan Qu. No open licence is granted; all rights are reserved except what copyright law allows (quotation, study). The Chinese poems are in the public domain. The English translations belong to their translators and publishers and are not reproduced here; the repository holds only links, judgements and short quotations (at most 8 words).
