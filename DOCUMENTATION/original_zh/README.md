# calligraphy-benchmark

A dataset and measurability benchmark for Chinese calligraphy style annotations.

> **Core finding:** End-to-end training with MobileNetV3-small (0.98 M parameters) on 256×256 calligraphy images with approximately 11-px strokes distinguishes Exposure (test AUC 0.89), Weight (0.88), Turn (0.87), and Linkage (0.84). Density (0.81) and Ending (0.91) are moderately strong. Tilt (0.63) and Spread (0.68) depend substantially on script and should be cited within script. Under the same split, mean `test_unseen` AUC was 0.813 (0.813–0.825 across three repeated runs), above the 0.793 of a 32-dimensional linear probe and the 0.782 obtained by unfreezing ResNet18 `layer4`.

> **v0.9 update:** An initial ResNet18 experiment with `layer4` unfrozen reached only 0.782 on the test set, below the linear probe. After switching to lightweight backbones of 0.44–1.2 M parameters, all three models outperformed it. The issue was not that deep models fail, but that high capacity primarily memorizes calligraphers with only about 800 training images.

This is not a dataset whose main claim is “we annotated many characters.” It is a dataset that measures which style terms can be computed and to what extent.

![CalligraphyBench end-to-end pipeline](../figures/calligraphybench_pipeline_overview.png)

The overview follows one held-out unseen-calligrapher crop through human annotation, released features, model scores, and protocol-specific AUC results. Stroke-count and component-count fields are image-processing proxies rather than philological stroke counts.

---

## Why This Dataset Exists

Public calligraphy datasets such as HCSU provide **directory-level** style labels: approximately 90 images under one “calligrapher–script” directory share a single expert description. Across 7,020 records there are only 78 distinct annotation values, which prevents per-character supervision.

This dataset moves descriptions to the character level and measures two properties:

1. whether two readers applying the same criteria reach the same judgement on the same image (communicability); and
2. whether computable image quantities reproduce that judgement (computability).

---

## Online Demo

`demo/index.html` is a single-file Chinese–English demo. Enter a character to view scores and model status for the eight terms entering AUC evaluation, together with whether each term can serve as a cross-script conditioning variable (usable as a knob, usable only within script, or not recommended). Data are embedded, so the page can be opened directly by double-clicking or deployed to GitHub Pages. The page provides bilingual Chinese–English labels and explanations for reviewers.

```bash
python CODE/code/build_demo.py   # regenerate demo/index.html
```

## Leaderboard

An optional public leaderboard and GitHub Pages deployment may be hosted separately from the research artifact. The leaderboard uses the fixed calligrapher-isolated split and compares per-axis scores over all 6,818 characters. Submission and site-generation scripts are deployment utilities rather than part of the minimal reproducibility package.

The primary metric is **script-weighted AUC on unseen calligraphers**; an aggregated value can reward recognizing script identity rather than style. The current released baseline is MobileNetV3-small.

## Data

For row counts, column counts, and usage caveats, see [DATA_INDEX.md](DATA_INDEX.md). This section describes the structure only.

