# Data Index

All CSV files are UTF-8 encoded with a BOM and include a header row. Dimensions are reported as data rows × columns.

## Annotations (`DATA/annotations/`)

| File | Shape | Contents |
|---|---|---|
| `labels_master.csv` | 4,761 × 10 | **Authoritative:** one row per character–attribute judgement; fields: `axis`, `work_id`, `file`, `y`, `value`, `source`, `split`, `script`, `carrier`, `calligrapher` |
| `labels_wide.csv` | 1,312 × 30 | One row per character, with attribute-specific values, labels (`_y`), and source information (`_source`) |
| `full_library_hierarchy.csv` | 6,818 × 35 | One row per character: metadata, nine attribute values, `_source` (human/model/formula), `_confidence`, and split |
| `hierarchy_labelled.csv` | 1,312 × 35 | Characters from the full hierarchy carrying at least one human judgement |
| `splits.csv` | 6,818 × 5 | `work_id`, `file`, `calligrapher`, `script`, and `split` |
| `undecidable_log.csv` | 23 × 4 | Records for which the annotator selected the "cannot judge" option |
| `stroke_level_220.csv` | 220 × 7 | One record per character, describing its most prominent stroke and associated attribute |
| `relabel_blind_80.csv` | 80 × 6 | Blind re-annotation of 80 characters by the same reader |
| `axes_labels.csv` | 544 × 6 | Original annotation batch: Turn, Weight, and Linkage |
| `axes_labels6.csv` | 496 × 6 | Original annotation batch: Density, Staccato, and Exposure |
| `form_labels.csv` | 496 × 7 | Original annotation batch: Form, Tilt, and Spread |
| `end_axis_346.csv` | 346 × 4 | Original annotation batch for Ending |
| `expansion_labels_400.csv` | 400 × 6 | Active-learning expansion annotation batch |
| `expansion_plan.csv` | 400 × 12 | Annotation plan for the next expansion round |
| `double_annot_plan.csv` | 120 × 4 | Plan for the double-annotation round |

Original annotation batches are retained for audit purposes. For modelling, use `labels_master.csv`.

## Scores (`DATA/scores/`)

| File | Shape | Contents |
|---|---|---|
| `predicted_scores_6818_v10.csv` | 6,818 × 34 | Recommended release: per-character predicted scores for nine axes, with attribute-specific status and confidence columns. The Chinese suffixes `<axis>状态` (`可用` = available; `未定` = undecided) and `<axis>置信度` are retained for schema compatibility. |
| `predicted_scores_6818_v9.csv` | 6,818 × 34 | Archived linear-probe predictions |

A missing character–attribute record in the long-format annotations, or a blank attribute cell in the wide-format file, means **not annotated**, not negative. A value of `1` denotes the positive category (the first term in `CODEBOOK.md`), while `0` denotes the negative category.

## Results (`DATA/results/`)

| File | Shape | Contents |
|---|---|---|
| `eval_axes.csv` | 8 × 8 | AUC results under leave-one-calligrapher-out (LOCO), leave-one-script-out (LOSO), and within-script (WS) evaluation; source of the paper's Table 1 |
| `ac1_ci.csv` | 9 × 5 | Gwet's AC1 estimates with 95% bootstrap confidence intervals |
| `script_composition.csv` | 155 × 9 | Attribute-specific script composition by version and category (high/low), including count, share, base share, lift, and eta-squared |
| `codebook.json` | — | Machine-readable attribute definitions and annotation counts |

## Derived Features (`DATA/derived/`)

| File | Shape | Contents |
|---|---|---|
| `all_features.csv` | 6,818 × 541 | 20 geometric descriptors, 512-dimensional HOG features, and metadata |
| `resnet18_multicrop.npy` | 6,818 × 1,536 | ResNet18 multi-crop image representations |
| `resnet18_multicrop_keys.csv` | 6,818 × 3 | Mapping from feature row indices to `(work_id, file)` pairs |

## Corpus (`DATA/corpus/`)

The corpus contains 6,818 PNG images at 256 × 256 resolution, organized by carrier, calligrapher, script, and character:

- `tie/<calligrapher-script>/<character>.png`
- `bei/<calligrapher-script>/<character>.png`
