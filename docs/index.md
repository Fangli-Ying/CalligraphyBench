---
title: CalligraphyBench
---

<div class="project-intro">
  <p class="eyebrow">The Web Conference 2027 · Resource Track</p>
  <p class="project-lead">A character-level benchmark for evaluating the reliability, cross-script transportability, and visual recoverability of Chinese calligraphy style attributes.</p>
  <p><strong>Authors:</strong> Yihai Sun, Aoxiang Zhou, Fangli Ying</p>
  <p><strong>Affiliation:</strong> East China University of Science and Technology</p>
  <div class="project-links">
    <a href="https://github.com/Fangli-Ying/CalligraphyBench">GitHub repository</a>
    <a href="https://doi.org/10.5281/zenodo.25406429">Zenodo archive</a>
    <a href="https://github.com/Fangli-Ying/CalligraphyBench/tree/main/demo">Dataset browser</a>
  </div>
</div>

<div class="page-nav">
  <a href="#overview">Overview</a>
  <a href="#dataset">Dataset</a>
  <a href="#results">Main results</a>
  <a href="#reliability">Reliability</a>
  <a href="#method">Method</a>
  <a href="#access">Access</a>
</div>

## Overview

Traditional Chinese calligraphy is described using a rich vocabulary of brushwork and structural attributes. Terms such as *square*, *round*, *heavy*, and *connected* are widely used in calligraphy analysis, yet their reliability as character-level labels and their recoverability from images have received limited systematic evaluation.

**CalligraphyBench** investigates whether these qualitative attributes can be annotated consistently, compared across scripts, and identified from individual character images. The resource is built from 6,818 character images originating from the HCSU corpus. Human annotations cover 1,312 characters and comprise 4,761 character–attribute judgements.

Ten annotation targets were explored. Eight binary attributes are included in the main predictive evaluation; Form is represented by a winsorised width-to-height measurement, and Staccato was retired following annotation experiments.

The benchmark examines three complementary properties:

1. **Annotation reliability**, measured using Gwet's AC1.
2. **Cross-script transportability**, assessed using the difference between LOCO and LOSO performance and the proportion of score variance associated with script.
3. **Visual decodability**, evaluated using within-script prediction performance.

A central finding is an inverse association between annotation agreement and computational performance: across the seven evaluated attributes with available AC1 estimates, Spearman's rank correlation is approximately **−0.96**. Consistent human judgements therefore do not necessarily imply that an attribute is readily recoverable from character images.

![CalligraphyBench: annotated examples and agreement–decodability analysis](assets/fig1.png)

*Figure 1. Representative attribute annotations and the relationship between inter-annotator agreement and within-script AUC.*

## Dataset at a glance

<div class="stats-grid">
  <div class="stat-card"><span class="stat-value">6,818</span><span class="stat-label">Character images</span></div>
  <div class="stat-card"><span class="stat-value">49</span><span class="stat-label">Calligraphers</span></div>
  <div class="stat-card"><span class="stat-value">5</span><span class="stat-label">Scripts</span></div>
  <div class="stat-card"><span class="stat-value">1,312</span><span class="stat-label">Annotated characters</span></div>
  <div class="stat-card"><span class="stat-value">4,761</span><span class="stat-label">Human judgements</span></div>
  <div class="stat-card"><span class="stat-value">19.2%</span><span class="stat-label">Annotation coverage</span></div>
</div>

The images are distributed at their original 256 × 256 resolution. The five scripts are running, cursive, standard, clerical, and seal. The corpus contains 3,683 *tie* (inscription rubbings) and 3,135 *bei* (stone inscriptions).

The eight evaluated attributes are **Turn, Weight, Linkage, Density, Exposure, Tilt, Spread,** and **Ending**. The additional targets are **Form**, converted to a winsorised width-to-height ratio, and **Staccato**, which was not retained in the final evaluation. Categorical annotation also included a third **Cannot judge** option.

## Main results