| File | Scale | Contents |
|---|---:|---|
| `DATA/annotations/labels_master.csv` | 4,761 rows | **Master table for the eight human-annotated axes** (1,312 images; includes `source` and `split`; recommended for modelling). |
| `DATA/annotations/full_library_hierarchy.csv` | 6,818 × 35 | **Hierarchy table:** dynasty → calligrapher → script → nine per-character axes (Turn/Weight/…/Form), with `_source`, `_confidence`, and `split`; categorical values are English (`square`/`round`, `human`/`model`/`formula`). |
| `DATA/annotations/labels_wide.csv` | 1,312 × 30 | Wide table with **one row per character** (for each axis: value, `Turn_y`, and `Turn_source`); English values; generated from the master table by `CODE/code/wide_table.py`. |
| `DATA/annotations/labels_wide.xlsx` | same | Excel version of the wide table. |
| `DATA/annotations/hierarchy_labelled.csv` | 1,312 rows | Rows of the hierarchy table that contain human judgements; the other 5,506 rows contain model scores only. |
| `DATA/annotations/full_library_hierarchy.xlsx` | same | Excel version for manual inspection. |
| `DATA/annotations/splits.csv` | 6,818 rows | Calligrapher-isolated split (39 train / 5 validation / 5 unseen-test calligraphers). |
| `DATA/scores/predicted_scores_6818_v10.csv` | 6,818 × 34 | **Recommended library-wide scores for nine axes (MobileNetV3-small)**, including status and confidence. |
| `DATA/scores/predicted_scores_6818_v9.csv` | 6,818 × 34 | Archived linear-probe version of the same table. |
| `DATA/results/eval_axes.csv` | 8 rows | AUC under three protocols; sole source for paper Table 1. |
| `DATA/results/ac1_ci.csv` | 9 rows | Two-reader Gwet AC1 and bootstrap intervals. |
| `DATA/results/script_composition.csv` | 155 rows | Script composition, lift, and η² for each axis. |
| `DATA/results/codebook.json` | — | Positive-class definitions and counts for each axis; machine-readable. |
| `DATA/annotations/undecidable_log.csv` | 23 rows | Records marked “indistinguishable”; excluded from the master table. |
| `DATA/annotations/axes_labels.csv` | 544 rows | Original batch: Turn, Weight, Linkage. |
| `DATA/annotations/axes_labels6.csv` | 496 rows | Original batch: Density and Exposure. |
| `DATA/annotations/form_labels.csv` | 496 rows | Original batch: Form, Tilt, Spread. |
| `DATA/annotations/end_axis_346.csv` | 346 rows | Original batch: Ending. |
| `DATA/annotations/expansion_labels_400.csv` | 400 rows | Active-learning expansion batch. |
| `DATA/annotations/relabel_blind_80.csv` | 80 rows | Blind repeated annotation by the same reader. |
| `DATA/annotations/stroke_level_220.csv` | 220 rows | Stroke-level annotation identifying the most prominent stroke and its type. |
| `DATA/annotations/expansion_plan.csv` | 400 rows | Task list for the next expansion round. |
| `DATA/annotations/double_annot_plan.csv` | 120 rows | Double-annotation task list. |
| Historical `v9_eval.csv` output | 8 rows | **Outdated protocol** from an earlier development round; it is not part of the current release tree and must not be used as a data source. |

**The four `*_labels*.csv` files are the original records from the initial annotation batches** and are retained only for audit. For modelling, use `labels_master.csv`, the long table after merging, deduplication, and completion of `split` and `y`; it contains 1,312 images and 4,761 records. Do not mix the two sources, or sample sizes will not reconcile.

**Difference between `v9_eval.csv` and `eval_axes.csv`:** the former was computed before the round-4 annotations (Tilt n=513, Exposure n=502), whereas the latter uses the current master table (533 / 562). Paper Table 1 uses the latter, recomputed by `CODE/code/eval_axes.py`.

**The `zhonggong` column in `form_labels.csv`** denotes the central palace. It was initially annotated as an independent axis but was later found to be highly correlated with Density within each script (+0.31 to +0.67), indicating that annotators treated them as the same judgement. It was merged into Density. The column is retained for audit but is **not one of the nine axes** and must not be used as an independent dimension.

**Why Ending has 346 records:** earlier documentation stated 356 by directly adding two batches (272 valid images plus 80 images) without removing indistinguishable cases or duplicates. After deduplication, the true number of unique images is 346.

The nine axes are Turn, Weight, Linkage, Density, Spread, Tilt, Exposure, Form, and Ending.

### How to Use the Data (Four Paths)

1. **Read labels.** `labels_master.csv` is the authoritative table: one row per image–term pair with `y`, `split`, and `source`. For manual browsing, use `full_library_hierarchy.xlsx`; each axis has three columns—value, `_source`, and `_confidence`. Rows marked `human` may be cited directly; `model` rows should be selected according to confidence (≥0.6 is relatively reliable; <0.2 should be treated as undecided); `formula` applies only to Form.
2. **Train models.** Combine `labels_master.csv` with `splits.csv`. **Each axis must be subset and masked independently** because coverage differs across axes; an inner join leaves only 253 images.
3. **Obtain continuous library-wide scores.** Use `predicted_scores_6818_v10.csv` (MobileNetV3-small, recommended). The `v9` file is the linear-probe version and is retained for comparison only.
4. **Reproduce Table 1.** From `CODE/`, run `DATA_DIR=../DATA/annotations DERIVED_DIR=../DATA/derived python code/eval_axes.py` (PowerShell uses environment-variable assignments before `python`). The output corresponds to `DATA/results/eval_axes.csv`.

