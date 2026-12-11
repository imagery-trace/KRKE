# Annotations by each annotator

The tables each annotator produced before adjudication. They are kept so that the agreement between annotators and the effect of adjudication can be measured again (`extraction/evaluation.md`). The final data built from them, after adjudication, is in `data/`; the decisions are in `extraction/adjudication/`.

Every folder has the same CSV files as `data/` (images, realizations, renderings, lines, line_renderings, translation_lines, poems, translations), in the column layout used at the time: presence was then written at the start of `note` (`PRESENCE: ...`) and had no column of its own. In `translation_lines.csv` `short_quote` was reduced to the image phrases of each line (taken from the same folder's `realizations.csv`), so a line the annotator gave no English image has an empty quote.

## Main annotation (16 poems)

Each poem was annotated by two annotators; the third adjudicated.

| Folder | Annotator | Poems |
|---|---|---|
| `main/annotator-A/` | A | group 1 (denggao, chunwang, yueyeyishedi, xiangsi) and group 3 (chan, yeyujibei, yongliu, guohuaqinggong, qiuxi, zaofabaidicheng) |
| `main/annotator-B/` | B | group 1 and group 2 (shanjuqiuming, niaomingjian, zhulikuan, chunxiao, jiangxue, huanghelousong) |
| `main/annotator-C/` | C | group 2 and group 3; `case-notes/` holds C's note on each of her poems |

| Group | Annotators | Adjudicator | Record |
|---|---|---|---|
| 1 | A + B | C | `extraction/adjudication/group1.md` |
| 2 | B + C | A | `extraction/adjudication/group2.md` |
| 3 | A + C | B | `extraction/adjudication/group3.md` |

## Pilot (4 poems)

jingyesi, shangshanzaoxing, fengqiaoyebo, xiariannantingxinda.

| Folder | Annotator | Note |
|---|---|---|
| `pilot/annotator-B/` | B | codebook v0.2 |
| `pilot/annotator-C/` | C | codebook v0.2 |
| `pilot/claude-v0.3/` | Claude, merging the three annotators' independent pilot annotations (`LLMDrafted`) | codebook v0.3; how it was made is described in `extraction/evaluation.md`, section 3 |
