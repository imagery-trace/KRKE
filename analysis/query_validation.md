# Query Result Validation

## 1. Objective

This document checks two things:

1. whether the SPARQL queries return results that agree with the final CSV annotations, and
2. whether the conversion from CSV to RDF keeps the information that the competency questions need.

It combines an automated comparison, computed independently of RDF and SPARQL, with manual spot-checks of selected cases.

It evaluates the **correctness of the queries and of the conversion**, not the accuracy of the annotations themselves, and not the accuracy of the pilot draft. The comparison of the pilot draft with the verified annotations is documented separately in [Annotation Evaluation](../extraction/evaluation.md), with detailed statistical results available in [Agreement Results](../extraction/agreement-results.md).

## 2. Dataset

| Item | Count |
|---|---:|
| Tang poems | 20 |
| Images (`images.csv`) | 140 |
| Image renderings (`renderings.csv`) | 179 |
| Line renderings (`line_renderings.csv`) | 36 |
| RDF triples (ontology + data) | 8,030 |

The ontology (`ontology/imagery.ttl`) and the data (`data/imagery-data.ttl`) were loaded into one RDFLib graph. Both are needed: several queries read labels (for example the English poem titles) defined together with the data and the vocabulary.

## 3. Method

### 3.1 Running the queries

`analysis/run_real_queries.py` runs all 17 queries in `queries/` on the full graph and writes one CSV per query to `analysis/results/`, plus `query_summary.csv`.

- The 13 research queries (A1–E3) all ran without error. Their status is `OK`, which means only that they ran: real data has no expected row count to check against.
- The 4 negative queries (N1–N4) look for violations of modelling rules (for example an Omitted rendering that still has a target). All four returned zero rows (`PASS`).

These results are kept apart from `test/results/`, which holds the results on invented test data.

### 3.2 Independent reconstruction from the CSV files

`analysis/validate_results.py` recomputes the expected result of six queries directly from the CSV files in `data/`, using only Python's `csv` module and `collections.Counter`, without RDFLib or SPARQL. It then compares the expected result with the SPARQL output in `analysis/results/`.

```
              ┌─ csv_to_rdf.py → imagery-data.ttl → SPARQL → analysis/results/
data/*.csv ───┤
              └─ csv + Counter ───────────────────────────→ expected result
                                                                  ↓
                                                    compared → PASS / FAIL
```

The comparison covers:

- result counts,
- the full value of every output field,
- how often each record occurs (a `Counter`, not a set, so duplicates are counted),
- per-poem aggregates, including poems with a count of zero (A1),
- missing and unexpected records.

Because both paths start from the same CSV files, agreement shows that the conversion and the queries are correct. It does not show that the annotations are correct.

### 3.3 Choice of the six queries

The six queries cover the main query patterns in the project:

| Query | Pattern | What makes it a useful test |
|---|---|---|
| A1 | Grouped count | Follows rendering → realization → line → text → poem; poems with zero omissions must also match |
| E3 | Grouped count and percentage | SPARQL `ROUND` rounds halves up, Python `round` rounds to even; the script uses integer arithmetic to match SPARQL |
| A2 | List of records | Uses both the source and the target realization |
| B1 | Value derived by comparison | The modality shift is not stored; it is derived by comparing source and target |
| C1 | Facet restricted by a filter | Only ConventionalSymbol and PersonalSymbol images |
| D1 | Line-level annotation | Uses `LineRendering`, not `ImageRendering` |

### 3.4 Consistency check for D1

For D1 the script also checks two codebook rules directly: a line rendering marked `juxtaposition_broken = true` must have a Juxtaposed source line and a non-empty `added_connective`. Violations are written to `D1_consistency_issues.csv`.

### 3.5 Manual spot-checks

For each validated query, one or more records were traced back to the source line and, where available, to the English translation. The evidence files (`*_evidence.csv`) list the records with their identifiers to make this tracing possible.

## 4. Results of the comparison

| Query | Description | Compared | Result |
|---|---|---|---|
| A1 | Omitted images per poem | 20 poems; 9 omitted renderings in 7 poems | PASS |
| A2 | Substituted images | 23 records | PASS |
| B1 | Sensory modality shifts | 2 records | PASS |
| C1 | Symbolism lost | 10 records | PASS |
| D1 | Broken juxtaposition | 16 records | PASS |
| E3 | Non-Retained renderings per poem | 20 poem rows | PASS |

All six queries agree with the CSV reconstruction. No missing or unexpected record was found. The per-query comparison is in `analysis/validation/*_validation.csv`; the overall result is in `validation_summary.csv`.

