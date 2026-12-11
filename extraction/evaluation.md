# Annotation Evaluation

## 1. Evaluation Objectives

The evaluation examines the reliability of the knowledge extraction and annotation workflow developed for Imagery Trace. Its purpose is to assess how much the pilot draft was changed in review, identify the types of annotations that require human intervention, and examine the role of human adjudication in improving the final dataset.

The evaluation addresses three main questions:

- How closely does the pilot draft agree with the final human-verified annotations?
- Which annotation fields show higher or lower levels of agreement?
- To what extent are initial annotations retained, modified, removed, or supplemented during human review?

This evaluation focuses on knowledge extraction and annotation. The correctness of RDF conversion and SPARQL query results is examined separately in [Query Result Validation](../analysis/query_validation.md).

## 2. Dataset and Methodology

### 2.1 Evaluation datasets

The evaluation covers two stages of the annotation workflow:

| Stage | Poems | Evaluation |
|---|---:|---|
| Pilot annotation | 4 | Comparison of the pilot draft, the pilot tables of B and C, and the final data |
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

## 3. Pilot Draft and Human Review

### 3.1 Image identification and human revision

The pilot draft (`annotations/pilot/claude-v0.3/`, codebook v0.3) was made in two steps: the three annotators first annotated the four pilot poems independently, and Claude then merged the three annotations into one table, following the three annotators' discussion. The draft was compared with the final annotations of the four pilot poems.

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

This indicates that although the draft provided a useful starting point for image identification, substantial human intervention was required at the attribute level.

The perfect image-identification score should be interpreted cautiously because the final pilot annotations were constructed using the draft as a starting point.

#### Comparison with human pilot annotations

The pilot annotations produced by B and C were also compared with the final dataset.

| Annotation source | Initial | Matched | Unchanged | Changed | Removed | Added | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Draft | 42 | 42 | 12 | 30 | 0 | 0 | 1.00 |
| B | 50 | 42 | 10 | 32 | 8 | 0 | 0.91 |
| C | 44 | 41 | 11 | 30 | 3 | 1 | 0.95 |

These results describe agreement with the final dataset rather than independent annotation performance. The comparison is influenced by the choice of the initial annotation base and differences between codebook versions.

### 3.2 Field-level agreement

The following table presents the proportion of matched draft annotations whose field values agree with the final data.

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

Referent category was not annotated during the pilot. Presence was introduced in Codebook v0.3 and was therefore not annotated by B and C, who used v0.2. As specified in the generated agreement report, these fields are excluded from the revision counts (Unchanged and Changed), pairwise comparisons, and disagreement list. Presence agreement between the draft and the final data is nevertheless reported separately in the table above.

The relatively low agreement for `symbolism` is particularly notable. The draft left this field empty for most images, whereas the final annotations supplied additional values. Consequently, the result reflects annotation completeness as well as differences in classification.

These findings suggest that culturally specific and interpretative properties require particular attention during human review. They do not establish independent measures of annotation accuracy.

## 4. Human Annotation and Adjudication

### 4.1 Inter-annotator agreement

During the main annotation stage, the 16 poems were divided into three groups.

| Group | Annotators | Adjudicated by | Poems | Matched realizations | Positive specific agreement |
|---|---|---|---:|---:|---:|
| Group 1 | A and B | C | 4 | 36 | 0.94 |
| Group 2 | B and C | A | 6 | 42 | 0.92 |
| Group 3 | A and C | B | 6 | 37 | 0.86 |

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

A third annotator reviewed the disagreements in each group. The final dataset was built from one annotator's table per group (B's for group 1, C's for groups 2 and 3) and then corrected according to the adjudication.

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

The dictionary baseline and the pilot results are based on different evaluation scopes. Their overall scores should therefore not be treated as a direct performance comparison.

## 6. Checks of the Linked Data

Two parts of the data point outside the project: the Wikidata links of the images and the translators of the English texts. Both were checked by B on 2026-12-10.

### 6.1 Wikidata links

132 of the 140 images link to a Wikidata item. Each link also says how close the item is: 67 are exact (the same concept), 46 close (nearly the same, with a difference the note states) and 19 broad (the item is a wider concept, such as *rain* for 夜雨). The other 8 images have no link, because no item fits and a wrong link would be worse than none.

Every linked item was fetched again from the Wikidata API: all 132 links resolve (to 116 different items, since some images share an item), and none is a redirect or a disambiguation page. For new or replaced links, the label, the description and the class of the item were read; for places, also the administrative unit. In this check 33 links were added and 6 replaced. The validator (`../data/check_data.py`) requires a level for every link and lets only one image mark a given item exact, since `skos:exactMatch` is transitive. The candidates were proposed with the help of Claude; B decided every link and level. The reason for each link, and for each missing one, is in [wikidata-candidates.md](wikidata-candidates.md).

### 6.2 Translators

cn-poetry.com names a translator on only two of the twenty pages. Each English text was therefore compared line by line with Witter Bynner's *The Jade Mountain* (New York: Knopf, 1929), using the Wikisource transcription of its 1945 printing, a reprint of the 1929 edition.

| Result | Translations |
|---|---:|
| Bynner, the same text word for word | 14 |
| Xu Yuan-chong, as credited on the page | 1 |
| Translator not identified | 5 |

In the fourteen, the only differences are punctuation, capitals and two place names in a newer spelling (Yangzhou, Suzhou). One of the fourteen pages credits Kiang Kanghu; the book was translated by Bynner from Kiang's texts. Of the five, 早发白帝城 is in the book in a different version, and the other four are not in the book. On 2026-12-01 the page of 蝉 credited Xu Yuan-chong, who is recorded as its translator. The book page and the reasoning for each poem are in `translator_basis` in [translations.csv](../data/translations.csv).

The check matters for two reasons. The results describe this one set of translations, made by different people. And because Bynner's translations may still be in copyright, the full English texts are not published here.

## 7. Limitations and Conclusion

### 7.1 Limitations

Several limitations must be considered when interpreting the evaluation:

- The comparison with the draft covers only four pilot poems.
- The final pilot annotations were derived from the draft and subsequently reviewed by the annotators. The reference data is therefore not independent of the evaluated draft.
- The pilot human annotations were produced using Codebook v0.2, whereas the draft followed v0.3. Some disagreements reflect changes in annotation rules.
- Field-level agreement is influenced by missing values and the conventions used to compare them.
- Image matching relies on character overlap and label similarity rather than independently verified semantic equivalence.
- The limited corpus size restricts the generalizability of the findings.
- Literary interpretation, particularly symbolism and contextual tone, remains subject to human judgment.

### 7.2 Conclusion

The pilot draft was a useful start. In the pilot it contained every image of the final data, though the final pilot data grew out of the draft. But 30 of its 42 images (71%) had at least one field changed in review, and the fields that need interpretation, symbolism and contextual tone, are also where the annotators agree least.

So the draft could not replace independent annotation or adjudication. These figures describe that human-in-the-loop workflow, not the accuracy of any single annotator or tool.

## 8. Reproducibility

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