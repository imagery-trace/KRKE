# data/

This folder holds the ABox: the annotation of 20 poems and their English translations, as CSV tables and the Turtle generated from them.

Working format: one CSV file per ontology class, converted into Turtle by `csv_to_rdf.py` (output `imagery-data.ttl`, which imports `../ontology/imagery.ttl`). Never edit the Turtle by hand.

```bash
python3 data/check_data.py     # validate the tables
python3 data/csv_to_rdf.py     # validate, then write imagery-data.ttl
```

The validator checks columns, unique IDs, references between tables, line numbering, controlled values against the ontology, true/false cells, the rendering rules (the same as N1-N4), that a Chinese surface form really occurs in its line, the Wikidata match levels, and the copyright guard (`short_quote` may contain only the image phrases of its line, at most 3 words each; other English wording in the tables stays short).

| File | Content | Status |
|------|---------|--------|
| `poems.csv` | 20 poems: titles, poet (with `poet_wikidata`), genre, line count | filled |
| `lines.csv` | 110 Chinese lines; line-level feature columns (`connection_mode`, `connecting_device`, `has_emotional_turn`, `turn_description`, `has_parallelism`, `paradoxical_logic`) | text filled; features filled for `connection_mode` and `has_emotional_turn`, the other four columns not annotated |
| `translations.csv` | One row per poem: cn-poetry.com address, licence stated by the site, retrieval date, translator where known, and `translator_basis` (required: how the translator was established, or why it is unknown) | filled |
| `translation_lines.csv` | Translation lines aligned to source lines (`aligns_to_line_id`); `short_quote` holds only the image phrases of the line, at most 3 words each, joined by " / " and cut with " …"; a line without an English image phrase has an empty quote. The full text stays local (`extraction/source-translations/`) | filled |
| `images.csv` | Image concepts, with a Wikidata link (`wikidata_or_wordnet`) and how close it is (`wikidata_match`: `exact`, `close` or `broad`, written as `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`) | filled (final version, 20 poems); 131 of 140 images linked, rules and reasons in `extraction/wikidata-candidates.md` |
| `realizations.csv` | Image realizations in source and translation lines, with modality, `presence` (Perceived, Remembered, Imagined), tone | filled (final version, 20 poems) |
| `renderings.csv` | What happened to each source image (outcome, symbolism facets) | filled (final version, 20 poems) |
| `line_renderings.csv` | Line-level facets (juxtaposition, turn, parallelism) | filled (final version, 20 poems) |

IDs: `<poem>_zh` is the Chinese text, `<poem>_en` the translation, `<poem>_zh_L<n>` a line. Columns that hold controlled values take the local names from the ontology (`Visual`, `Lonely`, `Omitted`, ...). Leave a cell empty rather than guess.

Chinese text was copied on 2026-12-01 from the simplified-character version on cn-poetry.com (the poems themselves are public domain). Lines are split at punctuation; punctuation is not stored.

English texts: kept locally in `extraction/source-translations/` (git-ignored, recreate with `python3 extraction/fetch_translations.py`). Translators, checked line by line against Witter Bynner's *The Jade Mountain* (1929) on 2026-12-10: 14 translations are Bynner's (13 pages name no translator; the page of 夏日南亭怀辛大 credits Kiang Kanghu, from whose texts Bynner translated), `year` 1929; 1 page credits Xu Yuan-chong (李商隐《蝉》; that page no longer exists); 5 translators are unidentified (早发白帝城 is in the book in a different version, the other four are not in it). `translator_basis` gives the page in the book, or the reason, for every poem. Fill `translator` only where the page names one or a printed source confirms it, and cite the edition and page.

Rules:

- Every annotation records its method (`Manual`, `LLMDrafted`, `HumanVerified`).
- English text comes only from cn-poetry.com (CC BY-NC 4.0). Every `Translation` carries `dcterms:source` (web address) and `dcterms:license`; credit the site when publishing. Record a translator only where the page names one or the printed source confirms it, always with a `translator_basis`; do not guess a translator or year.
- Annotator disagreements are settled in the adjudication records (`extraction/adjudication/`); the graph holds only the final value. The agreement between annotators is in `extraction/agreement-results.md`.
- Columns that were not annotated stay empty: `has_parallelism`, `paradoxical_logic` and `connecting_device` in `lines.csv`, and `presentation_mode` in `realizations.csv` (the Stretch questions D3 to D5 that need them are not answered). Every other column is filled for the 20 poems, except where the rule says to leave it empty (for example `connection_mode` on a line with fewer than two images).
- Run `python3 test/run_queries.py` after changes. Invented data stays in `test/`, never here.