The B3 query (Connotation vs. Context) returns 25 records in which the contextual tone differs from the conventional connotation. These results were generated successfully but were not independently reconstructed from the CSV files. The count represents observed mismatches rather than a mismatch rate.

The D1 consistency check found no violation (`D1_consistency_issues.csv` contains only its header).

**One annotation gap (now closed).** An earlier run of `validate_results.py` reported 42 symbolic renderings with a source realization, of which one had no value for `symbolism_lost`. Inspection of `data/renderings.csv` identified it as `denggao_r_L5_ke` (登高, 客, ConventionalSymbol). The codebook requires the two symbolism flags for every such rendering. It was a gap in the data, not a query error, and did not affect the C1 comparison (which uses only records marked `true`), but it affected the denominator in Section 6.2. The annotators filled it (`false` and `false`: the far-from-home sense of 客 is still readable in the English) and `check_data.py` now rejects such a gap. The script counts only renderings with a source; the Added rendering of 天河 (秋夕) has none and, by codebook 4.2, keeps both flags empty.

## 5. Manual spot-checks

### A1 — Omitted images

Poem: 秋夕 (In the Autumn Night)

- L1: 秋光
- L3: 水

Both images are annotated as Omitted. The corresponding English lines do not reproduce them explicitly. The two records agree with the A1 count for this poem (2).

### A2 — Substituted images

Poem: 夜雨寄北 (Note On a Rainy Night to a Friend in the North)

| Source image | Source form | Target form | Outcome |
|---|---|---|---|
| candle | 西窗烛 | wicks | Substituted |

The translation replaces the candle with one of its parts. Source and target forms match the A2 output.

### B1 — Sensory modality shifts

Both modality shifts in the corpus:

| Poem | Source form | Target form | Shift | Outcome |
|---|---|---|---|---|
| 夜雨寄北 | 巴山夜雨 | the rain | Auditory → Visual | Retained |
| 枫桥夜泊 | 霜 | the frost | Tactile → Visual | Retained |

Both renderings are Retained: keeping an image does not imply keeping its annotated sensory modality. Sensory readings depend on context, and other readings are possible.

### C1 — Symbolism lost

| Poem | Source form | Target form | Outcome |
|---|---|---|---|
| 秋夕 | 流萤 | fireflies | Retained |
| 秋夕 | 轻罗小扇 | little silk fan | Explicated |
| 相思 | 红豆 | red berries | Substituted |

All three images are ConventionalSymbol with `symbolism_lost = true`. Symbolic loss occurs under different outcomes, including Retained. The check confirms agreement with the final annotations; it is not an independent judgement of every symbolic meaning.

### D1 — Broken juxtaposition

Poem: 鸟鸣涧 (Birds Calling in the Ravine), L1: 人闲桂花落

The source line is annotated as Juxtaposed, `juxtaposition_broken = true`, with the added connective "as". The English makes the relation between the two scenes explicit. The record agrees with the D1 output.

### E3 — Non-Retained renderings

Poem: 鸟鸣涧 (Birds Calling in the Ravine)

| Renderings | Retained | Non-Retained | Changed |
|---:|---:|---:|---:|
| 7 | 7 | 0 | 0% |

All seven renderings were inspected and are Retained, in agreement with E3. Together with D1, this poem shows that every image can be retained while the structure of a line changes.

## 6. Descriptive statistics

### 6.1 Translation outcomes

| Outcome | Count | Share |
|---|---:|---:|
| Retained | 104 | 58.10% |
| Substituted | 23 | 12.85% |
| Explicated | 13 | 7.26% |
| Generalized | 12 | 6.70% |
| Added | 10 | 5.59% |
| Omitted | 9 | 5.03% |
| Specified | 8 | 4.47% |
| **Total** | **179** | **100%** |

Source: `analysis/validation/outcome_distribution.csv`.

`Added` renderings have no source image: they record English images with no Chinese counterpart. Over all 179 renderings, 75 (41.90%) are not Retained. Counting only the 169 renderings that start from a Chinese image, 65 (38.46%) are not Retained. E3 and Figures 1–3 use the first definition (all renderings), as the E3 query does.

### 6.2 Change rates by dimension

| Dimension | Changed | Denominator | Rate |
|---|---:|---:|---:|
| Sensory modality shift | 2 | 138 | 1.45% |
| Symbolism lost | 10 | 42 | 23.81% |
| Broken juxtaposition | 16 | 24 | 66.67% |

Each rate has its own denominator:

