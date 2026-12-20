# Datasheet

## 1. Motivation

Style terms in Chinese calligraphy criticism—such as “square turn,” “heavy brushwork,” and “concealed tip”—have long existed only in expert narrative and cannot be checked character by character. Existing public resources such as HCSU provide directory-level labels: approximately 90 images under one calligrapher–script directory share a single expert description, which cannot support per-character supervision.

This dataset asks two questions: Can these terms be judged at the character level, and can those judgements be reproduced by a machine?

## 2. Composition

| Content | Scale | Description |
|---|---:|---|
| Per-character annotations: Turn / Weight / Linkage | 544 characters | `axes_labels.csv` |
| Per-character annotations: Density / Exposure | 496 characters | `axes_labels6.csv` |
| Per-character annotations: Form / Tilt / Spread | 496 characters | `form_labels.csv` |
| Ending annotations | 346 characters | `end_axis_346.csv`; 60 positive examples of pointed endings |
| Stroke-level annotations | 220 characters | One record per character: stroke index, type, and most prominent point |
| Blind relabelling | 80 characters | Calligrapher and script hidden; order randomized |
| Inter-annotator annotations | 80 characters × 11 axes | Two readers independently annotated the same batch |
| Active-learning expansion | 400 records | `expansion_labels_400.csv`; three rounds balanced by script |
| Fourth-round revision | 252 records | 172 Tilt re-annotations in standard and clerical scripts, 20 blind checks, and 60 targeted Exposure additions |
| Master human-annotation table | **4,761 records / 1,312 images** | `labels_master.csv`; each axis-level record includes `source` and `split` |
| Deep pseudo-labels | Verified as ineffective | 10,977 pairs retained under `out/`; **not included in the release** (val −0.030 / test −0.006) |
| Library-wide style scores | 6,818 records | **v10 is the MobileNetV3-small version and is recommended**; v9 is the linear-probe version. Both include status and confidence. |
| Hierarchy table | 6,818 rows | `full_library_hierarchy.csv`: dynasty → calligrapher → script → nine per-character axes, with source and confidence |

The nine axes are Turn, Weight, Linkage, Density, Spread, Tilt, Exposure, Form, and Ending.

The four `*_labels*.csv` files are the original records from the initial annotation batches (544 / 496 / 496 / 346 records) and are retained for audit. For modelling, use `labels_master.csv`, the long table obtained after merging, deduplicating, and completing `y` and `split`; do not mix the two sources. The `zhonggong` (central palace) column in `form_labels.csv` was initially annotated as an independent axis. It was later merged into Density because it was strongly correlated with Density within each of the five scripts (+0.31 to +0.67). The column is retained only for audit and is **not one of the nine axes**.

Staccato was initially treated as a tenth axis. After three annotation rounds and two revisions of the annotation criteria, inter-annotator agreement remained very low and it did not correlate with measurable thickness variation. It was therefore downgraded to a descriptive field: its annotations remain in the original files but do not enter any quantitative analysis. The AC1 value of .448 reported in earlier documentation cannot be reproduced from the retained paired data. Recomputation from paired records in the same round gives .300 (raw agreement 65.0%, kappa .303); the recalibrated re-annotation round gives .050.

The union of the four original files and all expansion rounds contains **1,312 images and 4,761 axis annotations**. Of these, 256 characters have all eight evaluated axes and 651 have only one axis. Sample sizes differ substantially across axes (Ending has only 365 records in the earlier count), so training must use an axis-specific subset and mask. An inner join across axes is invalid.

## 3. Collection and Annotation Process

Images were taken from HCSU without secondary cropping and retain their native 256×256 size.

Annotation was performed by one reader using the criteria in `DOCUMENTATION/original_zh/书法笔法属性标注规范.docx`. The calligrapher and script were hidden during annotation. Each character was judged independently, and the interface advanced automatically after a choice; each item took approximately two seconds.

Reliability was assessed in two ways. The same reader re-annotated 80 images after calligrapher and script were hidden and the order randomized, measuring repeatability. A second reader independently annotated the same 80 images, measuring communicability of the criteria.

On 2026-12-09, an additional **existence blind test** was conducted. Ten previously unannotated, clearly legible images were sampled from each of standard and clerical scripts; calligrapher and script were hidden before Tilt was judged again. Four standard-script and two clerical-script characters were judged slanted, with none marked indistinguishable. In the original annotations, however, all 88 standard-script and 84 clerical-script characters had been judged upright. The calligraphers represented in the sampled images each had 5–7 original labels, all upright. This confirmed a systematic annotation bias for Tilt in standard and clerical scripts: the early criteria allowed script-level priors to substitute for character-level judgement. All 172 affected images were re-annotated.

