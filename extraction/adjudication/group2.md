# Adjudication record, group 2

| | |
|---|---|
| Poems | shanjuqiuming 山居秋暝, niaomingjian 鸟鸣涧, zhulikuan 竹里馆, chunxiao 春晓, jiangxue 江雪, huanghelousong 黄鹤楼送孟浩然之广陵 (6 poems) |
| Annotators | B (`extraction/annotations/main/annotator-B`), C (`extraction/annotations/main/annotator-C`) |
| Adjudicator | A |
| Basis | group 2 part of `extraction/adjudication/differences.md`, and A's adjudication opinions |
| Workflow | LLM draft → B and C check separately → A adjudicates → written into the CSV files, `annotation_method` = HumanVerified |

About this version: English translation of the original Chinese record (`group2-adjudication.docx`, undated). Only the language and the layout were changed, to match the records of groups 1 and 3; every decision, value and reason is as in the original. Section 8 was added afterwards and is marked as such. Poems are named by their ID in `data/poems.csv`. The three annotators used different image_ids, so the tables align images by line and by overlapping text.

Legend: `·` = empty cell; `–` = not given in the original record.

Basis column (the principle in section 2 that decided the item): **explicit** = value explicitly specified (原文：用户明确); **one empty: B** / **one empty: C** = one side was empty, the value of the other side was taken; **opinion** = both had values, A's opinion on the item was followed (按意见); **flag kept** = BORDERLINE kept because one side marked it; **symbolism rule** = the symbolism principle.

## 1. Overview

Not given as a separate section in the original record. Scope and basis as in the table above.

AI assistance statement: not recorded in the original.

## 2. Adjudication principles

- A value explicitly specified takes priority (marked "explicit").
- One side empty, the other with a value: the side with the value is taken (marked "one empty: B" or "one empty: C").
- Both sides with different values: A's opinion on the item is followed (marked "opinion").
- Symbolism: where either side judged ConventionalSymbol, the image is ConventionalSymbol; where neither judged it, NoSymbolism.
- BORDERLINE: kept if either side marked it.

## 3. Agreement and tendencies

Not computed in the original record. The agreement of all groups, computed in the same way, is in `extraction/agreement-results.md`.

## 4. Decisions

### 4.1 Image segmentation

| Location | Image | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L8 | 王孙 | image | – | – | not an image | a form of address and an allusion word. B deletes the image and its rendering; C deletes the Added row Prince of Friends | – |
| niaomingjian L4 | 鸣 | image | – | – | an image, but not the same as 山鸟 | C's value taken. B adds the image, realization and rendering of 鸣; do not merge it into 山鸟 | – |
| zhulikuan L1 | 独坐 | image | – | – | not an image | B's value taken. C deletes it | – |
| zhulikuan L2 | 长啸 | image | – | – | an image | C's value taken. B adds it (Auditory, BORDERLINE) | – |
| chunxiao L3 | 风 | image | – | – | not an image | 风雨声 is the image. C deletes the three rows 风, 雨, 声 and makes one row 风雨声 | – |
| jiangxue L4 | 寒江 | image | – | – | an image | C's value taken. B adds 寒江; 雪 is a separate image (B's 寒江雪 becomes 雪) | – |

### 4.2 Labels and surface forms

| Location | Image | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| zhulikuan L1 | 幽篁 | label | 篁 | 竹 | 竹 (C) | same concept, same ID as the example 竹 zhu_bamboo in the guidelines | – |
| chunxiao L3 | 风雨声 | label | 风雨声 | 雨 | 风雨声 (or 风声雨声) | the user gave two spellings. Suggested: label 风雨声, image_id fengyusheng; please confirm | – |
| jiangxue L2 | 人踪 | label | 人迹 | 人踪 | 人踪 | the label matches the surface form | – |
| jiangxue L3 | 蓑笠翁 | label | 翁 | 渔翁 | 翁 (B) | the label takes the head word in the text | – |
| huanghelousong L3 | 碧空 | label | 天 | 空 | 天 (B) | same concept, same ID, as 天 in denggao | – |
| zhulikuan L2 | 琴 / 弹琴 | label, surface | 琴 | 琴 | label 琴 | difference in surface form (琴 against 弹琴): the user decided only the label; the surface form follows the label as 琴 | – |
| chunxiao L1 | 眠 / 春眠 | label, surface | 眠 | 眠 | — | no disagreement on the label; the surface form keeps C's 春眠 | – |