- **Sensory modality:** the 138 renderings that have both a source and a target realization, with a modality on both. Excluded: 19 renderings without a pair (9 Omitted, 10 Added) and 22 with a missing modality.
- **Symbolism:** the 42 renderings of symbolic images with a source realization, all with `symbolism_lost` filled (see the annotation gap in Section 4).
- **Juxtaposition:** the 24 line renderings whose source line is Juxtaposed, out of 36 line renderings; all 24 are annotated.

The three rates measure different things on different populations and should not be compared as if they were the same measure.

## 7. Figures

`analysis/visualize_results.py` draws seven figures from the files in `analysis/results/` and `analysis/validation/` and saves each as PNG and SVG in `analysis/figures/`.

| Figure | Content | Data |
|---|---|---|
| 1 | Distribution of the seven outcomes | `outcome_distribution.csv` |
| 2 | Retained and non-Retained renderings per poem | E3 |
| 3 | Non-Retained rate per poem against the corpus rate | E3 |
| 4 | Omitted images per poem | A1 |
| 5 | Sensory modality shifts | B1 and `data/` |
| 6 | Symbolism lost, overall and by outcome | C1 and `data/` |
| 7 | Broken and preserved juxtaposition | D1 and `data/` |

## 8. Reproducibility

From the repository root:

```bash
python -m pip install -r requirements.txt
python -m pip install "matplotlib>=3.7"

python test/run_queries.py              # queries on the invented test data
python analysis/run_real_queries.py     # 1. queries on the real data
python analysis/validate_results.py     # 2. comparison with the CSV files
python analysis/visualize_results.py    # 3. figures
```

The query execution script also generates `analysis/results/input_versions.csv`, which records the MD5 fingerprints of the ontology, RDF dataset, and SPARQL query files used in each execution. These fingerprints support input version tracking and help identify changes affecting the reproducibility of the query results.

Run steps 1–3 in this order: each step reads the output of the step before. After `data/imagery-data.ttl` is regenerated, run all three again. Repeated runs using the same data and code reproduce the same numerical results, although figure metadata and internal identifiers may differ.

Generated files:

| Path | Content |
|---|---|
| `analysis/results/*.csv` | SPARQL output, one file per query |
| `analysis/results/query_summary.csv` | Row count and status of each query |
| `analysis/validation/*_validation.csv` | Comparison of CSV and SPARQL, record by record |
| `analysis/validation/*_evidence.csv` | Source records for manual inspection |
| `analysis/validation/D1_consistency_issues.csv` | Violations of the D1 annotation rules (empty = none) |
| `analysis/validation/outcome_distribution.csv` | Outcome counts and shares |
| `analysis/validation/validation_summary.csv` | PASS/FAIL per validated query |
| `analysis/figures/` | Figures 1–7 (PNG and SVG) |

## 9. Limitations

**Scope of the validation**

- Six of the thirteen research queries were reconstructed independently. A3, A4, B2, B3, B5, C2 and D2 were run but not reconstructed.
- Where a query filters records out, errors in excluded records may not appear in the comparison. D1 includes additional consistency checks (Section 3.4), while the completeness of applicable symbolism flags for C1 is checked separately by `data/check_data.py`. These checks do not establish the correctness of literary interpretations.
- Agreement between the CSV files and the queries does not show that the annotations are correct. Manual spot-checks covered selected records, not the whole dataset.
- B3 identifies mismatches between conventional connotation and contextual tone, but does not calculate their proportion among all comparable realizations. It also does not distinguish between Chinese and English realizations. Consequently, its results cannot establish whether these differences arise from the original poetic context or from translation.

**Annotations**

- Sensory modality, contextual tone and symbolism involve interpretation.
- No image is annotated as PersonalSymbol, although the codebook defines the category. C1 results therefore concern conventional symbols only.
- `added_connective` records connecting words and short phrases (for example "parted by"), not only conjunctions and prepositions.
- A non-Retained outcome records a change in translation, not necessarily an error or a loss.

**Corpus**

- The corpus has twenty selected Tang poems with one translation each; the figures should not be generalized to the translation of classical Chinese poetry as a whole.
- The full English translations are not reproduced, because their copyright status is uncertain.

## 10. Conclusion

All 17 queries ran on the full knowledge graph, and the four negative queries found no violation. The six independently reconstructed queries agree with the final CSV annotations, record by record. This supports the correctness of the RDF conversion and of the tested queries; the correctness of the annotations rests on the manual checks and on the annotation process itself.

The results also show why image-level, symbolic, sensory and line-level phenomena are recorded as separate dimensions: an image can be Retained while its sensory modality, its symbolism or the structure of its line changes.