**The three score systems use different conventions and must not be mixed:** v9 contains direction-insensitive ridge decision values (evaluation uses `max(AUC, 1-AUC)`); v10 contains fixed-direction sigmoid probabilities (>0.5 denotes the positive class: square turn, heavy, connected, compact, concealed tip, slanted, outward spread, pointed ending); and the value columns in `full_library_hierarchy` form a merged view of model scores and human labels. Check `_source` to determine the origin of each cell.

### Interpreting Scores

The nine columns in `predicted_scores_6818_v9.csv` do not share one scale. Two caveats are required before use. They also apply to v10 probabilities with fixed direction, although positive-class prevalence differs by axis.

**First, axis means differ, so comparing absolute values across axes is meaningless.** These values are classifier outputs whose means reflect positive-class prevalence. Exposure has a mean of +0.84 because 84% of the sample uses concealed tips, whereas Tilt has a mean of only +0.16 because slanted characters are uncommon. Thus “0.8 for Exposure” and “0.8 for Tilt” have completely different meanings. **Only relative ordering within the same axis is meaningful.**

**Second, the Form column is an exception: it is a winsorized standardized aspect ratio, not a classifier output.** The original distribution contained 28 outliers (maximum aspect ratio 10.18; median 0.93), and direct standardization would produce values as large as ±27. Values were therefore winsorized at the 1st and 99th percentiles before standardization. It is not comparable with the other eight columns.

Before distance calculations or clustering over all nine columns, standardize each column independently. Standardization does not remove differences in reliability across axes; equally weighting an axis with score reliability around 0.57 and one around 0.80 would amplify noise.

Staccato was once a tenth axis. After three annotation rounds and two criteria revisions, inter-annotator agreement remained very low and it did not correlate with measurable thickness variation. It was downgraded to a descriptive field and excluded from quantitative statistics. The AC1 value .448 in earlier documentation cannot be reproduced from retained paired data; recomputation on paired records from the same round gives .300, and the recalibrated re-annotation round gives .050. See `DATA/results/ac1_ci.csv`.

Original images come from HCSU and are redistributed as derived glyph crops in `DATA/corpus/` under CC BY-NC 4.0, with attribution to HCSU and the non-commercial restriction retained. An incremental update package contains only changed files and therefore need not duplicate unchanged corpus images.

---

## Measurability: Which Axes Can Be Used?

Three validation protocols are used: leave-one-calligrapher-out, leave-one-script-out, and **within-script**. The last asks the substantive question: among standard-script characters, for example, which ones are more square?

Features are local crop representations from a pretrained ResNet18 (a 3×3 grid with mean and max pooling; 1,536 dimensions), reduced by PCA to 32 dimensions (63% cumulative explained variance), followed by a linear probe.

> **Version note:** The table below was recomputed from the final 4,761 annotations (`labels_master.csv`) using `DATA/results/eval_axes.csv` and matches paper Table 1. The earlier v0.9 protocol with 4,381 records (for example Linkage n=688 and leave-one-script-out AUC .519) is recorded in the change history in Section 9.

| Axis | n | LOCO | LOSO | **Within-script** | Script dependence | Assessment |
|---|---:|---:|---:|---:|---:|---|
| Weight | 558 | 0.913 | 0.882 | **0.796** | 0.031 | Transferable |
| Density | 493 | 0.822 | 0.806 | **0.715** | 0.016 | Transferable |
| Spread | 673 | 0.758 | 0.724 | **0.693** | 0.034 | Transferable (η²=.148, close to the .15 threshold) |
| Linkage | 758 | 0.798 | 0.546 | **0.693** | 0.252 | Within-script only |
| Tilt | 598 | 0.737 | 0.539 | **0.606** | 0.198 | Within-script only |
| Turn | 580 | 0.816 | 0.623 | **0.618** | 0.193 | Within-script only |
| Ending | 461 | 0.721 | 0.602 | **0.627** | 0.119 | Moderate: reliability untested and cross-script degradation |
| Exposure | 640 | 0.805 | 0.721 | **0.582** | 0.084 | Weak (within-script below .60) |
| Form | — | — | — | — | — | Direct measurement (winsorized aspect ratio); three-class labels unreliable |

**The “script dependence” column is LOCO minus LOSO.** A larger difference indicates that more of the score comes from recognizing script identity rather than style. In the final version, differences for Weight, Density, and Spread are at most .034; Linkage is largest at .252.