### 4.3 Chinese realizations: modality, tone, presence, BORDERLINE

| Location | Image (B / C) | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L1 | 新雨 | modality_zh | Visual | · | Visual | – | one empty: B |
| shanjuqiuming L1 | 新雨 | tone_zh | Serene | · | Serene | – | one empty: B |
| shanjuqiuming L4 | 石 | tone_zh | Serene | · | Serene | – | one empty: B |
| shanjuqiuming L6 | 渔舟 | tone_zh | Joyful | Serene | Serene | – | explicit |
| shanjuqiuming L6 | 莲 | tone_zh | Joyful | Serene | Serene | – | explicit |
| shanjuqiuming L7 | 春芳 | modality_zh | Visual | · | Visual | – | one empty: B |
| shanjuqiuming L7 | 春芳 | tone_zh | Serene | · | Serene | – | one empty: B |
| shanjuqiuming L7 | 春芳 | presence_zh | Perceived | Imagined | Imagined | – | explicit |
| shanjuqiuming L7 | 春芳 | borderline_zh | · | yes | yes | – | flag kept |
| niaomingjian L1 | 人 | modality_zh | · | Visual | Visual | – | one empty: C |
| niaomingjian L1 | 人 | borderline_zh | · | yes | yes | – | flag kept |
| niaomingjian L4 | 春涧 | modality_zh | Auditory | Visual | Visual | – | opinion |
| chunxiao L4 | 花 | tone_zh | Grieving | Puzzled | Grieving | – | opinion |
| jiangxue L1 | 鸟 | modality_zh | Visual | · | Visual | – | one empty: B |
| jiangxue L2 | 人踪 | modality_zh | Visual | · | Visual | – | one empty: B |
| jiangxue L4 | 寒江雪 / 雪 | borderline_zh | yes | · | yes | – | flag kept |
| huanghelousong L1 | 黄鹤楼 | tone_zh | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L1 | 黄鹤楼 | borderline_zh | yes | · | yes | – | flag kept |
| huanghelousong L1 | 故人 | tone_zh | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L2 | 烟花 | borderline_zh | · | yes | yes | – | flag kept |
| huanghelousong L2 | 扬州 | tone_zh | Joyful | · | Joyful | – | one empty: B |
| huanghelousong L2 | 扬州 | presence_zh | Imagined | Perceived | Imagined | – | explicit |
| huanghelousong L3 | 孤帆远影 | tone_zh | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L3 | 孤帆远影 | borderline_zh | yes | · | yes | – | flag kept |
| huanghelousong L3 | 碧空 | tone_zh | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L4 | 天际 | tone_zh | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L4 | 天际 | borderline_zh | · | yes | yes | – | flag kept |
| huanghelousong L4 | 长江 | tone_zh | · | Grieving | Grieving | – | one empty: C |

### 4.4 English realizations: modality, tone, presence

