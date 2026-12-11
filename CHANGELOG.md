# Changelog

## Unreleased

- `extraction/evaluation.md`: new section 6 on the checks of the linked data, the Wikidata links and the translators (Haopu Yin); the group table shows who adjudicated each group; the base tables are named (B's for group 1, C's for groups 2 and 3); the LLM is named (Claude, the claude-v0.3 draft); "most images" instead of "many" for the empty `symbolism` field of the draft, as in `agreement-results.md`; the conclusion is shorter. Later sections renumbered.
- `data/translations.csv`: wording of `translator_basis` fixed for huanghelousong, fengqiaoyebo and xiariannantingxinda (a missing comma and a missing "the translation in"); no value changed. `imagery-data.ttl` regenerated.
- 轩 (xuan): `label_en` set to "window" (was "veranda or window", from the LLM draft; the pilot tables of B and C both give "window", the English text has "my window") and linked to Wikidata Q35473 (window), close. 132 of 140 images are now linked. `imagery-data.ttl` regenerated; the one affected line of `analysis/results/A4_english_words_per_image.csv` regenerated with `analysis/run_real_queries.py`. Checked by Haopu Yin.
- Translators checked line by line against *The Jade Mountain* (Knopf, 1929; Wikisource transcription of the 1945 printing) by Haopu Yin: 14 translations are Witter Bynner's (`translator` and `year` 1929 filled, page and title in `translator_basis`), including 夏日南亭怀辛大, whose page credits Kiang Kanghu, from whose texts Bynner translated; 早发白帝城 is in the book in a different version, and 商山早行, 过华清宫, 鸟鸣涧 and 咏柳 are not in it (translators still unidentified). The page of 李商隐《蝉》 (credited to Xu Yuan-chong) now returns 404 and has no Wayback Machine capture. README, data README and the documentation page updated.
- Open "to be confirmed" notes closed: the Bynner translations in `docs/imagery-theory-synthesis.md` (checked against the book) and the label rule for compounds in `extraction/adjudication/group3.md` (confirmed, written into the codebook).
- Index: the top strip "KRKE — Knowledge Representation and Extraction / Ontology v1.0 · 20 poems" is removed and KRKE is part of the navigation bar; section 01 explains the theory of imagery (Yuan Xingpei's theory, with Sun Shaozhen's critique added where they differ) and names the source of each label; the references are a new last section 10.
- The README of `extraction/annotations/pilot/claude-v0.3/` is removed (its account of the draft no longer matched how the draft was made; the description is in `extraction/evaluation.md`, section 3).
- Corrections: the pilot draft is described as the merge, by Claude, of the three annotators' independent pilot annotations (README, evaluation, index, annotations README, the draft's README; `evaluate.py` and the agreement files now call it "Draft" instead of "LLM"); Xu Yuan-chong is recorded as the credited translator of 蝉 without the note that the page cannot be reached; 26 (not 25) broken variants in the validator test; competency questions: pilot corpus heading, translators confirmed, no reference to a chat; references to files that are not in the repository removed or repointed; the index gains a note on the pilot draft and on the Wikidata and translator checks.
- Documentation page: new sections Evaluation (agreement between annotators, language-model draft, dictionary baseline, checks) and Links and sources (Wikidata, texts, five theory sources); two figures from `analysis/figures/` in the Result section; an instance diagram of the knowledge graph (`ontology/build_instance_diagram.py`); the example query is now the real A1 query; a page of all queries with their expected results (`queries/index.html`, `analysis/build_queries_page.py`); page links name `index.html` so they also work when the files are opened locally. Wikidata coverage corrected to 132 of 140 images (README, data README).
- Documentation page: top navigation bar (Reference, Ontology, Graph, Query, Evaluation); the limit "Four poems verified less strictly" removed; the "Generated from ... Do not edit by hand" line removed from the footer of the ontology reference page (and from its generator).
- The competency questions lose their "draft v0.1" title; the five translations without a named translator are described as such (not as "unidentified" translators).
- Triple counts in `index.html` and `analysis/query_validation.md` brought up to date (7,162 for the data, 8,030 with the ontology).
- References: James J. Y. Liu, *The Art of Chinese Poetry* (1962), and Matsuura Tomohisa, 唐诗语汇意象论 (Chinese translation, 中华书局 1992), added to the README and to the source table of the theory synthesis (S4, S5).
- Codebook: the three pilot annotations are the annotators' independent annotations (no longer "B, C and the Claude draft").
- Reasoner check: axiom count in the README updated to 7,848 (Protégé's count on the current data; 24 classes and 1,060 individuals unchanged).
- Reasoner check recorded in the README: HermiT in Protégé finds the ontology plus data consistent, with no unsatisfiable class (2026-12-10).
- README: removed the sentence on earlier course projects that informed the repository structure.
- Documentation brought up to date: README (status 1.0, file table with `analysis/`, `ontology/shapes.ttl`, `index.html`, `imagery/`; removed the pointers to files that are not in the repository; outcome list), codebook (status, scope, the pilot-only statements, open decisions with how the data settled them, a "Changes after v0.3" section), a banner on annotator C's case notes, and the documentation page (tone list fixed, quotation rule, Wikidata match levels, reference-page link). `qin` gets its `SYMBOL:` note.
- Symbolism: `denggao_r_L5_ke` filled (`symbolism_lost` and `symbolism_explained` both `false`) and the image 客 gets `conventional_connotation = Nostalgic`, which adds rows to query B3. Codebook 4.2: an Added rendering keeps both symbolism flags empty (the explanation is recorded on the image it explains); `check_data.py` now requires the flags on every symbolic rendering with a source and rejects them elsewhere (two new test cases). Codebook: 竹里馆 and 秋夕 are decided, not turns. The analysis results, figure 6 and `analysis/query_validation.md` are updated (symbolism loss 10 of 42, 23.81%).
- Copyright: `short_quote` in `translation_lines.csv` (the data and every annotator table) now holds only the image phrases of each English line, at most 3 words each (" / " between phrases, " …" after a cut), instead of one quotation of up to 8 words per line, which added up to most of each translation (about 69% of the words, 49% of the 4-word sequences, appeared in the repository). After the change 19% of the 4-word sequences still occur somewhere, mostly in the image phrases themselves and in notes and adjudication records. The validator (`data/check_data.py`) enforces the rule, a new test case covers it, the Turtle is regenerated and the SHACL shape no longer requires text on English lines. Earlier commits still contain the old quotations.
- `extraction/fetch_translations.py` added to the repository (the README and data README already pointed to it); `data/README.md` now says which columns were not annotated and where the adjudication records and the agreement results are.
- Ontology page: shows each entry's `rdfs:comment`, names the anonymous domain of `inTranslation` (it used to print a blank-node id, which also changed on every build); the `:Image` comment now lists `skos:broadMatch` next to `exactMatch` and `closeMatch`. `data/README.md` and the README file table no longer say that the ABox is still to be filled.
- Wikidata links checked by a second person (Haopu Yin) and completed: 131 of 140 images linked (33 added, 6 replaced because the earlier item fitted less well), 9 left without a link for stated reasons. New column `wikidata_match` in `images.csv` (`exact`, `close`, `broad`); `csv_to_rdf.py` writes `skos:exactMatch`, `skos:closeMatch` or `skos:broadMatch` instead of `skos:closeMatch` for every link. The validator requires a level for every link, allows none without a link, and lets only one image mark an item exact (exactMatch is transitive). Fixture and tests updated (four new broken variants). Rules, levels and reasons for all 140 images: `extraction/wikidata-candidates.md`.
- Final annotation of 16 poems (A, B, C, adjudicated) loaded into `data/`; the four pilot poems (静夜思, 商山早行, 枫桥夜泊, 夏日南亭怀辛大) added from the codebook v0.3 draft checked against B and C (`extraction/merge_pilot_poems.py`, `extraction/pilot-merge-review.md`). All 20 poems are now annotated: 140 images, 179 image renderings. Image `wu` split into `wu_crow` (乌) and `wu_weeds` (芜).
- Ontology: disjointness axioms (`AllDisjointClasses`, `AllDifferent`), `skos:definition` on every class, property, value and concept scheme, `skos:example` on the core ones; Chinese labels removed from the schema (instance data keeps its Chinese); Tone list fixed at the nine values of codebook v0.3. Consistency checked with HermiT in Protégé and with owlrl.
- `presence` (Perceived, Remembered, Imagined) is now an ontology property and a column of `realizations.csv` (codebook open decision 9): `extraction/add_presence.py` moves the `PRESENCE:` tags out of `note`; validator, converter, fixtures and tests updated; new query B5. The referent category `Imagined` was renamed `Fictional` to free the name (no data used it).
- Namespace changed from the placeholder `https://example.org/imagery#` to `https://imagery-trace.github.io/KRKE/imagery#` (GitHub Pages of the `imagery-trace` organization); instance IRIs of the data are under `https://imagery-trace.github.io/KRKE/data/`. Ontology version 1.0 with `owl:versionIRI`. Invented test data keeps `example.org`.
- Core queries A2, A3, A4, C1, C2 and E3 written, with invented test data for each (a second invented poem, an added image, symbolism facets); all core questions now have a query.
- Authors Haopu Yin, Xinrui Li and Yixuan Qu and an academic and copyright statement added (README, ontology `dcterms:creator` and `dcterms:rights`, documentation page, ontology page). No licence, by the team's decision.
- 35 more images linked to Wikidata (98 of 140 now); `extraction/wikidata-candidates.md` records how close each match is. Not yet checked by a second person.
- `has_emotional_turn` is now `false` on every line of the six poems judged to have no turn (江雪, 早发白帝城, 鸟鸣涧, 咏柳, 竹里馆, 秋夕), so that "judged, none" differs from an empty cell; the codebook says so, and flags 竹里馆 and 秋夕 as open to dispute.
- The ten poets are linked to Wikidata (`poet_wikidata` in `poems.csv`, written as `owl:sameAs` on the `foaf:Person`); the validator checks the URL and that one poet has one link. Zhang Ji (张继, Q711236) is easy to confuse with 张籍 (Q836849), which carries the same English label.
- Ontology overview diagram (`docs/ontology-overview.svg`, also on the documentation page and the ontology page), drawn by `ontology/build_overview.py`.
- SHACL shapes (`ontology/shapes.ttl`) and `test/run_shacl.py`: the outcome rules of N1-N4, source and target realizing the same image, realizations lying in the right text, cardinalities and datatypes. The real data and the invented example conform; the four broken renderings in `test/bad-test-data.ttl` are each reported. Needs `pyshacl` (not in `requirements.txt`; the other tests do not).
- Documentation page `index.html` and ontology reference page `imagery/` (generated by `ontology/build_ontology_page.py`); the project is named Imagery Trace.
- `data/catalog-v001.xml` lets Protégé resolve the ontology import offline.

- Decision: one translation per poem, from cn-poetry.com (CC BY-NC 4.0; most pages name no translator, two do).
- Ontology: removed `publicDomain`; use `dcterms:source` and `dcterms:license` on `Translation`. `translator` and `year` are optional. `inTranslation` got a domain; `outcome` is functional; vocabularies are also SKOS concepts in concept schemes.
- A1 now counts omitted images per poem (`A1_omitted_images_per_poem.rq`). C3 and E2 dropped; A4 and E1 reworded.
- New `extraction/` folder (prompts, raw output, outcome codebook draft) and an extraction workflow in the README.
- Added `requirements.txt`. Documents updated (open issue on translators resolved).
- Pilot set of 20 poems chosen (7 from the theory sources, 13 added to cover more images, senses and themes); availability on cn-poetry.com checked.
- `data/`: `poems.csv`, `lines.csv` (110 Chinese lines) and `translations.csv` filled; headers for the five annotation tables.
- `extraction/fetch_translations.py` saves the English texts into a git-ignored local folder.
- `data/check_data.py` (validator) and `data/csv_to_rdf.py` (converter, writes `data/imagery-data.ttl`); `test/run_data_checks.py` with a CSV fixture and 16 broken variants.
- Ontology: new datatype property `genre` on `Poem`.
- Two poems whose page names a translator (李商隐《蝉》, 夏日南亭怀辛大) replaced by 虞世南《蝉》 and 李白《客中行》; the pilot set is now 100 Chinese lines.
- English texts are fetched into a git-ignored local folder (`extraction/source-translations/`); the repository holds only links and short quotations until the site confirms provenance. `fetch_translations.py` reports an error for a page that names a translator.

- Phase 0 (translators). Reverted the poem swap: 李商隐《蝉》 (`chan`) and 夏日南亭怀辛大 (`xiariannantingxinda`) are back in the set, 虞世南《蝉》 and 李白《客中行》 are out; Chinese text restored exactly as in commit 22425a8 (checked against cn-poetry.com on 2026-12-01). The pilot set is again 110 Chinese lines.
- A translator named on a page is no longer a reason to drop a poem. `translations.csv`: `translator` filled for the two credited pages (Xu Yuan-chong, Kiang Kanghu); new required column `translator_basis` for every poem (13 pages appear to match Witter Bynner's *The Jade Mountain*, 1929, still to be confirmed against the book; 5 unidentified). Validator, converter (`rdfs:comment` on the `Translation`), fixture and a new broken-variant test updated. `fetch_translations.py` records the page's translator credit instead of failing.
- Documents and ontology comments updated to match.

## 0.1.0 (draft)

- Theory synthesis and annotation scheme (`docs/imagery-theory-synthesis.md`).
- Competency questions and pilot poem proposal (`docs/competency-questions.md`).
- Ontology skeleton (`ontology/imagery.ttl`): works, texts, lines, images, realizations, renderings, controlled vocabularies.
- Decision: line-level features (emotional turn, juxtaposition, parallelism) sit on a separate `LineRendering` class.
- Decision: modality and tone shifts are derived by comparing source and target realizations, not stored.
- Decision: an omitted image is recorded on `ImageRendering` (no target realization); an added image has no source realization.
- Six competency queries (`A1`, `B1`, `B2`, `B3`, `D1`, `D2`) and four negative queries (`N1`-`N4`) in `queries/`.
- Test runner, invented test data and deliberately wrong test data in `test/`.
- Project structure reorganized: `ontology/`, `data/`, `queries/`, `test/`, `case-notes/`, `docs/`, `sources/`.

### Known gaps

- Tone value list is provisional; fix it after the pilot round.
- Namespace `https://example.org/imagery#` is a placeholder.
- No `LICENSE` file yet (choose one and add authors).
- No SHACL shapes yet; only the negative queries check data quality.
- Most classes and properties have a label but no definition or example.
- No axioms beyond domain and range (no disjointness, functional properties or cardinality).
- No real annotations yet.
