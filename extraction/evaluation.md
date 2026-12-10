# Annotation Evaluation

## 1. Evaluation Objectives

The evaluation examines the reliability of the knowledge extraction and annotation workflow developed for Imagery Trace. Its purpose is to assess the contribution of LLM-assisted annotation, identify the types of annotations that require human intervention, and examine the role of human adjudication in improving the final dataset.

The evaluation addresses three main questions:

- How closely do the initial LLM-generated annotations agree with the final human-verified annotations?
- Which annotation fields show higher or lower levels of agreement?
- To what extent are initial annotations retained, modified, removed, or supplemented during human review?

This evaluation focuses on knowledge extraction and annotation. The correctness of RDF conversion and SPARQL query results is examined separately in [Query Result Validation](../analysis/query_validation.md).

## 2. Dataset and Methodology

### 2.1 Evaluation datasets

The evaluation covers two stages of the annotation workflow:

| Stage | Poems | Evaluation |
|---|---:|---|
| Pilot annotation | 4 | Comparison of the LLM draft, human annotations, and final data |
| Main annotation | 16 | Inter-annotator agreement and comparison with adjudicated data |
| Full corpus | 20 | Dictionary-based image identification baseline |

The pilot consists of four poems: 静夜思, 商山早行, 枫桥夜泊, and 夏日南亭怀辛大.

The main annotation stage consists of three groups of poems. Each poem was independently annotated by two annotators and reviewed by the third.

The evaluation uses the preserved annotation tables in `annotations/` and the final human-verified data in `../data/`.

### 2.2 Record matching

As annotators used different identifiers, image realizations are not matched directly by `image_id`.

Instead, Chinese image realizations are matched according to their source line and overlapping characters in their surface forms. Candidate matches are prioritized according to label similarity, surface-form containment, and character overlap. Each realization can be matched only once.

This heuristic matching procedure establishes correspondence between annotation records but does not guarantee complete semantic equivalence, particularly when annotators apply different segmentation strategies.

The detailed matching algorithm is implemented in [evaluate.py](evaluate.py).

### 2.3 Evaluation metrics

Image identification is evaluated using precision, recall, and F1-score when the final data is treated as the reference.

Agreement between annotators is measured using positive specific agreement:

`Positive specific agreement = 2 × matched / (images X + images Y)`

Field-level comparisons use observed agreement and, where applicable, Cohen's kappa.

Two conventions are used for missing values:

- **All:** empty cells are treated as a separate value.
- **Both filled:** only records with values provided by both sides are compared.

To examine the effect of human review, initial annotations are classified as follows:

| Category | Definition |
|---|---|
| Unchanged | A matched realization whose compared values remain unchanged |
| Changed | A matched realization with at least one modified value |
| Removed | An initial realization without a corresponding match in the final data |
| Added | A realization in the final data without a corresponding initial match |

These revision categories refer to Chinese image realizations. They are distinct from the translation outcomes Added and Omitted, which describe changes between the Chinese source text and its English translation.

The final human-verified dataset serves as the comparison reference, rather than an independently established gold standard.

## 3. LLM-Assisted Annotation Evaluation

### 3.1 Image identification and human revision

The LLM-generated draft was compared with the final annotations of the four pilot poems.

| Metric | Result |
|---|---:|
| Initial Chinese image realizations | 42 |
| Final Chinese image realizations | 42 |
| Matched realizations | 42 |
| Unchanged | 12 |
| Changed | 30 |
| Removed | 0 |
| Added by human review | 0 |
| Precision | 1.00 |
| Recall | 1.00 |
| F1-score | 1.00 |

The distribution of revisions is:

| Revision category | Count | Percentage |
|---|---:|---:|
| Unchanged | 12 | 28.57% |
| Changed | 30 | 71.43% |
| Removed | 0 | 0.00% |
| Total initial realizations | 42 | 100.00% |

All initial Chinese image realizations were matched with the final dataset. However, 71.43% of these realizations underwent at least one change in the compared annotation fields.