| Location | Image (B / C) | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L1 | 新雨 | modality_en | Visual | · | Visual | – | one empty: B |
| shanjuqiuming L4 | 石 | tone_en | Serene | · | Serene | – | one empty: B |
| shanjuqiuming L5 | 浣女 | tone_en | Serene | · | Serene | – | one empty: B |
| shanjuqiuming L6 | 渔舟 | tone_en | · | Serene | Serene | – | explicit |
| shanjuqiuming L6 | 莲 | tone_en | · | Serene | Serene | – | explicit |
| shanjuqiuming L7 | 春芳 | tone_en | Serene | · | deleted | 春芳 is Omitted, so there is no English image | – |
| shanjuqiuming L7 | 春芳 | presence_en | Perceived | · | deleted | 春芳 is Omitted, so there is no English image | – |
| niaomingjian L1 | 人 | modality_en | · | Visual | Visual | – | one empty: C |
| niaomingjian L3 | 山鸟 | tone_en | · | Serene | Serene | – | one empty: C |
| niaomingjian L3 | 月 | tone_en | · | Serene | Serene | – | one empty: C |
| niaomingjian L4 | 春涧 | modality_en | Auditory | Visual | Visual | – | explicit |
| niaomingjian L4 | 春涧 | tone_en | · | Serene | Serene | – | one empty: C |
| zhulikuan L3 | 人 | tone_en | · | Serene | Serene | – | one empty: C |
| chunxiao L1 | 眠 / 春眠 | modality_en | · | Bodily | Bodily | – | one empty: C |
| chunxiao L1 | 眠 / 春眠 | tone_en | · | Joyful | Joyful | – | one empty: C |
| chunxiao L1 | 眠 / 春眠 | presence_en | · | Perceived | Perceived | – | one empty: C |
| chunxiao L4 | 花 | tone_en | Grieving | Puzzled | Puzzled | – | explicit |
| jiangxue L1 | 鸟 | modality_en | Visual | · | Visual | – | one empty: B |
| jiangxue L2 | 人踪 | modality_en | Visual | · | Visual | – | one empty: B |
| jiangxue L3 | 蓑笠翁 | tone_en | · | Lonely | Lonely | – | one empty: C |
| jiangxue L3 | 孤舟 | tone_en | · | Lonely | Lonely | – | one empty: C |
| huanghelousong L1 | 黄鹤楼 | tone_en | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L1 | 故人 | tone_en | Lonely | Grieving | Lonely | – | explicit |
| huanghelousong L2 | 扬州 | presence_en | Imagined | Perceived | Imagined | – | explicit |
| huanghelousong L3 | 孤帆远影 | tone_en | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L3 | 碧空 | tone_en | · | Grieving | Grieving | – | one empty: C |
| huanghelousong L4 | 天际 | tone_en | Lofty | Grieving | Lonely | – | explicit |
| huanghelousong L4 | 长江 | tone_en | Lofty | Grieving | Grieving | – | explicit |

Note (original): once 春芳 is Omitted, the tone_en and presence_en that B filled for the English springtime are deleted as well; 故人 (tone_en), 天际 and 长江 (tone_en) were specified line by line by the user.

### 4.5 Renderings: outcome and symbolism flags

| Location | Image (B / C) | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L3 | 松 | symbolism_lost | false | · | false | – | one empty: B |
| shanjuqiuming L4 | 石 | outcome | Retained | Explicated | Retained | the English crystal corresponds to 清 of 清泉 in the source; the source line has a counterpart, so nothing is added → Retained | opinion |
| shanjuqiuming L5 | 竹喧 | symbolism_lost | false | · | false | – | one empty: B |
| shanjuqiuming L6 | 莲 | outcome | Substituted | Specified | Substituted | lotus-leaves is a part, not a kind → Substituted, as 花 → petals | opinion |
| shanjuqiuming L6 | 莲 | symbolism_explained | · | false | false | – | one empty: C |
| shanjuqiuming L7 | 春芳 | outcome | Substituted | Omitted | Omitted | the English springtime is a time word, and time words are not images → Omitted; modality and tone keep B's Visual, Serene by "one side empty"; presence Imagined as specified by the user | opinion |
| niaomingjian L3 | 月 | symbolism_lost | false | · | false | – | one empty: B |
| zhulikuan L1 | 幽篁 | symbolism_explained | · | false | false | – | one empty: C |
| zhulikuan L2 | 琴 / 弹琴 | symbolism_lost | true | · | true | the scholar's qin cannot be recovered in the English | one empty: B |
| zhulikuan L4 | 明月 | symbolism_lost | false | · | false | – | one empty: B |
| chunxiao L1 | 眠 / 春眠 | outcome | Omitted | Substituted | Substituted | the English awake takes the same place; the state is replaced → Substituted (about a 50% judgement; handled so) | opinion |
| jiangxue L2 | 人踪 | outcome | Retained | Specified | Specified | footprint is a kind of 人迹 → Specified | opinion |
| jiangxue L3 | 蓑笠翁 | symbolism_lost | true | · | true | the image of the recluse cannot be recovered in the English | one empty: B |
| jiangxue L3 | 蓑笠翁 | symbolism_explained | false | · | false | – | one empty: B |
| jiangxue L3 | 孤舟 | outcome | Retained | Explicated | Retained | little replaces 孤; it is not an added modifier → Retained; note "modifier changed: 孤→little" | opinion |
| huanghelousong L4 | 长江 | symbolism_lost | false | · | false | – | one empty: B |
| huanghelousong L4 | 长江 | symbolism_explained | false | · | false | – | one empty: B |

