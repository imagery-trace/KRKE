# Adjudication record, group 1

| | |
|---|---|
| Poems | denggao 登高 (8 lines), chunwang 春望 (8), yueyeyishedi 月夜忆舍弟 (8), xiangsi 相思 (4) |
| Annotators | A (`extraction/annotations/main/annotator-A`), B (`extraction/annotations/main/annotator-B`) |
| Adjudicator | C (@seren), 7 December 2026 |
| Basis | codebook v0.3; difference report `extraction/adjudication/differences.md` |
| Workflow | LLM draft → A and B check separately → C adjudicates → written into the CSV files, `annotation_method` = HumanVerified |

About this version: English translation of the original Chinese record (《KRKE 第一组裁定记录》, 7 Dec 2026). Only the language and the layout were changed, to match the records of groups 2 and 3; every decision, value, count and reason is as in the original. Section 8 was added afterwards and is marked as such. Poems are named by their ID in `data/poems.csv`.

Legend: `·` = empty cell; `–` = not given in the original record; BL = BORDERLINE.

## 1. Overview

All disagreements in the 4 poems (28 lines) of group 1 are adjudicated. On the 36 images that both A and B annotated, outcome agreement is 29/36 (kappa 0.69). After adjudication, 40 Chinese image realizations and 2 Added images remain.

**AI assistance statement (rule j).** Claude collected the differences and made first suggestions. C adjudicated most of the disagreements; the 13 items C did not adjudicate were decided by Claude with C's authorisation, and 3 more were corrected according to the reasons C herself had written. The source of each item is given in the Basis column of section 4, and C can overturn any of them.

Basis column: **C** = C's decision; **C (corrected)** = C's chosen option contradicted her own reason and was corrected to follow the reason; **Claude** = decided by Claude with C's authorisation.

## 2. Adjudication principles

Not stated as general rules in the original record; each disagreement was decided case by case under codebook v0.3, with the source given per item (section 1).

## 3. Agreement and tendencies

The disagreements concentrate in three places: image segmentation (whether BORDERLINE items are annotated), the limits between outcomes (Retained against Explicated and Generalized), and English tone (A mostly copied the Chinese). The first two are rule problems; the third is that A did not apply rule h.

### 3.1 Agreement (the 36 images annotated by both)

| Field | Agreement | Kappa (where both filled) | Comment |
|---|---|---|---|
| modality_zh | 34/36 | 0.87 | high |
| tone_zh | 29/36 | 0.91 | most disagreements: one side empty |
| presence_zh | 35/36 | 0.92 | high |
| modality_en | 34/36 | 1.00 | high |
| tone_en | 22/36 | 0.74 | rather low |
| outcome | 29/36 | 0.69 | rather low; the core disagreement |
| symbolism | 34/36 | 0.85 | high |
| symbolism_lost | 34/36 (both filled: 8) | 0.60 | too few items |
| symbolism_explained | 34/36 (both filled: 8) | 0.00 | too few items; the kappa is meaningless |
| referent_category | 34/36 | 0.91 | high |

### 3.2 Systematic tendencies

| Aspect | A | B |
|---|---|---|
| Range of images | narrow: 36 images; BORDERLINE items not annotated | wide: 41 images; following "when unsure, annotate", annotated 客, 多病, 君, 此物, 兵 |
| label | tends to the whole word (猿啸, 霜鬓, 浊酒杯) | head word (猿, 鬓, 杯), closer to v0.3 |
| English surface | with articles and verbs (Birds are flying homeward) | head word only (Birds) |
| English tone | 28/29 the same as the Chinese | 22/34 the same as the Chinese |
| When unsure | often leaves empty | often fills a value and writes the alternative in `note` |
| Added | 1 (wanderer) | 3 (waterfall, dust, frost) |
| Emotional turn | none marked in denggao; `false` on lines without a turn | marked in every poem; one more in yueyeyishedi; lines without a turn left empty |
| Format | rendering_id not standard; method = Manual | standard; method = HumanVerified |

## 4. Decisions

58 disagreements adjudicated in all.

### 4.1 Image segmentation (S1)

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao L5 | 客 | image | not annotated | annotated, BL | B | v0.3 lists 客 in the BORDERLINE group: annotate and flag | C |
| denggao L6 | 多病 | image | not annotated | annotated, BL | B | bodily state (S3) | C |
| yueyeyishedi L8 | 兵 | image | not annotated | annotated, BL | A | 未休兵 means the fighting, an abstract event; the codebook gives an explicit basis | C |
| xiangsi L3 | 君 | image | not annotated | annotated, BL | B | the addressee, a person only thought of | C |
| xiangsi L4 | 此物 | image | not annotated | annotated, second realization of 红豆 | B | the English states the symbolic meaning in this line, a key data point for C2; the rule for pronoun-like words goes to the meeting | C |

