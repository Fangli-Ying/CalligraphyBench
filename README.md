# CalligraphyBench — Research Dataset and Benchmark

CalligraphyBench is a character-level resource for investigating whether traditional Chinese calligraphy style terms can be consistently annotated and computationally identified from individual character images.

Submitted to the Resource Track of The Web Conference 2027 (WWW '27).

**Licensing:** CC BY-NC 4.0 for data and annotations; MIT for code. See [LICENSE.md](LICENSE.md).

---

## End-to-End Overview

![CalligraphyBench end-to-end pipeline](DOCUMENTATION/figures/calligraphybench_pipeline_overview.png)

The overview illustrates how character images, human annotations, visual features, model predictions, and benchmark evaluations relate to one another. The main evaluation uses ResNet18 multi-crop representations, reduced to 32 dimensions before linear probing. Separately released MobileNetV3-small scores provide per-character predictions. Additional HOG and geometric descriptors are distributed as supplementary features. Stroke count and component count are image-processing proxies rather than philological measurements.

## 1. Dataset Contents

| Path | Contents |
|---|---|
| `DATA/corpus/` | 6,818 glyph images (256 × 256 PNG) from HCSU (CC BY-NC 4.0), organized by carrier, calligrapher, script, and character. |
| `DATA/annotations/labels_master.csv` | **Authoritative annotation file:** 4,761 human judgements across eight evaluated attributes and 1,312 characters. One row per character–attribute pair. |
| `DATA/annotations/labels_wide.csv` | Wide-format representation of the same judgements, with one row per character and attribute-specific values, labels, and source information. |
| `DATA/annotations/full_library_hierarchy.csv` | All 6,818 characters, including metadata, nine attribute values, source information (human, model, or formula), and confidence fields. |
| `DATA/annotations/hierarchy_labelled.csv` | The 1,312 characters containing at least one human judgement. |
| `DATA/annotations/splits.csv` | Calligrapher-isolated dataset split: 5,296 / 715 / 807 characters, covering 39 / 5 / 5 calligraphers. |
| `DATA/scores/predicted_scores_6818_v10.csv` | Per-character predictions from MobileNetV3-small, including attribute-specific status and confidence information. |
| `DATA/results/eval_axes.csv` | AUC results for leave-one-calligrapher-out (LOCO), leave-one-script-out (LOSO), and within-script evaluation. |
| `DATA/results/ac1_ci.csv` | Inter-annotator agreement measured using Gwet's AC1, with bootstrap confidence intervals. |
| `DATA/results/script_composition.csv` | Attribute-specific script composition, proportions, and eta-squared statistics. |
| `DATA/derived/` | Precomputed visual representations, including geometric descriptors, HOG features, and ResNet18 multi-crop features used in the evaluation. |
| `DOCUMENTATION/` | Dataset datasheet, data index, codebook, data statement, figures, licence information, and translated historical documentation. The `original_zh/` directory retains the original project structure and annotation instrument. |
| `CODE/` | Scripts for evaluation, annotation processing, agreement analysis, and demo generation. |
| `demo/` | Bilingual character browser with released scores and links to the corresponding corpus images. |

For a complete description of the release, see the [CFP compliance map](CFP_COMPLIANCE.md).

## 2. Data Access

- **GitHub repository:** https://github.com/Fangli-Ying/CalligraphyBench
- **Zenodo archive:** [10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429)

The Zenodo concept DOI resolves to the latest published version, while each published release has its own version-specific DOI.

The complete dataset is available in the repository under `DATA/`. No registration, access request, or credentialing is required.

## 3. Licensing

The release uses separate licences for data and software:

- **Original images:** HCSU-derived images are redistributed under CC BY-NC 4.0, subject to the upstream attribution and non-commercial terms.
- **Annotations and derived materials:** Released under CC BY-NC 4.0.
- **Source code:** Released under the MIT License.

Users must acknowledge the original HCSU source and cite CalligraphyBench when reusing the dataset.

The non-commercial restriction applies to the redistributed image corpus. Commercial applications, including commercial font-development pipelines, require an appropriately licensed image source or permission from the relevant rights holder.

See [LICENSE.md](LICENSE.md) and [ACCESS_AND_LICENSE.md](ACCESS_AND_LICENSE.md) for further details.

## 4. Intended Users and Applications

CalligraphyBench is intended for researchers and developers working with character-level visual analysis, calligraphy documentation, and dataset evaluation.

Potential applications include:

1. **Research and visual analysis:** Studying individual brushwork attributes and evaluating their consistency across calligraphic scripts.
2. **Cultural-heritage archives:** Organizing historical calligraphy collections using character-level visual attributes alongside calligrapher and script information.
3. **Dataset development:** Assessing annotation reliability and computational recoverability before adopting calligraphy style labels in downstream research.

The evaluation results distinguish attributes that support cross-script comparison from those that are more appropriately interpreted within a known script. They do not, by themselves, establish downstream image-generation or editing performance.

## 5. Reproducing the Evaluation Results

The main evaluation uses ResNet18 multi-crop features, a 32-dimensional PCA bottleneck, and a linear probe under three evaluation protocols:

- Leave-one-calligrapher-out (LOCO)
- Leave-one-script-out (LOSO)
- Within-script evaluation (WS)

The released derived features allow researchers to reproduce the evaluation without repeating the upstream feature-extraction process.

### Requirements

```bash
pip install numpy scipy pillow
```

### Linux / macOS

```bash
cd CODE
DATA_DIR=../DATA/annotations \
DERIVED_DIR=../DATA/derived \
python code/eval_axes.py
```

### Windows PowerShell

```powershell
cd CODE
$env:DATA_DIR="..\DATA\annotations"
$env:DERIVED_DIR="..\DATA\derived"
python code\eval_axes.py
```

The script generates `eval_axes.csv` in the specified annotation directory. Its rows and rounded values correspond to the released evaluation results in `DATA/results/eval_axes.csv`.

## 6. Important Notes for Dataset Users

Three details are important when working with the released annotations and results.

1. **Missing annotations are not negative labels.** A blank or absent row indicates that the corresponding attribute was not annotated for that character. Analyses should use the available annotation subset for each attribute. An inner join across all eight attributes retains only the 256 characters annotated for every attribute.

2. **Human and model-generated values are distinguished.** The `_source` fields in the hierarchy table identify the origin of each value. The main benchmark evaluation uses a linear probe on the ResNet18-based representation, whereas the separately released library-wide predictions are generated using MobileNetV3-small.

3. **Annotation agreement and computational recoverability measure different properties.** Their rankings are not interchangeable. Across the seven attributes with both measurements, the reported Spearman correlation is −0.96. This finding highlights the importance of assessing annotation reliability separately from image-based prediction performance.

Consult the [Codebook](DOCUMENTATION/CODEBOOK.md) and [Datasheet](DOCUMENTATION/DATASHEET.md) before using the annotations.

## 7. Data Integrity

`CHECKSUMS.sha256` contains checksums for the released files. To verify file integrity, run the following command from the repository root:

```bash
sha256sum -c CHECKSUMS.sha256
```

## 8. Citation

For academic use, cite the published Zenodo release using its version-specific DOI and follow the citation information provided in `CITATION.cff` or the repository metadata.

The manuscript source and compiled paper PDF are not included in this data and code release.