**Bands based on within-script score and difference** (paper Table 1 additionally applies AC1 reliability and η² thresholds): transferable axes (within-script ≥ .69 and difference ≤ .05) are Weight, Density, and Spread, which can serve as cross-script character-level style quantities, although Spread has η²=.148 and crosses the .15 threshold by only .002. Within-script-only axes (within-script ≥ .60 and difference ≥ .15) are Linkage, Tilt, and Turn; they may be compared only within the same script. Exposure is weak (within-script < .60). Ending has within-script AUC .627 but difference .119 and η²=.405, and it lacks a final AC1 reliability probe; it is listed separately as moderate and is not included in the transferable conclusion.

**Linkage must be read at two levels.** After adding 148 cursive and running-script characters, within-script AUC increased from .575 to .693, but LOSO remained at .519 and script dependence increased to .264 (both for the 4,381-record version with n=688; the final 4,761-record values are .546 and .252). The added variation was within scripts, not cross-script transferability. Whether strokes are connected is, to a large extent, constitutive of script identity.

All numbers above come from `DATA/results/eval_axes.csv`, recomputed by `CODE/code/eval_axes.py` on `labels_master.csv`; a rerun matches the released file byte for byte.

---

## Active-Learning Expansion (400 Records)

After v8, three active-learning rounds added 400 human annotations (`DATA/annotations/expansion_labels_400.csv`): 100 records in round 1 covered six axes; rounds 2 and 3 each added 150 records to the two axes with the largest expected gain, with **forced equal allocation across scripts**.

| Axis | v8 | Round 1 | Round 2 | Round 3 | Cumulative |
|---|---:|---:|---:|---:|---:|
| Linkage | 0.575 | 0.595 | 0.695 | **0.694** | **+0.119** |
| Spread | 0.623 | 0.670 | 0.675 | **0.693** | **+0.070** |
| Exposure | 0.573 | 0.580 | 0.580 | 0.580 | +0.007 |
| Turn | 0.615 | 0.618 | 0.618 | 0.618 | +0.003 |
| Density | 0.713 | 0.715 | 0.715 | 0.715 | +0.002 |
| Tilt | 0.660 | 0.660 | 0.660 | 0.660 | 0.000 |
| Weight | 0.799 | 0.798 | 0.798 | 0.798 | −0.001 |
| Ending | 0.602 | 0.596 | 0.596 | 0.596 | −0.006 |

Three conclusions follow.

1. **Balanced sampling matters more than raw quantity.** After round 2 equalized allocation by script and axis, Linkage improved by 0.10 in one round. The previous 540 annotations had remained at 0.575 because standard script was almost entirely disconnected and cursive script almost entirely connected, leaving no within-script variation for a model to learn.
2. **Saturation signals were clear.** Linkage stopped at 0.695 → 0.694 in round 3; Spread continued improving but with diminishing gains. The other six axes barely moved over two rounds, and Ending declined slightly. Resolution limits cannot be solved by more annotations.
3. **A strong model cannot replace human annotation.** A blind evaluation using DeepSeek-flash with reasoning disabled achieved only 40% accuracy on a 10-item check. Automatic acceptance was abandoned, and all labels were completed manually.

---

**Why 32 dimensions were selected:** high-dimensional representations contain many script-specific directions. At full dimension (1,536), leave-one-script-out scores were generally 0.1–0.2 lower than within-script scores. Reducing to 32 dimensions narrowed this gap while increasing within-script scores. This is consistent with findings that an information bottleneck can remove sensitive-attribute leakage more effectively than adversarial training.

---

## Two Classes of Axes

**Personal-style attributes:** Weight, Density, and Form. These have sufficient within-script variation and can serve as conditioning knobs for generation.

**Script-level attributes:** Turn, Linkage, and Exposure. Their distributions are largely determined by script—Turn occurs in 87% of standard-script examples but 0% of seal-script examples; Linkage is mostly disconnected in standard script and connected in cursive script. They should be used as context rather than independent knobs.

After expansion, one qualification is needed: **Linkage is measurable within script (0.693 in the final 4,761-record table and 0.694 in the expansion round), but LOSO is only 0.546 (0.519 under the 4,381-record protocol).** It can therefore be a knob within a known script but not across scripts. Spread is also fundamentally a global-composition quantity; after expansion it reached 0.693 with script dependence of only 0.034 and is more stable than Linkage.