### 4.2 Labels and surface forms

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao | 猿啸, 霜鬓, 浊酒杯 | label | whole word | 猿, 鬓, 杯 | B | the label takes the head word | C |
| denggao | 天高, 风急, 猿啸 | surface | 天高, 风急, 猿啸 | 天, 风, 猿啸 | A | 高 and 急 carry the visual and tactile content | C |
| yueyeyishedi L1 | 人行 | surface | 人行 | 人 | B | 行 is an ordinary action with no sensory content | C |
| yueyeyishedi L1 | 戍鼓 | label | 戍鼓 | 鼓 | A | as with 征铎: 戍 decides which kind of drum | C |
| all | English surface | style | with articles and verbs | head word only | head word + the modifiers that have a counterpart; no articles or verbs | keeping the modifiers makes comparing them possible | Claude |

### 4.3 Chinese realizations

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao L2 | 渚, 沙 | tone_zh | · | Desolate | B | together with 风急 and 猿啸哀 they form a cold, bleak scene | C |
| denggao L2 | 鸟 | tone_zh | · | Lonely | A (empty) | the line does not stress a lone bird | C |
| chunwang L1 | 国 | tone_zh | Desolate | Grieving | A | the ruined, desolate state of the country after its destruction | C |
| chunwang L4 | 鸟 | modality_zh | Visual | Auditory | B | the birdsong startles the poet: mainly auditory | C |
| chunwang L6 | 家书 | BORDERLINE | no | yes | A | 家书 is the material carrier of longing for one's family | C |
| yueyeyishedi L4 | 故乡 | BORDERLINE | no | yes | B | explicitly listed in the codebook | C |
| yueyeyishedi L7 | 书 | tone_zh | Nostalgic | Anxious | B | worry that letters do not arrive in wartime | C |
| yueyeyishedi L7 | 书 | presence_zh | Remembered | Perceived | B | nothing says a particular letter is being remembered | C |
| yueyeyishedi L7 | 书 | BORDERLINE | no | yes | B | 寄书长不达 is a statement, not a scene (test 2) | Claude |
| xiangsi L1 | 南国 | modality_zh | Visual | · | B | it only gives the geographical setting; no scene is described | C |
| xiangsi L1 | 南国 | BORDERLINE | no | yes | B | a geographical space forming the setting of the poem | C |
| xiangsi L1, L2 | 红豆, 枝 | tone_zh | Joyful | · | B | spring and growing plants do not necessarily mean joy | C |

### 4.4 English realizations

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao L1 | 天 | tone_en | Lofty | · | A | the translation stresses the height and breadth of the sky | C |
| denggao L2 | 鸟 | tone_en | · | Serene | A (empty) | flying does not necessarily mean calm; the translation does not show it | C |
| denggao L3 | 落木 | tone_en | Desolate | · | B (empty) | the waterfall simile shows abundance rather than decline; rule h: empty when unclear | Claude |
| chunwang L1 | 山, 河 | tone_en | Desolate | · | B (empty) | endure means continuing to exist; no desolation can be seen | Claude |
| chunwang L1 | 国 | tone_en | Desolate | Grieving | A | sundered is a broken, ruined state, as in the Chinese decision | Claude |
| chunwang L2 | 草, 木 | tone_en | Desolate | Joyful | B | comes green again is revival; alternative Serene. Chinese Desolate → English Joyful is an instance of a tone shift (B3) | Claude |
| chunwang L6 | 家书 | presence_en | Perceived | Imagined | B | longed for, not received | C |
| yueyeyishedi L1 | 人 → A wanderer | tone_en | (A marked it as Added, Anxious) | Lonely | Anxious | the subject of this line is the drums that portend war | Claude |
| yueyeyishedi L2 | 雁声 | tone_en | Lonely | · | B | a wildgoose is only one goose, not a lone wildgoose | C |
| yueyeyishedi L3 | 露 | tone_en | · | Desolate | A (empty) | cold is a sensory experience, not the feeling of desolation | C |
| yueyeyishedi L7 | 书 | tone_en | Nostalgic | Anxious | B | as in the Chinese | C |
| yueyeyishedi L7 | 书 | presence_en | Remembered | Perceived | **Imagined** | C's reason is "if expresses a hypothesis"; a hypothesis is Imagined, not Perceived | C (corrected) |