This indicates that although the LLM draft provided a useful starting point for image identification, substantial human intervention was required at the attribute level.

The perfect image-identification score should be interpreted cautiously because the final pilot annotations were constructed using the LLM draft as a starting point.

#### Comparison with human pilot annotations

The pilot annotations produced by B and C were also compared with the final dataset.

| Annotation source | Initial | Matched | Unchanged | Changed | Removed | Added | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| LLM | 42 | 42 | 12 | 30 | 0 | 0 | 1.00 |
| B | 50 | 42 | 10 | 32 | 8 | 0 | 0.91 |
| C | 44 | 41 | 11 | 30 | 3 | 1 | 0.95 |

These results describe agreement with the final dataset rather than independent annotation performance. The comparison is influenced by the choice of the initial annotation base and differences between codebook versions.

### 3.2 Field-level agreement

The following table presents the proportion of matched LLM annotations whose field values agree with the final data.

| Annotation field | Agreement with final data |
|---|---:|
| Chinese image label | 100% |
| Surface form | 100% |
| Chinese sensory modality | 100% |
| Chinese contextual tone | 98% |
| Chinese presence | 100% |
| BORDERLINE flag | 100% |
| Has an English counterpart | 100% |
| English sensory modality | 100% |
| English contextual tone | 100% |
| English presence | 100% |
| Translation outcome | 98% |
| Symbolism loss | 81% |
| Symbolism explanation | 81% |
| Symbolism | 31% |
| Conventional connotation | 83% |
| Referent category | Not evaluated |

The percentages are calculated over 42 matched Chinese image realizations, following the rounding convention of the generated agreement report. Empty values are treated as distinct values in these comparisons.

Referent category was not annotated during the pilot. Presence was introduced in Codebook v0.3 and was therefore not annotated by B and C, who used v0.2. As specified in the generated agreement report, these fields are excluded from the revision counts (Unchanged and Changed), pairwise comparisons, and disagreement list. Presence agreement between the LLM draft and the final data is nevertheless reported separately in the table above.

The relatively low agreement for `symbolism` is particularly notable. The LLM draft left this field empty for many images, whereas the final annotations supplied additional values. Consequently, the result reflects annotation completeness as well as differences in classification.

These findings suggest that culturally specific and interpretative properties require particular attention during human review. They do not establish independent measures of LLM classification accuracy.

## 4. Human Annotation and Adjudication

### 4.1 Inter-annotator agreement

During the main annotation stage, the 16 poems were divided into three groups.

| Group | Annotators | Poems | Matched realizations | Positive specific agreement |
|---|---|---:|---:|---:|
| Group 1 | A and B | 4 | 36 | 0.94 |
| Group 2 | B and C | 6 | 42 | 0.92 |
| Group 3 | A and C | 6 | 37 | 0.86 |

Across the three groups, 115 matched Chinese image realizations were compared.

Selected field-level agreement results are presented below. Empty cells are treated as values in these comparisons.

| Annotation field | Agreement | Cohen's kappa |
|---|---:|---:|
| Referent category | 97% | 0.94 |
| Chinese sensory modality | 90% | 0.76 |
| Chinese presence | 90% | 0.64 |
| English sensory modality | 88% | 0.74 |
| Translation outcome | 77% | 0.64 |
| Chinese contextual tone | 74% | 0.70 |
| Symbolism | 71% | 0.40 |
| English contextual tone | 62% | 0.55 |

The results show relatively high agreement for referent categories and sensory modalities. Lower agreement is observed for contextual tone, symbolism, and translation outcomes.

These differences reflect the interpretative challenges involved in identifying and describing poetic imagery, even when annotators follow a shared codebook.

When only records with values provided by both annotators are compared, agreement increases for several fields.