This distinction is more important than the list of nine axes: **feeding all nine dimensions indiscriminately to a generation model can supply contradictory conditioning signals.**

---

## Inter-Annotator Agreement (Gwet's AC1)

| Axis | Agreement | Kappa | AC1 |
|---|---:|---:|---:|
| Ending | 88.6% | 0.543 | **0.848** |
| Exposure (after calibration) | 87.2% | 0.372 | **0.839** |
| Tilt | 82.5% | 0.554 | 0.714 |
| Linkage | 83.8% | 0.651 | 0.696 |
| Turn | 82.3% | 0.600 | 0.683 |
| Spread | 77.5% | 0.404 | 0.640 |
| Density | 77.5% | 0.518 | 0.582 |
| Weight | 75.0% | 0.486 | 0.515 |
| Form | 61.3% | 0.342 | 0.460 |
| Staccato | 64.9% | 0.128 | 0.448 |

AC1 is primary; kappa is only a reference because a highly imbalanced class can severely depress kappa.

Two observations are notable.

- **Ending replaced Staccato and immediately obtained the highest AC1, 0.848**, with the same annotators, sample size, and one-pass annotation process. The problem was therefore the axis definition rather than annotator ability.
- **After adding the criterion “use the longest stroke as the reference,” Exposure AC1 increased from 0.545 to 0.839.** The 0.29 improvement came from clearer criteria, not additional training.

---

## Split

The split is **fully isolated by calligrapher**, with no shared calligrapher across the three partitions:

| Split | Calligraphers | Samples |
|---|---:|---:|
| train | 39 | 5,296 |
| val | 5 | 715 |
| test_unseen | 5 | 807 |

**Do not use a random split.** If characters by the same calligrapher appear on both sides, the model memorizes the person rather than the style.

---

## Usage Recommendations

**Transferable use:** Weight (within-script .796), Density (.715), and Spread (.693; η²=.148, close to the threshold). These can supervise style-description models and support cross-script statistical analysis.

**Within-script use only:** Linkage (.693), Tilt (.606), and Turn (.618). Their scores decrease by .19–.25 from leave-one-calligrapher-out to leave-one-script-out evaluation and may be compared only within a known script.

**Moderate; not yet a cross-script measurement quantity:** Ending (within-script .627, but Δ=.119 and η²=.405, with no AC1 reliability probe).

