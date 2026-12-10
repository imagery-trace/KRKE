# Wikidata links of the images (`data/images.csv`)

Every image concept in `data/images.csv` is linked to a Wikidata item where one fits: 132 of 140 images. The column `wikidata_or_wordnet` holds the link and `wikidata_match` says how close it is; `data/csv_to_rdf.py` writes it as `skos:exactMatch`, `skos:closeMatch` or `skos:broadMatch`. 8 images have no link, for the reasons given in the table.

## How the links were found and checked

- Candidates were found by searching the Wikidata API with the Chinese and the English name of the image and reading the top hits.
- On 2026-12-10 every linked item was fetched again from the Wikidata API: all exist, none is a redirect or a disambiguation page. For each new or replaced item, the label, the description and the classes (`P31` instance of, `P279` subclass of) were read, and for places the administrative unit (`P131`).
- The candidates were proposed with an AI assistant (Claude) and checked one by one by Haopu Yin (annotator B), who decided every link and level. This is the second check that the earlier version of this file asked for.

## Rules

1. The link names the thing the image refers to (the referent), not its meaning in the poem. 月 links to the Moon, not to homesickness.
2. **exact** (`skos:exactMatch`): the item is the same concept. Only one image may mark a given item exact, because `skos:exactMatch` is transitive: two images exact to one item would become one concept (河 and 江 both link to *river*, so both are close). The validator enforces this.
3. **close** (`skos:closeMatch`): nearly the same concept, with a difference of scope or sense that the note states.
4. **broad** (`skos:broadMatch`): the item is a wider concept. Allowed only if the image is *a kind of* the item: 夜雨 is a kind of rain, so it may link to *rain*. A part is not a kind: a post-station wall is not a kind of post station, so 驿墙 has no link.
5. **Exception for plants**: when the image is the flower, seed or fruit of a plant and Wikidata has no item for that part, the image may link to the plant's item, marked close, with a note. If the part has its own item, that item is used (荔枝 links to the fruit, *litchi*).
6. Leave the link empty rather than guess. An empty link means no item fits by these rules.

## Changes on 2026-12-10

- 33 links added: 落木 (luomu), 客 (ke), 尘土 (chentu), 尘 (chen), 雁声 (yansheng), 南国 (nanguo), 浣女 (huannv), 春芳 (chunfang), 烟花 (yanhua), 鸣 (ming), 啸 (xiao), 风雨声 (fengyusheng), 响 (xiang_sound), 人踪 (renzong), 人迹 (renji), 翁 (weng), 故人 (guren), 呼吸 (huxi), 梗 (geng), 夜雨 (yeyu), 丝绦 (sitao), 春风 (chunfeng), 骑 (qi), 鸡声 (jisheng), 茅店 (maodian), 板桥 (banqiao), 槲叶 (huye), 山路 (shanlu), 回塘 (huitang), 钟声 (zhongsheng), 客船 (kechuan), 香 (xiang_fragrance), 征铎 (zhengduo).
- 6 links replaced, because the earlier item fitted less well (each note names the old item and says why): 鬓 (bin), 池 (chi), 妃子 (feizi), 荔枝 (lizhi), 江陵 (jiangling), 凫 (fu).
- `wikidata_match` added for every link. Before, every link was written as `skos:closeMatch`.
- 轩 (xuan): `label_en` changed from "veranda or window" to "window" and linked to Q35473 (window), close. The pilot tables of annotators B and C both give "window", the image occurs once (开轩卧闲敞, 孟浩然《夏日南亭怀辛大》), and the English text has "my window". The earlier label came from the LLM draft (claude-v0.3).

Levels: exact 67, close 46, broad 19, no link 8.

## All images

In the order of `data/images.csv`.