The main evaluation reports three grouped protocols:

- **WS — Within-script:** evaluation within each script, holding out calligraphers.
- **LOCO — Leave-one-calligrapher-out:** evaluation on calligraphers excluded from the corresponding training fold.
- **LOSO — Leave-one-script-out:** evaluation on a script excluded from the corresponding training fold.

| Attribute | n | AC1 | LOCO | LOSO | WS-AUC† | Δ | η² | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Weight | 558 | .515 | .913 | .882 | **.796** | .031 | .088 | Computable |
| Density | 493 | .582 | .822 | .806 | **.715** | .016 | .059 | Computable |
| Spread | 673 | .640 | .758 | .724 | **.693** | .034 | .148 | Computable |
| Linkage | 758 | .696 | .798 | .546 | .693 | .252 | .538 | Within-script only |
| Turn | 580 | .759 | .816 | .623 | .618 | .193 | .448 | Within-script only |
| Tilt | 598 | .714 | .737 | .539 | .606 | .198 | .317 | Within-script only |
| Ending | 461 | — | .721 | .602 | .627 | .119 | .405 | Moderate |
| Exposure | 640 | .848 | .805 | .721 | .582 | .084 | .497 | Weak |

The benchmark uses the following operational thresholds:

| Criterion | Threshold |
|---|---|
| Inter-annotator agreement | AC1 ≥ 0.50 |
| Cross-script transportability | Δ ≤ 0.05 and η² ≤ 0.15 |
| Within-script decodability | WS-AUC ≥ 0.60 |

Both transportability conditions must be satisfied. An attribute that meets the agreement and decodability thresholds but fails transportability is interpreted as suitable only within a known script. An attribute that fails the decodability threshold is classified as weak. Ending is classified as moderate because an AC1 estimate is unavailable.

Here, **Δ = LOCO − LOSO**, and **η²** is the proportion of score variance associated with script identity. The sample count *n* refers to binary judgements used in the predictive evaluation; Cannot-judge responses are not treated as negative labels.

<small>† WS-AUC values use the orientation-corrected calculation reported by the evaluation script: max(AUC, 1 − AUC). They represent direction-invariant separability rather than AUC under a fixed score polarity.</small>

## Annotation reliability

Inter-annotator agreement is reported using Gwet's AC1 with 95% bootstrap confidence intervals. The released summary contains 80 paired samples for each listed target.

| Attribute | AC1 | 95% Bootstrap CI |
|---|---:|---|
| Weight | .515 | [.322, .702] |
| Density | .582 | [.396, .753] |
| Spread | .640 | [.457, .794] |
| Linkage | .696 | [.534, .845] |
| Turn | .759 | [.550, .845] |
| Tilt | .714 | [.555, .850] |
| Exposure | .848 | [.720, .925] |
| Form | .460 | [.297, .611] |
| Staccato | .300 | [.082, .505] |

Ending has no AC1 estimate because it was annotated after the double-annotation set had been completed. Form and Staccato are additional annotation targets and are not part of the eight-attribute AUC evaluation.

<div class="note">
  <strong>Release limitation.</strong> The public repository includes the primary reader's blind re-annotation file (<code>relabel_blind_80.csv</code>), but does not include the separate second-reader source records used to calculate the reported AC1 estimates. The published estimates therefore cannot be independently recomputed from the released annotation files alone.
</div>

## Dataset splits and features

The dataset uses calligrapher-isolated partitions:

| Split | Calligraphers | Characters |
|---|---:|---:|
| Training | 39 | 5,296 |
| Validation | 5 | 715 |
| Test | 5 | 807 |
| **Total** | **49** | **6,818** |

No calligrapher is shared across the training, validation, and test partitions.

The repository provides three types of precomputed visual features:

- **20 geometric descriptors**
- **512-dimensional Histogram of Oriented Gradients (HOG) features**
- **1,536-dimensional ResNet18 multi-crop representations**

