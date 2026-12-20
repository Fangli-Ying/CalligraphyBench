# Data index

All CSV files are UTF-8 with a BOM; the first row is the header. Rows x columns below are exact.

## Annotations (`DATA/annotations/`)

| File | Shape | Contents |
|---|---|---|
| labels_master.csv | 4,761 x 10 | **authoritative**: one row per character x term; fields axis, work_id, file, y, value, source, split, script, carrier, calligrapher |
| labels_wide.csv | 1,312 x 30 | one row per character; per term: value, _y, _source |
| full_library_hierarchy.csv | 6,818 x 35 | one row per character: metadata + nine per-term values + _source (human/model/formula) + _confidence + split |
| hierarchy_labelled.csv | 1,312 x 35 | the rows of the above that carry at least one human judgement |
| splits.csv | 6,818 x 5 | work_id, file, calligrapher, script, split |
| undecidable_log.csv | 23 x 4 | judgements where the reader chose the "cannot judge" option |
| stroke_level_220.csv | 220 x 7 | one record per character: most prominent stroke and its attribute |
| relabel_blind_80.csv | 80 x 6 | blind re-annotation of 80 characters by the same reader |
| axes_labels.csv | 544 x 6 | original batch: Turn, Weight, Linkage |
| axes_labels6.csv | 496 x 6 | original batch: Density, Staccato, Exposure |
| form_labels.csv | 496 x 7 | original batch: Form, Tilt, Spread |
| end_axis_346.csv | 346 x 4 | original batch: Ending |
| expansion_labels_400.csv | 400 x 6 | active-learning expansion batch |
| expansion_plan.csv | 400 x 12 | plan for the next expansion round |
| double_annot_plan.csv | 120 x 4 | plan for a double-annotation round |

Original batch files are kept for audit; for modelling use labels_master.csv.

## Scores (`DATA/scores/`)

| File | Shape | Contents |
|---|---|---|
| predicted_scores_6818_v10.csv | 6,818 x 34 | recommended: per-character probability for nine axes, with `<axis>状态` status columns (`可用` = available; `未定` = undecided) and `<axis>置信度` confidence columns; the Chinese column suffixes are retained for schema compatibility |
| predicted_scores_6818_v9.csv | 6,818 x 34 | archived linear-probe scores |

A blank / missing row in the annotation tables means **not annotated**, not negative. A value 1 is
positive (first term in CODEBOOK.md), 0 is the other class.

## Results (`DATA/results/`)

| File | Shape | Contents |
|---|---|---|
| eval_axes.csv | 8 x 8 | AUC under leave-one-calligrapher (LOCO), leave-one-script (LOSO) and within-script (WS); the source of Table 1 |
| ac1_ci.csv | 9 x 5 | Gwet's AC1 with 95% bootstrap intervals |
| script_composition.csv | 155 x 9 | per axis, version, end (high/low), script: count, share, base_share, lift, eta^2 |
| codebook.json | - | machine-readable term definitions and counts |

## Derived (`DATA/derived/`)

| File | Shape | Contents |
|---|---|---|
| all_features.csv | 6,818 x 541 | 20 geometric descriptors + 512-d HOG + metadata |
| resnet18_multicrop.npy | 6,818 x 1,536 | crop representation |
| resnet18_multicrop_keys.csv | 6,818 x 3 | row index to (work_id, file) mapping |

## Corpus (`DATA/corpus/`)

6,818 PNG, 256x256, `tie/<calligrapher-script>/<character>.png` and `bei/...`.