**Weak/reference only:** Exposure (within-script .582; despite the library's highest AC1 of .848, script dependence remains strong), and absolute cross-script values for script-level axes such as Linkage.

**Do not use:** Staccato labels for quantitative analysis; axes without reliability testing as reliable labels; the early 220-character batch for script-specific conclusions; or Linkage scores for cross-script comparison.

---

## Directory Layout

```text
DATA/
  annotations/  master labels, wide/hierarchy views, splits, and audit batches
  corpus/       redistributed 256x256 glyph crops (tie/ and bei/) in the full release
  derived/      precomputed geometric and deep crop features
  results/      evaluation tables, AC1 intervals, script composition, and codebook
  scores/       released per-character model scores
DOCUMENTATION/
  English datasheet, data index, license, and supporting documentation
  original_zh/  historical documentation and the Chinese annotation instrument
CODE/code/      evaluation, agreement, feature, annotation, and demo-generation scripts
demo/           bilingual character/crop browser
PAPER/          paper source, bibliography, figure, and compiled PDF in the full release
README.md, ACCESS_AND_LICENSE.md, CFP_COMPLIANCE.md, CHECKSUMS.sha256
```

Key scripts under `CODE/code/` include `eval_axes.py` for the three evaluation protocols, `ac1_ci.py` for Gwet's AC1 and bootstrap intervals, `predict_scores.py` for scoring, `features.py` and `multicrop.py` for feature extraction, and the annotation GUI utilities. Development-only `out/`, `extras/`, and leaderboard deployment files are not part of the minimal release tree.

`DOCUMENTATION/original_zh/书法笔法属性标注规范.docx` defines the axes, positive and negative examples, and boundary cases; a third reader should be able to annotate independently from it. **Read it before changing any annotation.**

---

## Reproduction

Table 1 can be regenerated from the released annotations and derived features without the source image archives. To rebuild image features from scratch, obtain HCSU separately (see the next section), preserve its `tie/` and `bei/` carrier layout, and configure the raw-data path expected by the feature scripts. The released glyph crops use the corresponding `DATA/corpus/tie/` and `DATA/corpus/bei/` layout.

The historical feature-building pipeline consists of the following stages, run from `CODE/` with the environment dependencies installed:

1. Extract the HCSU `tie.zip` and `bei.zip` archives and point the feature configuration to the extracted `tie/` and `bei/` directories.
2. Run `python code/features.py` for 20 geometric features and a 512-dimensional HOG.
3. Run `python code/multicrop.py` for deep local-crop features (requires PyTorch and a pretrained ResNet18).
4. Run `python code/make_splits3.py` to create the calligrapher-isolated split.
5. Run `python code/predict_scores.py` for the 32-dimensional bottleneck, nine-axis predictions, and three-protocol evaluation.

Step 5 produces two v8 files as historical baselines. They are not committed but can be regenerated when needed; outputs are ignored by `.gitignore`.

**v9 after expansion requires one additional step:** merge `DATA/annotations/expansion_labels_400.csv` into the training set and retrain. Records identify samples using `work_id + file` rather than absolute paths; the `round` column distinguishes the three rounds. The retraining script and complete commands were recorded in the historical expansion-plan document from the development repository; the current minimal release preserves the resulting labels and evaluation tables rather than every planning artifact. v9 also provides per-axis `status` (available/undecided) and `confidence` columns. `undecided` means that a model score lies near the decision boundary and accounts for approximately 24%–33% of all records.

---

## Data Source

HCSU (Tongji University):

- Paper: https://huggingface.co/papers/2607.04147
- Code: https://github.com/209-Tongji/HCSU
- Data: https://huggingface.co/datasets/Tongji209/HCSU
- China mirror: search ModelScope for `Tongji209/HCSU`

The four core files are `tie.zip` (89.7 MB), `bei.zip` (61.2 MB), `tie_annotations.json`, and `bei_annotations.json`. **The data are licensed under CC BY-NC 4.0 and are restricted to non-commercial use.**

The full library contains 39,307 images, but only 7,020 have annotations (3,780 model-book rubbings and 3,240 stele rubbings). All work in this repository is based on those 7,020 records.

---

## License

Copyright in the original images remains with HCSU. Derivative materials in this repository (annotations, scores, and documentation) are released under CC BY-NC 4.0. Both HCSU and this repository must be cited. See `LICENSE.md`.

---

## Versions

- **v0.9 (current):** Lightweight-backbone comparison. MobileNetV3-small (0.98 M), ShuffleNetV2-x0.5 (0.44 M), and a custom four-layer CNN (1.2 M) reached `test_unseen` AUC of 0.813–0.825 / 0.807 / 0.810, respectively, all above the linear probe at 0.793 and ResNet18 at 0.782. Semi-supervised self-training (calibrated pseudo-labels >0.95) improved test AUC by only 0.009 and validation AUC by 0.000 and was not adopted. The sealed release was delivered to `delivery_v0.9/`.
- **v0.8:** Tilt correction (172 standard- and clerical-script images re-annotated; a blind test confirmed that marking all 172 upright was systematic bias) and 100 targeted additional labels. Labels were consolidated into `labels_master.csv` (4,381 records / 1,064 images); the hierarchy table `full_library_hierarchy.csv` was added. Deep pseudo-labels were empirically ineffective (val −0.030 / test −0.006) and excluded from the release.
- **v0.7:** Added 400 active-learning annotations balanced by script. Linkage improved from 0.575 to 0.694 and Spread from 0.623 to 0.693. Library-wide scores were updated to v9 with status and confidence.
- **v0.6:** Cleaned outdated documentation and figures; nine-axis scores were unified under `CODE/code/predict_scores.py`; Ending was corrected to 346 records and added to library-wide scores.
- **v0.5:** Recomputed all scores using a 32-dimensional information bottleneck and added within-script validation.
- **v0.1:** Initial version with 543 annotations and eight-axis scores.

---

## Citation

```bibtex
@misc{calligraphy_benchmark_2026,
  title  = {Calligraphy Benchmark: Measuring Which Chinese Calligraphy Style Terms Are Computable},
  year   = {2026},
  note   = {Per-character annotation and three-protocol measurability benchmark}
}
```