The main evaluation standardizes the ResNet18 representations, reduces them to 32 dimensions using PCA, and applies a linear probe. The separately released MobileNetV3-small scores provide library-wide per-character predictions; they are distinct from the linear-probe results in the main evaluation.

## Methodological notes

The current evaluation implementation fits feature standardization and the 32-dimensional PCA projection once using the complete set of 6,818 feature vectors, before the grouped prediction folds are evaluated. Consequently, held-out feature vectors contribute to the unsupervised PCA transformation, although their labels are excluded from the corresponding linear-probe training fold. The LOCO and LOSO results should therefore be interpreted as grouped evaluation with a shared, transductive feature transformation, rather than as a fully inductive pipeline in which held-out feature vectors are unseen during representation fitting.

The reported AUC is orientation-corrected as max(AUC, 1 − AUC). This makes the reported score independent of the direction of the model output, but it differs from conventional AUC with a fixed positive-score orientation. These implementation details should be considered when comparing the results with other benchmarks.

## Data access and reproducibility

The complete dataset and project resources are publicly available:

| Resource | Repository location |
|---|---|
| Character images | `DATA/corpus/` |
| Master annotations | `DATA/annotations/labels_master.csv` |
| Wide annotation table | `DATA/annotations/labels_wide.csv` |
| Dataset splits | `DATA/annotations/splits.csv` |
| Full annotation hierarchy | `DATA/annotations/full_library_hierarchy.csv` |
| Library-wide prediction scores | `DATA/scores/predicted_scores_6818_v10.csv` |
| Evaluation results | `DATA/results/` |
| Derived features | `DATA/derived/` |
| Evaluation scripts | `CODE/code/` |
| Character browser source | `demo/` |

The repository includes all 6,818 corpus images, not only the 1,312 human-annotated characters.

### Reproducing the main evaluation

The main evaluation script requires NumPy:

```bash
pip install numpy
```

**Linux / macOS**

```bash
cd CODE
DATA_DIR=../DATA/annotations \
DERIVED_DIR=../DATA/derived \
python code/eval_axes.py
```

**Windows PowerShell**

```powershell
cd CODE
$env:DATA_DIR = "..\DATA\annotations"
$env:DERIVED_DIR = "..\DATA\derived"
python code\eval_axes.py
```

The script writes `eval_axes.csv` to the directory specified by `DATA_DIR`. Its rows and rounded values can be compared with the released result at `DATA/results/eval_axes.csv`.

To verify file integrity from the repository root, run:

```bash
sha256sum -c CHECKSUMS.sha256
```

## Licensing and responsible use

The project uses separate licences for data and software:

- **Original HCSU images:** CC BY-NC 4.0, subject to the upstream attribution and non-commercial terms.
- **Project annotations and derived materials:** CC BY-NC 4.0.
- **Source code:** MIT License.

The image corpus remains subject to the HCSU licence. Commercial use of materials covered by CC BY-NC 4.0 requires permission from the relevant rights holders or an appropriately licensed alternative.

The corpus consists of historical calligraphy works; no experimental participant dataset is included. The resource nevertheless contains annotations produced by human readers. Its coverage inherits the source corpus's emphasis on canonical literati calligraphy and pre-modern male calligraphers. The dataset should not be used to attribute historical works to individual calligraphers or to generate forgeries.

For details, see the [Datasheet](../DOCUMENTATION/DATASHEET.md), [Codebook](../DOCUMENTATION/CODEBOOK.md), [Data Index](../DOCUMENTATION/DATA_INDEX.md), and [License Information](../DOCUMENTATION/LICENSE.md).

## Citation and project links

**GitHub:** [Fangli-Ying/CalligraphyBench](https://github.com/Fangli-Ying/CalligraphyBench)

**Zenodo concept DOI:** [10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429)

The concept DOI resolves to the latest published Zenodo version. Use the version-specific DOI when citing a particular release. Add the formal conference proceedings citation and ACM DOI only when those publication details are officially available.