## 4. Preprocessing and Features

Each image was Otsu-binarized and represented by 20 geometric descriptors (stroke width, connected components, skeleton, ink mass, inclination, and related quantities) plus a 512-dimensional histogram of oriented gradients. A pretrained ResNet18 was additionally used to extract 512-dimensional deep features.

The released scores use a 32-dimensional information-bottleneck representation. Axis means are classifier outputs and reflect positive-class prevalence; **absolute scores should not be compared across axes—only relative values within an axis are meaningful**. Local crop representations from a pretrained ResNet18 (pooled over a 3×3 grid) were reduced to 32 dimensions by PCA and then used with a linear probe. Dimensionality reduction reduced script leakage and improved within-script measurability.

## 5. Recommended Uses

**Stable within-script use:**

- Weight: within-script AUC 0.798 (leave-one-calligrapher-out AUC 0.911).
- Density: within-script AUC 0.715 (leave-one-calligrapher-out AUC 0.822).

**Moderate axes: usable but less precise:**

- Spread 0.693, Linkage 0.694, Tilt 0.622, and Turn 0.618 (within-script AUC).
- Spread has the smallest script dependence among the moderate axes (leave-one-script-out AUC 0.724).
- Linkage is **restricted to within-script use**. This paragraph reports the v0.9 protocol (4,381 records), under which leave-one-script-out AUC was 0.519; the final 4,761-record table (n=758) gives 0.546.

**Reference only:**

- Exposure 0.582. Within-script concealed-tip prevalence was 89% / 74% / 70% / 99% / 100%, so scores primarily encode script identity.
- Ending 0.596, covering only 365 records and limited by source-image resolution (see item 8 in Section 7).
- Cross-script values for Linkage, Exposure, and Tilt should **all be marked unavailable**. Under v0.9, leave-one-script-out AUC was 0.519 / 0.709 / 0.553; in the final 4,761-record evaluation the corresponding values are 0.546 / 0.721 / 0.539 (see paper Table 1). Axes near chance should not be cited across scripts.

**Deep-learning baseline (v0.9 update): lower capacity performed better.** MobileNetV3-small (0.98 M trainable parameters) achieved val AUC 0.809 and `test_unseen` AUC **0.813** on human labels (three repeated runs: 0.813 / 0.822 / 0.825; mean 0.820), outperforming the 32-dimensional linear probe at 0.793 and ResNet18 with `layer4` unfrozen at 0.782. ShuffleNetV2-x0.5 (0.44 M) reached 0.807, and a custom four-layer CNN (1.2 M) reached 0.810. All three lightweight backbones improved test performance over the probe in a consistent direction, indicating a mismatch between model capacity and small sample size rather than an inherent failure of deep models. MobileNetV3-small is the current recommended baseline.

Self-training with high-confidence pseudo-labels (linear-probe probabilities above 0.95 after Platt calibration) improved test AUC by only 0.009 and validation AUC by 0.000. Density decreased by 0.087 and Exposure by 0.041. The approach was therefore rejected and excluded from the release.

**Why lightweight backbones were adopted (experimental record).** Four capacity levels were compared on the same calligrapher-isolated split: the 32-dimensional linear probe reached test AUC 0.793; ResNet18 with `layer4` unfrozen (approximately 8.4 M trainable parameters) reached 0.782; ShuffleNetV2-x0.5 (0.44 M) reached 0.807; MobileNetV3-small (0.98 M) reached 0.825; and the custom four-layer CNN (1.2 M) reached 0.810. Once the parameter count exceeded approximately 1 M with only 810 training images and up to roughly 90 images per calligrapher, the network tended to memorize calligrapher identity rather than stroke morphology. ResNet18 reached its lowest validation loss at epoch 2 and then overfit. With 0.44–1.2 M backbones, all three models exceeded the linear probe on `test_unseen` by 0.014–0.032. The conclusion is that lightweight deep learning is superior to both the linear probe and the larger model in this small-sample character-classification setting. A controlled shallow-freezing experiment (training only the final 40% of backbone stages; 0.82 M trainable parameters) reached val AUC 0.740 / test AUC 0.811, below full-parameter training at 0.801 / 0.822. Freezing shallow layers was therefore not beneficial; total effective capacity, rather than the freezing strategy alone, explains the result.

These results use the 32-dimensional bottleneck representation. Under the full-dimensional representation, scores were 0.05–0.15 lower because high-dimensional features contain many script-specific directions.

**Additional research value:**

- Inter-annotator agreement data (Gwet AC1 from 0.448 to 0.848) support research on which style terms can be communicated reliably.
- Controlled comparisons of interleaved and script-grouped annotation workflows support annotation-methodology research.

## 6. Uses Not Recommended

