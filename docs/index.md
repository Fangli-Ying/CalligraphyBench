---
title: CalligraphyBench
---

# CalligraphyBench

> A Benchmark for Learning Chinese Calligraphy Style Attributes

**Submitted to:** The Web Conference 2027 (WWW '27), Resource Track

**Authors:** Yihai Sun, Aoxiang Zhou, Fangli Ying

**Affiliation:** East China University of Science and Technology

**Project Page:** https://fangli-ying.github.io/CalligraphyBench

**GitHub:** https://github.com/Fangli-Ying/CalligraphyBench

**Dataset Archive:** [Zenodo — 10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429)

---

## Abstract

Traditional Chinese calligraphy is described using a rich vocabulary of brushwork and structural attributes. However, the reliability and computational recoverability of these descriptive terms have received limited systematic evaluation.

We introduce **CalligraphyBench**, a character-level benchmark designed to investigate whether qualitative calligraphy attributes can be consistently annotated and recovered from character images. The resource contains 6,818 character images from 49 calligraphers across five scripts, with human annotations covering 1,312 characters and comprising 4,761 judgements.

We investigate ten annotation targets through three complementary criteria: inter-annotator agreement, cross-script transportability, and computational decodability. Eight attributes are included in the main AUC evaluation; Form is represented through direct measurement, while Staccato was retired following annotation experiments.

The main evaluation uses ResNet18 multi-crop representations, a 32-dimensional PCA bottleneck, and a linear probe. We evaluate the representations using within-script (WS), leave-one-calligrapher-out (LOCO), and leave-one-script-out (LOSO) protocols.

A key finding is the strong negative association between human annotation agreement and within-script computational performance (Spearman's ρ = −0.96 across seven attributes with both measurements). This demonstrates that consistent human judgements do not necessarily imply that an attribute can be reliably recovered from character images.

![CalligraphyBench: annotated examples and agreement–decodability analysis](assets/fig1.png)

*Figure 1. Annotated character examples and the relationship between inter-annotator agreement and within-script AUC.*

## 1. Dataset Overview

CalligraphyBench is built from character images originating from the HCSU corpus.

| Property | Description |
|---|---|
| Corpus images | 6,818 |
| Image resolution | 256 × 256 pixels |
| Calligraphers | 49 |
| Scripts | 5 |
| Annotated characters | 1,312 |
| Human judgements | 4,761 |
| Annotation coverage | 19.2% |

The five scripts are running, cursive, standard, clerical, and seal.

The ten annotation targets cover different aspects of calligraphic appearance:

- **Evaluated attributes:** Turn, Weight, Linkage, Density, Exposure, Tilt, Spread, and Ending.
- **Additional targets:** Form, represented through a winsorised width-to-height ratio, and Staccato, which was retired.

Each categorical annotation also provided a third option for cases that could not be judged reliably.

## 2. Main Results: Attribute Measurability

The benchmark assesses each evaluated attribute using three complementary criteria:

1. Inter-annotator agreement, measured by Gwet's AC1.
2. Cross-script transportability, measured using Δ and η².
3. Computational decodability, measured using within-script AUC.

### Main evaluation results

| Attribute | n | AC1 | LOCO | LOSO | WS-AUC | Δ | η² | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Weight | 558 | .515 | .913 | .882 | **.796** | .031 | .088 | Computable |
| Density | 493 | .582 | .822 | .806 | **.715** | .016 | .059 | Computable |
| Spread | 673 | .640 | .758 | .724 | **.693** | .034 | .148 | Computable |
| Linkage | 758 | .696 | .798 | .546 | .693 | .252 | .538 | Within-script only |
| Turn | 580 | .759 | .816 | .623 | .618 | .193 | .448 | Within-script only |
| Tilt | 598 | .714 | .737 | .539 | .606 | .198 | .317 | Within-script only |
| Ending | 461 | — | .721 | .602 | .627 | .119 | .405 | Moderate |
| Exposure | 640 | .848 | .805 | .721 | .582 | .084 | .497 | Weak |

The operational thresholds used for interpretation are:

- Agreement: AC1 ≥ 0.50.
- Transportability: Δ ≤ 0.05 and η² ≤ 0.15.
- Decodability: WS-AUC ≥ 0.60.

Both transportability conditions must be satisfied. An attribute meeting the agreement and decodability thresholds but failing transportability is considered suitable only within a known script.

Here, Δ = LOCO − LOSO, and η² represents the proportion of score variance associated with script identity.

The results distinguish attributes that support cross-script use from those whose interpretation is more dependent on the script.

## 3. Inter-Annotator Reliability

Gwet's AC1 estimates and 95% bootstrap confidence intervals are reported for 80 paired judgements per attribute.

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

Ending has no available reliability estimate because its annotation was conducted after the double-annotation set had been completed.

**Reliability data limitation:** The public repository includes the primary reader's blind re-annotation file (`relabel_blind_80.csv`). The separate second-reader source files used to calculate the reported AC1 estimates are not included in the public release. Consequently, these estimates cannot currently be independently recomputed using only the released annotation files.

Form and Staccato are reported here as additional annotation targets, not as part of the eight-attribute AUC evaluation.

## 4. Dataset Splits

The dataset uses calligrapher-isolated splits to evaluate generalization to previously unseen calligraphers.

| Split | Calligraphers | Characters |
|---|---:|---:|
| Training | 39 | 5,296 |
| Validation | 5 | 715 |
| Test | 5 | 807 |
| **Total** | **49** | **6,818** |

This partitioning prevents the same calligrapher from appearing across training, validation, and test sets.

## 5. Features and Evaluation

The repository provides several precomputed visual representations:

- 20 geometric descriptors.
- 512-dimensional Histogram of Oriented Gradients (HOG) features.
- 1,536-dimensional ResNet18 multi-crop representations.

The main evaluation uses the ResNet18 representations, reduced to 32 dimensions using PCA before linear probing.

Three protocols are used:

- **WS:** Within-script evaluation.
- **LOCO:** Leave-one-calligrapher-out evaluation.
- **LOSO:** Leave-one-script-out evaluation.

Separately, the released MobileNetV3-small model provides library-wide per-character prediction scores. These predictions are distinct from the linear-probe results reported in the main evaluation.

## 6. Download and Reproducibility

The complete project dataset and associated resources are available in the public GitHub repository.

| Resource | Location |
|---|---|
| Character images | `DATA/corpus/` |
| Master annotations | `DATA/annotations/labels_master.csv` |
| Wide annotation table | `DATA/annotations/labels_wide.csv` |
| Dataset splits | `DATA/annotations/splits.csv` |
| Full hierarchy | `DATA/annotations/full_library_hierarchy.csv` |
| Prediction scores | `DATA/scores/predicted_scores_6818_v10.csv` |
| Evaluation results | `DATA/results/` |
| Derived features | `DATA/derived/` |
| Evaluation scripts | `CODE/code/` |
| Character browser | `demo/index.html` |

The repository includes all 6,818 corpus images used in this project, not only the 1,312 human-annotated characters.

### Reproducing the main evaluation

Install the required packages:

```bash
pip install numpy scipy pillow
```

Linux / macOS:

```bash
cd CODE
DATA_DIR=../DATA/annotations \
DERIVED_DIR=../DATA/derived \
python code/eval_axes.py
```

Windows PowerShell:

```powershell
cd CODE
$env:DATA_DIR="..\DATA\annotations"
$env:DERIVED_DIR="..\DATA\derived"
python code\eval_axes.py
```

The script generates `eval_axes.csv` in the annotation directory. Its results correspond to the released evaluation table in `DATA/results/eval_axes.csv`.

For file-integrity verification, run the following command from the repository root:

```bash
sha256sum -c CHECKSUMS.sha256
```

## 7. Licensing and Ethics

The resource uses separate licences for data and software:

- **Original HCSU images:** CC BY-NC 4.0, subject to the upstream licence terms.
- **Project annotations and derived materials:** CC BY-NC 4.0.
- **Source code:** MIT License.

The non-commercial restriction applies to materials released under CC BY-NC 4.0. Commercial use requires permission from the relevant rights holders.

The corpus consists of historical calligraphy works and does not involve experimental human-subject data. Its composition inherits the source corpus's bias toward canonical literati calligraphy, particularly pre-modern male calligraphers.

The resource is not intended for attributing historical works to individual calligraphers or generating forgeries.

For further details, consult the [Datasheet](../DOCUMENTATION/DATASHEET.md), [Codebook](../DOCUMENTATION/CODEBOOK.md), and [License Information](../DOCUMENTATION/LICENSE.md).

## 8. Citation and Access

**GitHub repository:** https://github.com/Fangli-Ying/CalligraphyBench

**Zenodo concept DOI:** [10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429)

The concept DOI resolves to the latest published Zenodo version. For citation of a specific release, use its version-specific DOI.

The formal conference proceedings citation and ACM DOI should be added once publication details are officially available.