### 4.5 Renderings (S7)

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| chunwang L5 | 烽火 → war-fires | outcome, symbolism_explained | Retained, expl = false | Explicated, expl = true | A | the symbolic meaning of war is kept | C |
| chunwang L6 | 家书 → message | outcome | Retained | Generalized | B | message means news in general, not necessarily a written letter | C |
| chunwang L6 | 家书 | symbolism_lost / explained | false / false | · / · | false / false | once the symbolism is ConventionalSymbol they must be filled; worth a ton of gold keeps the longing | Claude |
| yueyeyishedi L1 | 戍鼓 → drums portending battle | outcome | Retained | Explicated | **B** | C's reason, "portending battle further explains the relation between the drums and military activity", is exactly the definition of Explicated in 7.1 (originally A chosen) | C (corrected) |
| yueyeyishedi L1 | 人 → A wanderer | outcome | Omitted, wanderer marked Added | Specified | B | a wanderer is a kind of person; the translation makes the broad figure specific; A's Added cancelled | C |
| yueyeyishedi L2 | 雁声 | symbolism_lost | false | true | B | from the aligned English line alone, the associations of letters and scattered brothers cannot be read | C |
| yueyeyishedi L5 | 弟 → my brothers | outcome | Generalized | Retained | A | 弟 means younger brother specifically; brothers loses the age relation | C |
| xiangsi L1 | 南国 → your southland | outcome | Explicated | Retained | A | your has no counterpart in L1 of the original | C |
| xiangsi L1 | 红豆 → red berries | outcome | Generalized | Substituted | B | no clear hypernym relation | C |
| denggao L8 | 浊酒杯 → target | target | whole line: a thick dust in my wine | wine, Substituted | B | 杯 → wine is a container replaced by its content | Claude |

### 4.6 Image attributes (`images.csv`)

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| – | 台 | referent_category | Artifact | Social | B | a building or place that people climb | C |
| – | 杯 | symbolism | ConventionalSymbol | NoSymbolism | B | the symbolism comes from the wine, not from the container | C |
| – | 家书 | symbolism | ConventionalSymbol, Nostalgic | NoSymbolism | A | uses by several poets, among them 张籍, 杜甫, 袁凯 | C |
| – | 白头 | conventional_connotation | Grieving | · | A | carries grief over ageing, failure and passing time | C |
| – | 木 | wikidata | Q287 | · | Q10884 | Q287 is "wood"; tree is Q10884; the other QIDs are A's and still need checking | Claude |

### 4.7 Added images

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao L8 | a thick dust | Added | not annotated | Added, BL | B | a noun that can be pictured alone (7.2); handled as waterfall | Claude |
| denggao L3 | spray of a waterfall | Added | not annotated | Added | B | the original has only 落木; the translation adds the waterfall | C |
| yueyeyishedi L3 | frost | Added | not annotated | Added | A (not Added) | it explains the state of the existing image, the dew; not a new image | C |

### 4.8 Line level (S8)

| Location | Image | Field | A | B | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| denggao L5 | – | has_emotional_turn | none | true | B | the first four lines describe the scene; from line 5 the grief of autumn and wandering is stated directly | C |
| denggao L6 | – | connection_mode | · | Juxtaposed | B | with 多病 kept, the two images are juxtaposed | C |
| denggao L6 | – | juxtaposition_broken / added_connective | · | true / with | **true / with** | with 多病 kept, woe is its English realization, so with links two annotated images. C's original decision was false / empty, on the grounds that woe is not an image, which contradicts keeping 多病 | C (corrected) |
| yueyeyishedi L6 | – | has_emotional_turn | none | true | A | L5 and L6 deepen the feeling; no new turn | C |
| chunwang L3 | – | turn_lost | false | true | A | the simile of petals and tears is enough for the reader to feel the turn from scene to grief | C |
| chunwang L1 | – | added_connective | Though | though | though | lower case | Claude |

## 5. Final values written to the CSV files

Group 1 after the merge: 40 Chinese image realizations and 2 Added images. BL = BORDERLINE; presence is Perceived unless stated; lost / explained are filled only for symbolic images.

### denggao