| Annotation field | All (n = 115) | Both filled | Both-filled n |
|---|---:|---:|---:|
| Chinese sensory modality | 90% | 97% | 98 |
| Chinese contextual tone | 74% | 86% | 88 |
| English sensory modality | 88% | 98% | 87 |
| English contextual tone | 62% | 80% | 66 |
| Symbolism | 71% | 92% | 89 |

These differences highlight the influence of annotation completeness and missing-value handling on the reported agreement. However, the two measures use different denominators and should not be interpreted as directly equivalent estimates.

### 4.2 Role of adjudication

The adjudication process addressed differences in image identification, segmentation, naming, and attribute assignment.

A third annotator reviewed the disagreements in each group, and the final dataset was constructed by correcting the selected base annotation tables.

Human adjudication therefore contributed to:

- Resolving differences in image boundaries and granularity.
- Harmonizing the application of controlled vocabulary.
- Reviewing culturally specific symbolic associations.
- Resolving disagreements in translation outcomes and contextual tone.
- Improving consistency across the final dataset.

The detailed adjudication records are available in [adjudication/](adjudication/).

Agreement with the final dataset should not be interpreted as an independent ranking of annotators, since the final data was constructed from one annotator's table per group before correction.

## 5. Dictionary-Based Baseline

A dictionary-based baseline was implemented to provide a simple reference for Chinese image identification.

For each poem, the image labels and surface forms annotated in the other 19 poems were used as a dictionary. Matching was performed on the Chinese source lines, prioritizing longer expressions and avoiding overlaps.

Across the full corpus, the baseline produced the following results:

| Metric | Result |
|---|---:|
| Final Chinese image realizations | 169 |
| Dictionary matches found | 103 |
| Matches with final data | 84 |
| Precision | 0.82 |
| Recall | 0.50 |
| F1-score | 0.62 |

The baseline identifies many recurring image expressions but has limited coverage of expressions that are specific to individual poems.

It also cannot assign sensory, symbolic, contextual, or translation-related attributes.

The dictionary baseline and the LLM pilot results are based on different evaluation scopes. Their overall scores should therefore not be treated as a direct performance comparison.

## 6. Limitations and Conclusion

### 6.1 Limitations

Several limitations must be considered when interpreting the evaluation:

- The LLM evaluation covers only four pilot poems.
- The final pilot annotations were derived from the LLM draft and subsequently reviewed by human annotators. The reference data is therefore not independent of the evaluated draft.
- The pilot human annotations were produced using Codebook v0.2, whereas the LLM draft followed v0.3. Some disagreements reflect changes in annotation rules.
- Field-level agreement is influenced by missing values and the conventions used to compare them.
- Image matching relies on character overlap and label similarity rather than independently verified semantic equivalence.
- The limited corpus size restricts the generalizability of the findings.
- Literary interpretation, particularly symbolism and contextual tone, remains subject to human judgment.

### 6.2 Conclusion

The evaluation demonstrates the usefulness of LLM-assisted annotation as a starting point for knowledge extraction from Tang poetry.

However, the substantial proportion of revised annotations and the lower agreement observed for interpretative fields highlight the continuing importance of human expertise.

The combination of LLM-assisted drafting, independent human annotation, and collaborative adjudication supports the construction of a more consistent and interpretable knowledge graph.

The evaluation should therefore be understood as an assessment of a human-in-the-loop annotation workflow rather than an independent benchmark of LLM performance.

## 7. Reproducibility

The evaluation can be reproduced from the repository root using:

`python3 extraction/evaluate.py`

To additionally check the matching counts against the recorded adjudication differences, run:

`python3 extraction/evaluate.py --check`

The evaluation implementation and the consistency of the generated outputs can also be tested using:

`python3 test/run_evaluate_checks.py`

At the time of validation, all 22 checks passed, covering agreement metrics, record matching, missing-value handling, consistency with adjudication records, and reproducibility of the generated outputs.

The scripts generate the following detailed outputs:

- [Agreement results](agreement-results.md)
- [Agreement disagreements](agreement-disagreements.csv)

The generated reports provide the underlying numerical evidence for this evaluation.