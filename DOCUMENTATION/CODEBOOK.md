# CalligraphyBench Codebook

This codebook defines the eight evaluated calligraphy style attributes, their annotation categories, and the criteria used to assess annotation reliability and computational decodability.

## 1. Evaluated Style Attributes

| Attribute | Positive category | Negative category | Judgements (n) | Positive rate |
|---|---|---|---:|---:|
| Turn | Square (方折) | Round (圆转) | 580 | 37.8% |
| Weight | Heavy (厚重) | Light (轻灵) | 558 | 63.8% |
| Linkage | Connected (连绵) | Broken (断笔) | 758 | 37.6% |
| Density | Compact (紧密) | Sparse (疏朗) | 493 | 55.4% |
| Exposure | Concealed (藏锋) | Exposed (露锋) | 640 | 81.4% |
| Tilt | Slanted (欹侧) | Upright (平正) | 598 | 22.2% |
| Spread | Outward (外拓) | Inward (内敛) | 673 | 29.4% |
| Ending | Pointed (出锋) | Returned (回锋) | 461 | 19.5% |

Positive and negative categories indicate annotation directions, not aesthetic preferences. The positive rate represents the proportion of binary judgements assigned to the positive category.

## 2. Annotation Options

In addition to the two binary categories, annotators could select **Cannot judge** when an attribute could not be determined from the character image.

These responses are excluded from binary predictive scoring but retained in the inter-annotator agreement computation. They must not be treated as negative labels. Cannot-judge responses account for approximately 0.4–3.5% of judgements per attribute and 1–20% per annotator.

## 3. Additional Annotation Targets

**Form:** Initially annotated using three categories (square, elongated, and flat). The default bucket accounted for approximately 79% of judgements, and the categorical labels were subsequently replaced by a winsorised width-to-height ratio.

**Staccato:** Annotated across three rounds but excluded from the final evaluated attributes (Gwet's AC1 = 0.300).

## 4. Evaluation Criteria

Three criteria are used to assess the suitability of each attribute.

| Criterion | Measure | Threshold |
|---|---|---|
| Inter-annotator agreement | Gwet's AC1 | ≥ 0.50 |
| Cross-script transportability | Δ and η² | Δ ≤ 0.05 and η² ≤ 0.15 |
| Computational decodability | Within-script AUC | ≥ 0.60 |

Both transportability conditions must be satisfied.

An attribute that passes the agreement and decodability criteria but fails transportability is considered suitable only within a known script. Attributes failing decodability are classified as weak, while those without an available AC1 estimate receive a moderate interpretation in the benchmark's reporting scheme.

## 5. Annotation Schema

The authoritative long-format annotation file is:

`DATA/annotations/labels_master.csv`

Each row represents one character–attribute judgement.

| Field | Description |
|---|---|
| `axis` | Style attribute |
| `work_id` | Source work identifier |
| `file` | Character image filename |
| `y` | Binary label: 1 (positive), 0 (negative) |
| `value` | Chinese annotation value |
| `source` | Annotation batch identifier |
| `split` | Dataset split |
| `script` | Calligraphic script |
| `carrier` | Carrier metadata |
| `calligrapher` | Calligrapher identifier |

A machine-readable version of the attribute definitions and annotation counts is available in `DATA/results/codebook.json`.

## 6. Related Documentation

- [Dataset Index](DATA_INDEX.md)
- [Dataset Datasheet](DATASHEET.md)
- [Data Statement](DATA_STATEMENT.md)
- [License Information](LICENSE.md)
- [Main Repository README](../README.md)