The data must not be used to train models intended to reproduce the handwriting of a specific calligrapher.

Staccato labels must not be used for quantitative analysis.

Axes without reported reliability must not be treated as reliable labels.

Pseudo-labels must not be cited as human labels; `source=pseudo` must remain attached to every such row.

The 220-character stroke-level batch must not be used for conclusions that depend on script-specific subsets, because most cells contain too few positive examples.

## 7. Known Biases and Limitations

1. **Script confounding.** Positive-class rates for Turn across the five scripts were 87%, 66%, 40%, 10%, and 0%; for Exposure they were 89%, 74%, 70%, 99%, and 100%. These axes are strongly tied to script at the corpus level. A low-dimensional bottleneck can mitigate but not remove this dependence; within-script AUC remains only approximately 0.58–0.62.
2. **Coverage.** Human annotations cover 1,312 / 6,818 characters, approximately **19.2%**, and only 256 characters have all eight axes. The remaining library scores are model predictions and must not be cited as human labels.
3. **Trade-off from expansion.** Balanced sampling substantially improved Linkage (0.575 → 0.694) and Spread (0.623 → 0.693), but cross-script Linkage performance declined (leave-one-script-out AUC 0.667 → 0.519). Adding within-script variation can increase reliance on script-specific cues; these are two sides of the same trade-off.
4. **Annotation protocol.** A 48-character controlled comparison showed that interleaved and grouped workflows had little effect on Turn (AC1 0.907), a larger effect on Weight (0.586), and an exception in seal script (five of ten Linkage judgements changed). Expansion rounds used the interleaved protocol.
5. **Form definition.** “Balanced/square form” served as the fallback category in the three-class Form annotation, with only 61.3% raw agreement. Those categorical labels have low reliability, so Form is instead represented by a continuous aspect ratio measured from the ink outline.
6. **Stroke-level labels.** “Long” and “square turn” agreed well with measurements; “thick” and “thin” did not validate (29% and 17%) and should not enter quantitative analysis.
7. **Script contamination of Tilt.** In the original labels, all 88 standard-script and 84 clerical-script characters were marked upright. A blind test of 20 characters found four slanted examples in standard script and two in clerical script. After re-annotation, overall Tilt AUC decreased from 0.660 to 0.622. The decrease came entirely from the newly measurable standard-script cell (0.547); prior running-script (0.717) and cursive-script (0.603) results were unchanged. Leave-one-script-out AUC of 0.553 is near chance, indicating that earlier scores partly exploited the shortcut “is this cursive?” Only labels produced after the v10 correction should be used for this axis.
8. **Resolution ceiling.** Distinguishing square from round turns requires strokes of approximately 25 px, whereas current strokes are only about 11 px wide and the signal-to-noise ratio is close to one. Turn AUC 0.618 and Ending AUC 0.596 may be near the ceiling for these images; a larger model is unlikely to resolve the limitation.
9. **Side-specific reliability of pseudo-labels.** When sampling the top 30% separately for each side, precision on the majority-class side was 0.91–1.00, but only 0.54–0.71 on the minority-class side (revealed tip 0.543, slanted 0.632, outward spread 0.617). Pseudo-labels cannot compensate for weak-axis minority classes.
10. **Uneven calligrapher coverage.** Some calligraphers contribute 180 images while others contribute only two.

## 8. Split

The three partitions are fully isolated by calligrapher, with no shared calligrapher:

| Split | Calligraphers | Samples | Purpose |
|---|---:|---:|---|
| train | 39 | 5,296 | Training |
| val | 5 | 715 | Hyperparameter selection |
| test_unseen | 5 | 807 | Generalization to unseen calligraphers |

The split file is `DATA/annotations/splits.csv`. Random character-level splitting is prohibited: if the same calligrapher appears on both sides, a model memorizes identity rather than style.

## 9. Maintenance

Version v0.9. Change history:

- **v0.9:** Controlled lightweight-backbone experiments. MobileNetV3-small (0.98 M) reached `test_unseen` AUC 0.813–0.825 over three runs (released weights: 0.813), ShuffleNetV2-x0.5 (0.44 M) reached 0.807, and a custom four-layer CNN (1.2 M) reached 0.810; all exceeded the linear probe at 0.793 and ResNet18 with `layer4` unfrozen at 0.782. The recommended baseline was changed to MobileNetV3-small. Semi-supervised self-training with high-confidence pseudo-labels after Platt calibration above 0.95 yielded test +0.009 and validation 0.000 and was rejected. Library-wide scores and the hierarchy table were switched to MobileNet (`predicted_scores_6818_v10.csv`). Human-source rows in the hierarchy table are now derived from `labels_master.csv`, fixing an older omission of round 4 that left 172 Tilt records at their pre-correction values. The source of Form was changed from “model” to “formula” because it is a parsed aspect ratio of the ink outline. A shallow-freezing control (0.82 M trainable parameters) reached val 0.740 / test 0.811, below full-parameter training at 0.801 / 0.822; freezing shallow layers was rejected. Section 5 was rewritten accordingly.
- **v0.8:** Tilt correction: 172 standard- and clerical-script images were re-annotated after a 20-image blind existence test confirmed systematic bias. Targeted sampling added 100 records (60 Exposure records retained; 40 Ending records were rolled back after cursive-script AUC fell from 0.603 to 0.526). Labels were consolidated into `labels_master.csv` (4,381 records / 1,064 images). The hierarchy table `full_library_hierarchy.csv` was added. Deep pseudo-labels and merged training tables were empirically ineffective and archived under `out/`, not released. Section 7 added limitations concerning resolution, script contamination, and side-specific pseudo-label reliability.
- **v0.7:** Added 400 active-learning annotations balanced by script. Linkage improved from 0.575 to 0.694 and Spread from 0.623 to 0.693, while cross-script Linkage degradation (0.667 → 0.519) was recorded. Library-wide scores were updated to v9 with status and confidence fields.
- **v0.6:** Removed outdated documentation and figures, unified the nine-axis pipeline, and corrected the Ending count to 346 records.
- **v0.3:** Initial release with 543 annotations and eight-axis scores.

Planned work: both shallow and deep pseudo-labelling were ineffective (deep version: val −0.030 / test −0.006) and will not be pursued further. Weak low-level axes will not be addressed solely by adding labels and await higher-resolution source images. This release contains only the dataset and baselines; it does not include a generation model.

## 10. File List and Validation

Released files are organized under `DATA/annotations/`, `DATA/scores/`, and `DATA/results/`:

| File | Rows | Contents |
|---|---:|---|
| `labels_master.csv` | 4,761 | Master human-annotation table; includes `y`, `value`, `source`, and `split` |
| `full_library_hierarchy.csv` | 6,818 | Dynasty → calligrapher → script → nine axes, with source and confidence |
| `splits.csv` | 6,818 | Calligrapher-isolated three-way split |
| `predicted_scores_6818_v9.csv` / `v10.csv` | 6,818 | v9 linear-probe baseline and **recommended v10 MobileNetV3-small baseline**, both with status and confidence |
| `expansion_labels_400.csv` | 400 | First three active-learning expansion rounds |
| `axes_labels.csv` / `axes_labels6.csv` / `form_labels.csv` / `end_axis_346.csv` | 544 / 496 / 496 / 346 | Four original annotation batches retained unchanged |
| `stroke_level_220.csv` | 220 | Stroke-level annotations (only “long” and “square turn” validated) |
| Original images | 6,832 | `hcsu/tie` 3,687 + `hcsu/bei` 3,145; 6,818 are listed in the manifest and 14 additional files are present on disk |

The validation script `out/validate_dataset.py` passed all checks on 2026-12-09:

- all 6,818 manifest images existed, with only the 14 known additional files on disk;
- label values were legal, no `(axis, image)` pair was duplicated, and every labelled image was in the manifest;
- 4,761 human records covered 1,312 images, matching the documentation;
- the `split` column had zero inconsistencies with `splits.csv`;
- the hierarchy table had 6,818 unique rows, all required columns, and human-source counts consistent with the annotations.

## 11. Reliability Review (2026-12-10)

`CODE/code/ac1_ci.py` recomputes Gwet's AC1 from item-level paired records (the historical `second_annotator/` working directory is not part of the minimal release) and uses 4,000 bootstrap resamples by item to obtain 95% intervals. Results are in `DATA/results/ac1_ci.csv`.

The protocol was unified to retain “indistinguishable” as a category, consistent with the main text. Under this protocol, Turn is .759.

Seven axes match the historical records digit for digit: Weight .515, Linkage .696, Density .582, Form .460, Tilt .714, Spread .640, and Turn .683 before protocol unification.

Exposure is .848 for the calibrated paired round (interval [.720, .925]); Staccato is .300 (interval [.082, .505]).

Ending has no two-reader paired data because that batch was annotated after the double-annotation set closed. No AC1 is therefore reported and its table entry remains empty.

Interval widths range from 0.21 to 0.45. Apart from Staccato, intervals overlap across axes. These data support the conclusion that an axis is broadly usable, but do not support a strict ranking among axes.

The three-protocol evaluation uses `labels_master` and is recomputed from `CODE/` with `python code/eval_axes.py`; its output corresponds to `DATA/results/eval_axes.csv`. `v9_eval.csv` predates round 4 and must not be mixed with the current evaluation.
