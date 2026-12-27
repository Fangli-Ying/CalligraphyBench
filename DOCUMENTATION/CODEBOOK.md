
# CalligraphyBench Codebook

## 1. Overview

This codebook describes the eight Chinese calligraphy style attributes evaluated in CalligraphyBench, their annotation categories, label distributions, and interpretation criteria.

Each attribute is represented by a binary judgement describing one aspect of a character's visual brushwork. The positive and negative categories define the two opposing annotation directions for each attribute.

The codebook also documents the treatment of uncertain annotations, attributes excluded from the final evaluation, and the criteria used to interpret annotation reliability and computational recoverability.

## 2. Evaluated Style Attributes

The benchmark evaluates eight style attributes.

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

The positive and negative categories represent annotation directions rather than universally preferred or aesthetically superior styles.

The reported positive rate indicates the proportion of judgements assigned to the positive category. The attribute-specific counts and rates are retained as reported in the released annotation summary.

## 3. Annotation Options and Uncertain Cases

In addition to the two binary categories, annotators could explicitly select a third option: **Cannot judge**.

This option represents cases in which the relevant visual characteristic could not be determined with sufficient confidence.

These responses are handled differently from negative annotations:

- Cannot-judge responses are excluded from binary predictive scoring.
- They are retained in the inter-annotator agreement computation.
- They must not be interpreted as negative labels or converted into binary negatives.

Cannot-judge responses account for approximately 0.4–3.5% of judgements per attribute and 1–20% per annotator.

This distinction is important when reproducing the benchmark or constructing new training datasets.

## 4. Additional Annotated Attributes

Two additional attributes were explored during annotation but are not included among the eight final evaluated attributes.

### 4.1 Form

Form was initially annotated using three categories:

- Square
- Elongated
- Flat

A default category accounted for approximately 79% of judgements. The categorical annotation was subsequently replaced by a winsorised width-to-height ratio.

### 4.2 Staccato

Staccato was annotated across three rounds but was not retained in the final evaluated attribute set.

Its inter-annotator agreement was low (Gwet's AC1 = 0.300), providing insufficient support for its inclusion as a reliable benchmark attribute.

## 5. Evaluation and Interpretation Criteria

The benchmark uses three criteria to assess the suitability of each style attribute.

### 5.1 Inter-Annotator Agreement

Agreement is measured using Gwet's AC1.

The operational threshold is:

**Gwet's AC1 ≥ 0.50**

This criterion assesses whether annotators provide sufficiently consistent judgements for an attribute.

### 5.2 Cross-Script Transportability

Transportability evaluates whether an attribute maintains comparable annotation behaviour across different calligraphic scripts.

The operational criteria are:

- Delta (Δ) ≤ 0.05
- Eta-squared (η²) ≤ 0.15

Both conditions must be satisfied for an attribute to pass the transportability criterion.

### 5.3 Computational Decodability

Computational decodability measures whether visual features can predict the annotated attribute within a known script.

The operational threshold is:

**Within-script AUC ≥ 0.60**

This criterion evaluates whether the attribute contains recoverable visual information under the within-script evaluation protocol.

### 5.4 Interpretation Rules

The three criteria are used jointly to interpret the suitability of each attribute.

- An attribute satisfying the agreement and decodability criteria but failing transportability is considered suitable only within a known script.
- An attribute failing the decodability criterion is considered weak under the controlled evaluation protocol.
- An attribute without an available AC1 estimate is assigned a moderate interpretation in the benchmark's reporting scheme.

These thresholds represent the operational criteria used in CalligraphyBench and should be interpreted in the context of its evaluation protocols.

## 6. Data Location and Annotation Schema

The authoritative long-format annotation file is:

`DATA/annotations/labels_master.csv`

Each row represents one character–attribute judgement.

The released schema includes the following fields:

| Field | Description |
|---|---|
| `axis` | Evaluated calligraphy style attribute |
| `work_id` | Identifier of the source work |
| `file` | Associated character image file |
| `y` | Binary annotation value (0 or 1) |
| `value` | Corresponding Chinese annotation value |
| `source` | Annotation source or batch identifier |
| `split` | Assigned dataset split |
| `script` | Calligraphic script category |
| `carrier` | Carrier-related metadata |
| `calligrapher` | Identifier of the calligrapher |

The exact numerical polarity of `y` should be interpreted using the released annotation mapping. The semantic positive and negative directions are defined in Section 2.

### Machine-Readable Codebook

A machine-readable version of the attribute definitions and annotation counts is provided at:

`DATA/results/codebook.json`

This file can be used by researchers and data-processing pipelines that require structured access to the benchmark's attribute metadata.

## 7. Recommended Usage

Researchers using CalligraphyBench should observe the following guidelines:

1. Preserve the distinction between positive, negative, and cannot-judge annotations.
2. Do not convert missing or unannotated values into negative labels.
3. Use the attribute-specific annotation subsets when calculating predictive performance.
4. Consider the script composition and evaluation protocol when interpreting model performance.
5. Distinguish inter-annotator agreement from computational decodability.
6. Consult the dataset index and datasheet for additional information about data organization, provenance, and limitations.

## 8. Related Documentation

- [Dataset Index](DATA_INDEX.md)
- [Dataset Datasheet](DATASHEET.md)
- [Data Statement](DATA_STATEMENT.md)
- [License Information](LICENSE.md)
- [Main Repository README](../README.md)