| Line | Image (surface) | Chinese modality / tone | Rendering → English | English tone |
|---|---|---|---|---|
| L1 | 风 (风急) | Tactile / Desolate | Specified → sharp gale | Desolate |
| L1 | 天 (天高) | Visual / Lofty | Retained → wide sky | Lofty |
| L1 | 猿 (猿啸) | Auditory / Grieving | Retained → apes whimpering; lost / expl = false | Grieving |
| L2 | 渚 | Visual / Desolate | Substituted → clear lake | · |
| L2 | 沙 | Visual / Desolate | Retained → white sand | · |
| L2 | 鸟 | Visual / · | Retained → Birds | · |
| L3 | 落木 | Visual / Desolate | Retained → Leaves; lost / expl = false | · |
| L3 | — | — | Added → spray of a waterfall (BL, vehicle of a metaphor) | · |
| L4 | 长江 | Visual / Lofty | Generalized → long river; lost / expl = false | Lofty |
| L5 | 客 (BL) | · / Lonely | Generalized → I (have come three thousand miles away) | Grieving |
| L6 | 多病 (BL) | Bodily / Grieving | Substituted → woe | Grieving |
| L6 | 台 | Visual / Lonely | Generalized → this height | Lonely |
| L7 | 鬓 (霜鬓) | Visual / Grieving | Explicated → bitter frost on my temples | Grieving |
| L8 | 杯 (浊酒杯) | Visual / Grieving | Substituted → wine | Grieving |
| L8 | — | — | Added → thick dust (BL, vehicle of a metaphor) | Grieving |

Line level: L1 Juxtaposed, jb = true, in; from · L2 Juxtaposed, jb = true, over · L5 turn, turn_lost = false · L6 Juxtaposed, jb = true, with

### chunwang

| Line | Image | Chinese modality / tone | Rendering → English | English tone |
|---|---|---|---|---|
| L1 | 国 (BL) | · / Desolate | Retained → country | Desolate |
| L1 | 山 | Visual / Desolate | Retained → hills | · |
| L1 | 河 | Visual / Desolate | Retained → rivers | · |
| L2 | 城 | Visual / Desolate | Omitted | — |
| L2 | 草 | Visual / Desolate | Retained → grasses | Joyful |
| L2 | 木 | Visual / Desolate | Retained → trees | Joyful |
| L3 | 花 | Visual / Grieving | Substituted → petals | Grieving |
| L3 | 泪 | Visual / Grieving | Retained → tears (becomes the vehicle of a simile) | Grieving |
| L4 | 鸟 | Auditory / Grieving | Explicated → lonely birds | Grieving |
| L5 | 烽火 | Visual / Anxious | Retained → war-fires; lost / expl = false | Anxious |
| L6 | 家书 | · / Nostalgic, Imagined | Generalized → message from home; lost / expl = false | Nostalgic, Imagined |
| L7 | 白头 | Visual / Grieving | Explicated → my white hair; lost / expl = false | Grieving |
| L8 | 簪 | Visual / Grieving | Retained → hairpins | Grieving |

Line level: L1 Juxtaposed, jb = true, though · L2 Juxtaposed, jb = false · L3 Connected, turn, turn_lost = false

### yueyeyishedi

| Line | Image | Chinese modality / tone | Rendering → English | English tone |
|---|---|---|---|---|
| L1 | 戍鼓 | Auditory / Anxious | Explicated → drums portending battle | Anxious |
| L1 | 人 (BL, not present) | Visual / Desolate | Specified → wanderer | Anxious |
| L2 | 雁声 | Auditory / Lonely | Retained → call … from a wildgoose; lost = true, expl = false | · |
| L3 | 露 | Visual / Desolate | Retained → dews | · |
| L4 | 月 | Visual / Nostalgic | Retained → moonlight; lost / expl = false | Nostalgic |
| L4 | 故乡 (BL) | · / Nostalgic, Remembered | Retained → home | Nostalgic |
| L5 | 弟 (BL) | · / Grieving, Remembered | Generalized → my brothers | Grieving |
| L6 | 家 (BL) | · / Grieving, Remembered | Omitted | — |
| L7 | 书 (BL) | · / Anxious | Retained → missives | Anxious, Imagined |

Line level: L1 Connected · L4 Connected, turn, turn_lost = false

### xiangsi

| Line | Image | Chinese modality / tone | Rendering → English | English tone |
|---|---|---|---|---|
| L1 | 红豆 | Visual / ·, Imagined | Substituted → red berries; lost = true, expl = false | · |
| L1 | 南国 (BL) | · / ·, Imagined | Explicated → your southland | · |
| L2 | 枝 | Visual / ·, Imagined | Retained → branches | · |
| L3 | 君 (BL) | · / ·, Imagined | Retained → your (in English L2) | · |
| L4 | 红豆 (此物, BL) | Visual / ·, Imagined | Substituted → a symbol; lost = false, expl = true | · |