The reasons in this table come from the "summary of reasons" under the original table.

### 4.6 Image attributes (`images.csv`)

By the principle: where either side judged ConventionalSymbol, ConventionalSymbol is taken; the other empty cells get NoSymbolism. The Reason column gives the follow-up action of the original.

| Location | Image | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L2 | 天气 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| shanjuqiuming L6 | 渔舟 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| shanjuqiuming L6 | 莲 | symbolism | NoSymbolism | ConventionalSymbol | ConventionalSymbol | B changes it; SYMBOL: purity (洁净); conventional_connotation left empty; symbolism_lost to be filled | symbolism rule |
| shanjuqiuming L7 | 春芳 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| niaomingjian L1 | 桂花 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| zhulikuan L1 | 幽篁 (竹) | symbolism | NoSymbolism | ConventionalSymbol | ConventionalSymbol | B changes it; SYMBOL: integrity (气节); symbolism_lost to be filled | symbolism rule |
| chunxiao L4 | 花 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| jiangxue L3 | 蓑笠翁 (翁) | symbolism | ConventionalSymbol | · | ConventionalSymbol | C fills it in; SYMBOL: recluse (隐者); lost = true | symbolism rule |
| jiangxue L3 | 孤舟 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| jiangxue L4 | 雪 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| huanghelousong L1 | 黄鹤楼 | symbolism | · | NoSymbolism | NoSymbolism | B fills it in; allusion_source takes B's (the legend: an immortal left riding a yellow crane) | symbolism rule |
| huanghelousong L2 | 烟花 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| huanghelousong L3 | 孤帆远影 | symbolism | NoSymbolism | · | NoSymbolism | C fills it in | symbolism rule |
| huanghelousong L4 | 长江 | symbolism | ConventionalSymbol | · | ConventionalSymbol | C fills it in; lost = false, explained = false | symbolism rule |

### 4.7 Added images

No separate section in the original record. The only Added image decided is C's Prince of Friends (shanjuqiuming L8), deleted together with 王孙 (section 4.1).

### 4.8 Line level (`lines.csv` and `line_renderings.csv`)

The Reason column gives the follow-up action of the original.

| Location | Image | Field | B | C | Decision | Reason | Basis |
|---|---|---|---|---|---|---|---|
| shanjuqiuming L5 | – | connection_mode | Juxtaposed | Connected | Juxtaposed (B) | C changes it and adds the line_renderings row | – |
| shanjuqiuming L6 | – | connection_mode | Juxtaposed | Connected | Juxtaposed (B) | C changes it and adds the line_renderings row | – |
| niaomingjian L4 | – | connection_mode | · | Connected | Connected (C) | B fills it in (鸣 and 春涧, linked by 中); no line_renderings row needed | – |
| zhulikuan L1 | – | connection_mode | · | Connected | empty | C deletes it (独坐 is not an image; only one image is left) | – |
| zhulikuan L2 | – | connection_mode | · | Connected | Juxtaposed | B and C both change it; new line_renderings row (琴 and 长啸; if the English joins them only with and, juxtaposition_broken = false) | – |
| chunxiao L3 | – | connection_mode | · | Connected | empty | C deletes it (风雨声 is a single image) | – |
| jiangxue L4 | – | connection_mode | · | Juxtaposed | Connected | B fills it in; C changes it to Connected and deletes C's present jiangxue_L4 line_renderings row (the line is neither Juxtaposed nor a turn) | – |
| huanghelousong L2 | – | connection_mode | Juxtaposed | Connected | Juxtaposed (B) | C changes it and adds the line_renderings row | – |
| huanghelousong L3 | – | connection_mode | Connected | Juxtaposed | Juxtaposed (C) | B changes it | – |
| huanghelousong L3 | – | has_emotional_turn | true | no | turn (B) | C changes it to true and adds turn_description | – |
| huanghelousong L3 | – | line_renderings | turn_lost = false | juxtaposition_broken = true; added_connective = becomes one with | merged into one row | juxtaposition_broken = true; added_connective = becomes one with; turn_lost = false | – |
| zhulikuan L3 | – | juxtaposition_broken | false | · | false | C fills it in | – |
| jiangxue L3 | – | juxtaposition_broken | false | · | false | C fills it in | – |