| image_id | 中文 | label_en | Wikidata | Wikidata label | match | note |
|---|---|---|---|---|---|---|
| feng_wind | 风 | wind | [Q8094](https://www.wikidata.org/entity/Q8094) | wind | exact | wind |
| tian | 天 | sky | [Q527](https://www.wikidata.org/entity/Q527) | sky | exact | sky |
| yuan | 猿 | ape | [Q185939](https://www.wikidata.org/entity/Q185939) | gibbon | broad | gibbon family; 猿 covers gibbons and other apes |
| zhu_islet | 渚 | islet | [Q207524](https://www.wikidata.org/entity/Q207524) | islet | close | islet; 渚 is a small island or sandbank |
| sha | 沙 | sand | [Q34679](https://www.wikidata.org/entity/Q34679) | sand | exact | sand |
| niao | 鸟 | bird | [Q5113](https://www.wikidata.org/entity/Q5113) | bird | exact | bird |
| luomu | 落木 | falling leaves | [Q33971](https://www.wikidata.org/entity/Q33971) | leaf | broad | leaf; 落木 are falling leaves. Q3043211 (defoliation) was not used: it is leaf loss under unfavourable conditions |
| pubu | 瀑布 | waterfall | [Q34038](https://www.wikidata.org/entity/Q34038) | waterfall | exact | waterfall |
| changjiang | 长江 | Yangtze River | [Q5413](https://www.wikidata.org/entity/Q5413) | Yangtze River | exact | Yangtze River |
| ke | 客 | traveler | [Q12356615](https://www.wikidata.org/entity/Q12356615) | traveler | close | traveler; 客 is one living away from home |
| bing_illness | 病 | illness | [Q814207](https://www.wikidata.org/entity/Q814207) | illness | exact | illness |
| tai | 台 | terrace | [Q641406](https://www.wikidata.org/entity/Q641406) | terrace | close | terrace; 台 here is a raised terrace on a height |
| bin | 鬓 | temples (hair) | [Q28472](https://www.wikidata.org/entity/Q28472) | hair | broad | hair; 鬓 is the hair at the temples. Replaces Q890356 (sideburns, facial hair), which named a different thing |
| bei | 杯 | cup | [Q81727](https://www.wikidata.org/entity/Q81727) | cup | exact | cup |
| chentu | 尘土 | dust | [Q165632](https://www.wikidata.org/entity/Q165632) | dust | close | dust; also linked from 尘 (chen), so not exactMatch (see he) |
| guo | 国 | country | [Q6256](https://www.wikidata.org/entity/Q6256) | country | close | country; 国 in 春望 is the state and its capital |
| shan | 山 | mountain | [Q8502](https://www.wikidata.org/entity/Q8502) | mountain | exact | mountain |
| he | 河 | river | [Q4022](https://www.wikidata.org/entity/Q4022) | river | close | river; also linked from 江 (jiang), so not exactMatch, which is transitive and would make 河 and 江 one concept |
| cheng | 城 | city | [Q515](https://www.wikidata.org/entity/Q515) | city | exact | city |
| cao | 草 | grass | [Q643352](https://www.wikidata.org/entity/Q643352) | grass | exact | grass |
| mu | 木 | tree | [Q10884](https://www.wikidata.org/entity/Q10884) | tree | close | tree; 木 in 草木 is trees and woods |
| hua | 花 | flower | [Q506](https://www.wikidata.org/entity/Q506) | flower | exact | flower |
| lei | 泪 | tears | [Q76469](https://www.wikidata.org/entity/Q76469) | tear | exact | tear |
| fenghuo | 烽火 | beacon fire | [Q702472](https://www.wikidata.org/entity/Q702472) | beacon | exact | beacon, ancient warning system |
| jiashu | 家书 | letter from home | [Q133492](https://www.wikidata.org/entity/Q133492) | letter | close | letter; 家书 is a letter from home |
| baitou | 白头 | white hair | [Q6933946](https://www.wikidata.org/entity/Q6933946) | white hair | exact | white hair |
| zan | 簪 | hairpin | [Q1566584](https://www.wikidata.org/entity/Q1566584) | hairpin | exact | hairpin |
| shugu | 戍鼓 | garrison drum | [Q11404](https://www.wikidata.org/entity/Q11404) | drum | broad | drum; 戍鼓 is a garrison drum |
| ren | 人 | person | [Q5](https://www.wikidata.org/entity/Q5) | human | exact | human |
| yansheng | 雁声 | call of the wild goose | [Q1126556](https://www.wikidata.org/entity/Q1126556) | bird vocalization | broad | bird vocalization; 雁声 is the call of the wild goose |
| lu | 露 | dew | [Q41097](https://www.wikidata.org/entity/Q41097) | dew | exact | dew |
| yue | 月 | moon | [Q405](https://www.wikidata.org/entity/Q405) | Moon | exact | the Moon |
| guxiang | 故乡 | home | [Q20666188](https://www.wikidata.org/entity/Q20666188) | hometown | exact | hometown |
| di | 弟 | younger brother | [Q10291472](https://www.wikidata.org/entity/Q10291472) | younger brother | exact | younger brother |
| jia | 家 | home (family) | [Q7743](https://www.wikidata.org/entity/Q7743) | home | close | home; 家 in 月夜忆舍弟 is the family home |
| shu_letter | 书 | letter | [Q133492](https://www.wikidata.org/entity/Q133492) | letter | exact | letter |
| hongdou | 红豆 | red bean (love pea) | [Q190887](https://www.wikidata.org/entity/Q190887) | Abrus precatorius | close | plant item for its seed (exception for plants); which plant the 红豆 of 相思 is remains debated (Abrus precatorius or Adenanthera pavonina) |
| nanguo | 南国 | the south | [Q1038564](https://www.wikidata.org/entity/Q1038564) | South China | close | South China; 南国 is the south |
| zhi | 枝 | branch | [Q2923673](https://www.wikidata.org/entity/Q2923673) | branch | exact | branch |
| jun_addressee | 君 | you (respectful address) | – | – | none | a form of address (you); no concept to link |
| yu | 雨 | rain | [Q7925](https://www.wikidata.org/entity/Q7925) | rain | exact | rain |
| tianqi | 天气 | weather | [Q11663](https://www.wikidata.org/entity/Q11663) | weather | exact | weather |
| song | 松 | pine | [Q12024](https://www.wikidata.org/entity/Q12024) | Pinus | exact | pine (genus Pinus) |
| quan | 泉 | spring | [Q1881858](https://www.wikidata.org/entity/Q1881858) | spring water | close | spring water |
| shi | 石 | stone | [Q22731](https://www.wikidata.org/entity/Q22731) | stone | close | stone |
| zhu_bamboo | 竹 | bamboo | [Q670887](https://www.wikidata.org/entity/Q670887) | Bambusoideae | exact | bamboo (subfamily Bambusoideae) |
| huannv | 浣女 | washerwoman | [Q16624872](https://www.wikidata.org/entity/Q16624872) | washerwoman | close | washerwoman; 浣女 are women washing clothes at the stream |
| lian | 莲 | lotus | [Q16528](https://www.wikidata.org/entity/Q16528) | Nelumbo nucifera | exact | lotus (Nelumbo nucifera) |
| yuzhou | 渔舟 | fishing boat | [Q1420024](https://www.wikidata.org/entity/Q1420024) | fishing vessel | close | fishing vessel |
| chunfang | 春芳 | spring blossoms | [Q506](https://www.wikidata.org/entity/Q506) | flower | broad | flower; 春芳 are spring blossoms |
| guihua | 桂花 | osmanthus blossoms | [Q1209922](https://www.wikidata.org/entity/Q1209922) | Osmanthus fragrans | close | plant item for its flowers (exception for plants): Wikidata has no item for the osmanthus flower |
| ming | 鸣 | call | [Q1126556](https://www.wikidata.org/entity/Q1126556) | bird vocalization | close | bird vocalization; 鸣 is the call of the mountain birds |
| jian | 涧 | mountain stream | [Q47521](https://www.wikidata.org/entity/Q47521) | stream | close | stream; 涧 is a mountain stream |
| qin | 琴 | qin | [Q723720](https://www.wikidata.org/entity/Q723720) | guqin | exact | guqin |
| xiao | 啸 | whistling | [Q864184](https://www.wikidata.org/entity/Q864184) | whistling | close | whistling; 啸 is the classical art of drawn-out whistling |
| lin | 林 | forest | [Q4421](https://www.wikidata.org/entity/Q4421) | forest | exact | forest |
| mian | 眠 | sleep | [Q35831](https://www.wikidata.org/entity/Q35831) | sleep | exact | sleep |
| fengyusheng | 风雨声 | sound of wind and rain | [Q11461](https://www.wikidata.org/entity/Q11461) | sound | broad | sound; 风雨声 is the sound of wind and rain (as for 声) |
| jing | 径 | path | [Q3352369](https://www.wikidata.org/entity/Q3352369) | footpath | close | footpath |
| renzong | 人踪 | human traces | [Q2562511](https://www.wikidata.org/entity/Q2562511) | footprint | close | footprint; 人踪 are human tracks |
| zhou | 舟 | boat | [Q35872](https://www.wikidata.org/entity/Q35872) | boat | exact | boat |
| weng | 翁 | old man | [Q2191986](https://www.wikidata.org/entity/Q2191986) | elderly people | broad | elderly people; 翁 is an old man |
| jiang | 江 | river | [Q4022](https://www.wikidata.org/entity/Q4022) | river | close | river; also linked from 河 (he), so not exactMatch (see he) |
| xue | 雪 | snow | [Q7561](https://www.wikidata.org/entity/Q7561) | snow | exact | snow |
| guren | 故人 | old friend | [Q17297777](https://www.wikidata.org/entity/Q17297777) | friend | close | friend; 故人 is an old friend |
| huanghelou | 黄鹤楼 | Yellow Crane Tower | [Q462372](https://www.wikidata.org/entity/Q462372) | Tower of the Yellow Crane | exact | Yellow Crane Tower |
| yanhua | 烟花 | misty spring blossoms | [Q506](https://www.wikidata.org/entity/Q506) | flower | broad | flower; 烟花 are blossoms in spring haze. Not Q127933 (fireworks), the modern sense |
| yangzhou | 扬州 | Yangzhou | [Q57906](https://www.wikidata.org/entity/Q57906) | Yangzhou | exact | Yangzhou |
| fan | 帆 | sail | [Q25999](https://www.wikidata.org/entity/Q25999) | sail | exact | sail |
| tianji | 天际 | horizon | [Q43261](https://www.wikidata.org/entity/Q43261) | horizon | exact | horizon |
| sheng | 声 | sound | [Q11461](https://www.wikidata.org/entity/Q11461) | sound | exact | sound |
| huxi | 呼吸 | breath | [Q9530](https://www.wikidata.org/entity/Q9530) | breathing | exact | breathing |
| shu_tree | 树 | tree | [Q10884](https://www.wikidata.org/entity/Q10884) | tree | exact | tree |
| geng | 梗 | plant stalk | [Q134267](https://www.wikidata.org/entity/Q134267) | plant stem | exact | plant stem |
| guyuan | 故园 | old home | [Q20666188](https://www.wikidata.org/entity/Q20666188) | hometown | close | hometown; 故园 is the old home |
| wu_weeds | 芜 | weeds | [Q101879](https://www.wikidata.org/entity/Q101879) | weed | close | weed |
| jun_cicada | 君 | you (the cicada) | [Q1947892](https://www.wikidata.org/entity/Q1947892) | Cicadoidea | broad | cicadas (superfamily Cicadoidea); 君 here addresses the cicada |
| yeyu | 夜雨 | night rain | [Q7925](https://www.wikidata.org/entity/Q7925) | rain | broad | rain; 夜雨 is rain at night |
| chi | 池 | pond | [Q12719646](https://www.wikidata.org/entity/Q12719646) | pond | close | pond, natural or artificial. Replaces Q3253281 (artificial pond): the pond of 夜雨寄北 need not be man-made |
| zhu_candle | 烛 | candle | [Q12888135](https://www.wikidata.org/entity/Q12888135) | candle | exact | candle |
| biyu | 碧玉 | green jade | [Q175089](https://www.wikidata.org/entity/Q175089) | jade | close | jade; 碧玉 is green jade |
| sitao | 丝绦 | silk ribbon | [Q6918773](https://www.wikidata.org/entity/Q6918773) | ribbon | close | ribbon; 丝绦 are silk ribbons |
| tiao | 条 | twig | [Q11162356](https://www.wikidata.org/entity/Q11162356) | twig | exact | twig |
| ye | 叶 | leaf | [Q33971](https://www.wikidata.org/entity/Q33971) | leaf | exact | leaf |
| caifeng | 裁缝 | tailor | [Q242468](https://www.wikidata.org/entity/Q242468) | tailor | exact | tailor |
| chunfeng | 春风 | spring wind | [Q8094](https://www.wikidata.org/entity/Q8094) | wind | broad | wind; 春风 is the spring wind |
| jiandao | 剪刀 | scissors | [Q40847](https://www.wikidata.org/entity/Q40847) | scissors | exact | scissors |
| changan | 长安 | Chang'an | [Q6501000](https://www.wikidata.org/entity/Q6501000) | Chang'an | exact | Chang'an, the ancient capital |
| xiu | 绣 | embroidery | [Q18281](https://www.wikidata.org/entity/Q18281) | embroidery | close | embroidery |
| shanding | 山顶 | hilltop | [Q207326](https://www.wikidata.org/entity/Q207326) | summit | exact | summit |
| qianmen | 千门 | palace gates | [Q53060](https://www.wikidata.org/entity/Q53060) | gate | broad | gate; 千门 are the many gates of the palace |
| qi | 骑 | rider | [Q109442873](https://www.wikidata.org/entity/Q109442873) | horse rider | exact | horse rider; 一骑 is one horseman |
| chen | 尘 | dust | [Q165632](https://www.wikidata.org/entity/Q165632) | dust | close | dust; also linked from 尘土 (chentu), so not exactMatch (see he) |
| feizi | 妃子 | imperial consort | [Q122911686](https://www.wikidata.org/entity/Q122911686) | fei | close | fei, imperial concubine. Replaces Q2719946 (concubine in general) |
| lizhi | 荔枝 | lychee | [Q105428070](https://www.wikidata.org/entity/Q105428070) | litchi | exact | lychee, the fruit. Replaces Q13182 (the plant Litchi chinensis): the poem means the fruit, which has its own item |
| ma | 马 | horse | [Q726](https://www.wikidata.org/entity/Q726) | horse | exact | horse |
| qiuguang | 秋光 | autumn light | – | – | none | no item for 秋光 here (candle light on a screen at night); sunlight (Q193788) would mislead |
| huaping | 画屏 | painted screen | [Q1144689](https://www.wikidata.org/entity/Q1144689) | folding screen | close | folding screen; 画屏 is a painted screen |
| shan_fan | 扇 | fan | [Q193220](https://www.wikidata.org/entity/Q193220) | hand fan | exact | hand fan |
| ying | 萤 | firefly | [Q25420](https://www.wikidata.org/entity/Q25420) | Lampyridae (no English label; zh 萤科) | exact | fireflies (family Lampyridae) |
| jie_step | 阶 | steps | [Q12511](https://www.wikidata.org/entity/Q12511) | stairs | exact | stairs |
| yese | 夜色 | night scenery | [Q575](https://www.wikidata.org/entity/Q575) | night | close | night |
| shui | 水 | water | [Q283](https://www.wikidata.org/entity/Q283) | water | exact | water |
| qianniu | 牵牛 | Altair (Cowherd star) | [Q12975](https://www.wikidata.org/entity/Q12975) | Altair | exact | Altair, the Cowherd star |
| zhinv | 织女 | Vega (Weaver Girl star) | [Q3427](https://www.wikidata.org/entity/Q3427) | Vega | exact | Vega, the Weaver Girl star |
| tianhe | 天河 | River of Heaven | [Q321](https://www.wikidata.org/entity/Q321) | Milky Way | close | Milky Way; the poem means the band seen in the night sky, Wikidata the galaxy |
| baidi | 白帝 | Baidi City | [Q803709](https://www.wikidata.org/entity/Q803709) | Baidicheng | exact | Baidicheng |
| yun | 云 | cloud | [Q8074](https://www.wikidata.org/entity/Q8074) | cloud | exact | cloud |
| jiangling | 江陵 | Jiangling | [Q113491692](https://www.wikidata.org/entity/Q113491692) | Jiangling | close | Jiangling County, historical division (under Jingzhou / Jiangling Fu). Replaces Q1198838 (Jingzhou District, the modern district) |
| yuansheng | 猿声 | ape calls | – | – | none | no item for the call of apes; bird vocalization would be wrong |
| chuang | 床 | bed | [Q42177](https://www.wikidata.org/entity/Q42177) | bed | exact | bed |
| shuang | 霜 | frost | [Q27948795](https://www.wikidata.org/entity/Q27948795) | hoar frost | close | hoar frost |
| jisheng | 鸡声 | cock-crow | [Q21050826](https://www.wikidata.org/entity/Q21050826) | roosters crowing | exact | roosters crowing |
| maodian | 茅店 | thatched inn | [Q256020](https://www.wikidata.org/entity/Q256020) | inn | close | inn; 茅店 is a thatched inn |
| renji | 人迹 | footprints | [Q2562511](https://www.wikidata.org/entity/Q2562511) | footprint | exact | footprint |
| banqiao | 板桥 | plank bridge | [Q428759](https://www.wikidata.org/entity/Q428759) | wooden bridge | close | wooden bridge; 板桥 is a plank bridge |
| huye | 槲叶 | oak leaf | [Q96653973](https://www.wikidata.org/entity/Q96653973) | oak leaf | close | oak leaf; 槲 is Quercus dentata |
| shanlu | 山路 | mountain path | [Q1497067](https://www.wikidata.org/entity/Q1497067) | mountain road | exact | mountain road |
| zhihua | 枳花 | trifoliate-orange flower | [Q859433](https://www.wikidata.org/entity/Q859433) | Poncirus trifoliata | close | plant item for its flowers (exception for plants): Wikidata has no item for the flower of Poncirus trifoliata |
| yiqiang | 驿墙 | post-station wall | – | – | none | the wall is a part of a post station, not a kind of one; Q63987304 (stage station) fails the 'kind of' test |
| duling | 杜陵 | Duling | – | – | none | Q113651928 (杜陵縣) is a different county in En Zhou (Lingnan); Q17032732 is the Han mausoleum that named the area, not the area |
| huitang | 回塘 | winding pond | [Q12719646](https://www.wikidata.org/entity/Q12719646) | pond | close | pond; 回塘 is a winding pond |
| wu_crow | 乌 | crow | [Q43365](https://www.wikidata.org/entity/Q43365) | Corvus | broad | genus Corvus, crows and ravens |
| feng_maple | 枫 | maple | [Q42292](https://www.wikidata.org/entity/Q42292) | Acer | broad | genus Acer, maples |
| yuhuo | 渔火 | fishing light | – | – | none | no item for the lights of fishing boats; Q3216798 (fishing light attractor) is a device to attract fish |
| hanshansi | 寒山寺 | Cold Mountain Temple | [Q1146619](https://www.wikidata.org/entity/Q1146619) | Hanshan Temple | exact | Hanshan Temple |
| zhongsheng | 钟声 | bell sound | [Q15859638](https://www.wikidata.org/entity/Q15859638) | bell sound | exact | bell sound |
| kechuan | 客船 | traveler's boat | [Q2055880](https://www.wikidata.org/entity/Q2055880) | passenger vessel | close | passenger vessel; 客船 is a traveller's boat |
| shanguang | 山光 | mountain light | – | – | none | no item for mountain light |
| fa | 发 | hair | [Q28472](https://www.wikidata.org/entity/Q28472) | hair | exact | hair |
| xiliang | 夕凉 | evening coolness | – | – | none | no item for the coolness of evening |
| xuan | 轩 | window | [Q35473](https://www.wikidata.org/entity/Q35473) | window | close | window; 轩 can also mean a veranda or a carriage, here (开轩) the window |
| xiang_fragrance | 香 | fragrance | [Q485537](https://www.wikidata.org/entity/Q485537) | odor | broad | odor; 香 is fragrance |
| xiang_sound | 响 | sound | [Q11461](https://www.wikidata.org/entity/Q11461) | sound | broad | sound; 响 is the sound of dripping dew (as for 声) |
| zhengduo | 征铎 | travelling bell | [Q101401](https://www.wikidata.org/entity/Q101401) | bell | broad | bell; 征铎 are the bells of travellers' horses |
| fu | 凫 | wild duck | [Q3736439](https://www.wikidata.org/entity/Q3736439) | duck | broad | duck; 凫 is a wild duck. Replaces Q25348 (mallard, one species), which is narrower than 凫 |
| yan | 雁 | wild goose | [Q16529344](https://www.wikidata.org/entity/Q16529344) | goose | close | goose; 雁 is the wild goose |
| gusucheng | 姑苏城 | Suzhou | [Q42622](https://www.wikidata.org/entity/Q42622) | Suzhou | close | Suzhou; 姑苏城 is the old walled city |
| yingzi | 影子 | shadow | [Q160020](https://www.wikidata.org/entity/Q160020) | shadow | exact | shadow |
| yufu | 渔夫 | fisherman | [Q331432](https://www.wikidata.org/entity/Q331432) | fisher | close | fisher |