Line level: L1 Connected · L4 turn, turn_lost = false

In xiangsi, your is counted both as the added word of 南国 and as the English counterpart of 君; the `note` must state the two uses of the same word.

### Changes to `images.csv`

| Image | Field | Final value |
|---|---|---|
| 台 | referent_category | Social |
| 杯 | symbolism | NoSymbolism |
| 家书 | symbolism / connotation | ConventionalSymbol / Nostalgic |
| 白头 | connotation | Grieving |
| 木 | wikidata | Q10884 |
| 兵 | whole row | deleted |

## 6. Open questions for the group meeting

In this group the following 7 questions could only be decided case by case; codebook v0.3 gives no clear rule. They need to be settled before v1 is frozen.

| # | Question | Cases in this group | Related decision |
|---|---|---|---|
| 1 | Can a pronoun-like word be a realization of an image (the surface does not contain the head word)? | xiangsi L4 此物 → 红豆; in C's main annotation 君 → 蝉, 一树 → 柳 | section 2, surface rule |
| 2 | The tone list lacks "longing for a loved one or a relative" | xiangsi 红豆, 此物 (raised by both A and B); xiariannantingxinda 故人 | tone list |
| 3 | When is the vehicle of a metaphor in the English Added? | waterfall and thick dust are Added; frost comes from the state of an existing image (dew) and is not | 7.2, question 4 |
| 4 | Is an explanatory compound Retained or Explicated? | 烽火 → war-fires adjudicated Retained, 戍鼓 → drums portending battle adjudicated Explicated; both add the sense of war and need one rule | open decision 3 |
| 5 | Does the symbolism belong to the wine or to the cup? | with 杯 as label of 浊酒杯, the conventional symbolism of wine has nowhere to go | section 4.1, label rule |
| 6 | presence in hypothetical or conditional contexts | yueyeyishedi L7 书: Chinese adjudicated Perceived, the English if-clause Imagined | definition of presence |
| 7 | Limit between deepening and turning of the feeling | yueyeyishedi L5–L6: B sees L6 turning from homesickness to fear for their lives; adjudicated as deepening, not a turn | section 8 |

Two more points for reference: symbolism_explained was filled by both annotators for only 8 items, so the kappa of 0.00 says nothing; to be counted again after the main annotation. A's English tone mostly copies the Chinese; this is a problem of applying the rules, not a disagreement about them.

## 7. Follow-up actions

Before writing into the CSV files, the following 7 items had to be done; then run `python3 data/check_data.py` to confirm 0 errors.

- [ ] A's `has_emotional_turn` has `false` on lines without a turn: clear them all (v0.3 section 8: write `true` only on the turn line)
- [ ] Make A's rendering_id follow `<poem>_r_L<n>_<image_id>` (for example chunwang_r_L1_guo)
- [ ] Change `annotation_method` to HumanVerified on every row
- [ ] Delete the realization, rendering and images row of bing_troops (yueyeyishedi L8 兵)
- [ ] Delete A's Added row youzi (A wanderer) and use B's rendering 人 → wanderer
- [ ] Delete B's Added row frost (yueyeyishedi L3)
- [ ] Check the other Wikidata QIDs filled by A

The AI assistance in this group is stated in section 1 (rule j): the items whose Basis is Claude or C (corrected) were proposed by Claude and checked by C.

## 8. Later changes after adjudication (added 10 Dec 2026)

Not part of the original record. Changes made to the final data after this adjudication, taken from the review of the final version (`extraction/final-review.md` in the working repository https://github.com/YixuanQu/KRKE, section 3) and from `CHANGELOG.md`. The decisions above are left as they were.

| Location | Field | Record | Final data | Why |
|---|---|---|---|---|
| denggao L1 猿 | English surface | apes whimpering | apes are whimpering | a surface form must be continuous text of the line |
| xiangsi L1–L4 红豆, 南国, 枝, 君, 此物 | presence_en | Perceived (section 5 does not state presence_en) | Imagined | not adjudicated; A and B agreed on this value, which was kept |
| yueyeyishedi L4 故乡, L5 弟 | presence_en | Perceived (as above) | Remembered | as above |
| 客 | symbolism | not decided in the record | ConventionalSymbol | A's decision in the review of the final version |
| QIDs of A | wikidata | to be checked | every QID in the final data checked against Wikidata; all correct (木 already corrected in 4.6) | checked by B in December 2026 |