## 5. Final values written to the CSV files

Not listed in the original record. The final values are in `data/`.

## 6. Open questions for A to confirm

- The spelling of 风雨声: the user wrote "风雨声, or 风声雨声"; this record uses 风雨声.
- tone_en of huanghelousong L4: as specified line by line by the user, 天际 = Lonely, 长江 = Grieving; two different values in the same line; please confirm that this is intended.
- The mechanical rules give a few values that differ from earlier opinions: tone_zh of huanghelousong L1, L3, L4 (C's Grieving) is taken; modality and tone of 春芳 take B's values (Visual, Serene).
- The target of 蓑笠翁 is in English L4, while the aligned line is L3; the practice of both annotators is kept and stated in `note`.
- Substituted against Omitted for 眠 is about a 50% judgement.

## 7. Follow-up actions

**B:**

- Delete 王孙 (image, realization, rendering).
- Add the images, realizations and renderings of 鸣, 长啸 and 寒江 (C's rows can serve as a model); the former 寒江雪 becomes 雪.
- Change the symbolism of 莲 and 幽篁 to ConventionalSymbol and fill symbolism_lost (suggested: false).
- Change the cells as in sections 4.3–4.5; delete the English realization springtime of 春芳.
- Fill connection_mode of niaomingjian L4 and jiangxue L4; change huanghelousong L3 to Juxtaposed.
- Fill NoSymbolism for 黄鹤楼.

**C:**

- Delete 独坐; delete 风 and 声 and change 雨 to 风雨声 (label 风雨声); delete the Added row Prince of Friends.
- Fill symbolism_lost of 莲 and 幽篁.
- Fill NoSymbolism (天气, 渔舟, 春芳, 桂花, 花, 孤舟, 雪, 烟花, 孤帆远影), and the symbolism and symbolism_lost / explained of 蓑笠翁 and 长江.
- Change connection_mode: shanjuqiuming L5–L6 and huanghelousong L2 to Juxtaposed; zhulikuan L1 and chunxiao L3 empty; zhulikuan L2 Juxtaposed; jiangxue L4 Connected (and delete its line_renderings row).
- huanghelousong L3: change has_emotional_turn to true, add turn_description and the merged line_renderings row.
- Fill juxtaposition_broken = false for zhulikuan L3 and jiangxue L3.

## 8. Later changes after adjudication (added 10 Dec 2026)

Not part of the original record. Changes made to the final data after this adjudication, taken from the review of the final version (`extraction/final-review.md` in the working repository https://github.com/YixuanQu/KRKE, sections 3 and 4) and from `CHANGELOG.md`. The decisions above are left as they were.

| Location | Field | Record | Final data | Why |
|---|---|---|---|---|
| jiangxue L4 雪 | BORDERLINE | yes | no | B's flag was for the merged 寒江雪; after the split into 寒江 and 雪 it no longer applies |
| jiangxue L3 孤舟 | outcome | Retained | Generalized | decided in the review of the final version |
| jiangxue L4 | connection_mode | Connected | Juxtaposed, with a line_renderings row (juxtaposition_broken = false) | the subject of 钓 is in L3, not in this line, so by codebook section 8 the line is juxtaposed |
| huanghelousong L1 黄鹤楼, 故人 | tone_zh | Grieving | empty | the "one side empty" rule would have filled Grieving; left empty in the review. L3 and L4 keep Grieving; the English of L1 is unchanged |
| jiangxue L3 | line_renderings note | – | note rewritten to match the value | the old note contradicted the value |
| shanjuqiuming L6 莲, zhulikuan L1 幽篁 | symbolism_lost | to be filled | false | filled when the final version was merged (the image is kept) |
| niaomingjian, zhulikuan, jiangxue | has_emotional_turn | not adjudicated | `false` on every line | judged to have no turn; codebook change, see `CHANGELOG.md` (zhulikuan flagged as open to dispute) |
