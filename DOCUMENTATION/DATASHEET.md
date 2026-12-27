# Datasheet — CalligraphyBench

Following the structure of *Datasheets for Datasets* (Gebru et al.).

## Motivation

Calligraphy criticism describes brushwork using a compact vocabulary: a stroke turns squarely or roundly, appears heavy or light, and ends with a return or a pointed finish. These terms are used by archives, teachers, and increasingly by CJK font-development pipelines, often as if their meanings were well established. However, to our knowledge, no public resource systematically examines whether these terms can be used reliably as labels: whether annotators agree on them, whether judgements reflect character-level properties across scripts, and whether the corresponding attributes can be recovered from images.

CalligraphyBench investigates these questions for ten annotation targets. Eight are included in the AUC evaluation, Form is represented through direct measurement, and Staccato was retired.

## Composition

| Item | Size | Notes |
|---|---|---|
| Corpus images | 6,818 characters × 256 × 256 PNG | 49 calligraphers, 5 scripts; 3,683 tie (rubbings of inscriptions) and 3,135 bei (stone inscriptions) |
| Annotated characters | 1,312 (19.2% of the corpus) | 256 carry all eight evaluated terms; 651 carry one |
| Human judgements | 4,761 | One row per character × attribute; `DATA/annotations/labels_master.csv` |
| Scripts | Running: 2,242; cursive: 1,708; standard: 1,799; clerical: 712; seal: 357 | Calligrapher coverage is uneven across scripts |
| Splits | 5,296 / 715 / 807 characters | Calligrapher-isolated: 39 / 5 / 5 calligraphers |
| Reliability probes | 80 characters | Blind re-annotation by the primary reader and independent annotation by a second reader |

The ten annotation targets are Turn (square/round), Weight (heavy/light), Linkage (connected/broken), Density (compact/sparse), Exposure (concealed/exposed), Tilt (slanted/upright), Spread (outward/inward), Ending (pointed/returned), Form (converted to a winsorised width-to-height ratio), and Staccato (retired).

## Collection Process

Annotation was performed character by character using a custom tool. The calligrapher and script metadata were hidden from the annotator. Each item offered two categories and a third, explicit "cannot judge" option. The annotation instrument is a written guideline document containing exemplars and boundary cases (`original_zh/书法笔法属性标注规范.docx`). The annotation criteria were refined across rounds to clarify ambiguous cases.

The annotation process comprised four rounds followed by a final expansion round, covering 1,312 characters in total.

## Preprocessing

No additional preprocessing or re-cropping was applied to the released HCSU images; all images retain their native 256 × 256 resolution.

Twenty geometric descriptors, 512-dimensional HOG features, and 1,536-dimensional ResNet18 multi-crop representations are provided in `DATA/derived/`. The main AUC evaluation uses the ResNet18 representations, reduced to a 32-dimensional PCA representation. HOG and geometric descriptors are provided as additional visual features.

## Uses

- Per-character style constraints in research and archival pipelines.
- Indexing calligraphy by brushwork rather than only by calligrapher and date.
- Reliability assessment for researchers and dataset builders intending to reuse calligraphy style labels.

## Distribution

Annotations, scores, splits, and corpus images are released under CC BY-NC 4.0.

Code: MIT. Upstream images: HCSU, CC BY-NC 4.0.

The complete corpus is included in the release. Redistribution of the images follows the upstream licence terms. Commercial use of materials covered by CC BY-NC 4.0 requires separate permission from the relevant rights holders.

## Maintenance

Versioned releases are maintained, together with a roadmap of known gaps, including a reliability probe for Ending and more precise stroke-level criteria. Files are checksummed (`CHECKSUMS.sha256`).

## Ethics

- **Provenance:** All images derive from HCSU; no ownership rights over the original images are claimed.
- **Human subjects:** The image corpus consists of historical calligraphers and published works. Annotations were produced by human readers.
- **Bias:** The corpus inherits HCSU's bias toward canonical literati calligraphy and pre-modern male calligraphers.
- **Misuse:** The resource should not be used to attribute works to individual calligraphers or to generate forgeries. Human annotations are distinguished from model-generated and formula-derived values through the `_source` field.
