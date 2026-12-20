# Datasheet — CalligraphyBench

Following the structure of *Datasheets for Datasets* (Gebru et al.).

## Motivation

Calligraphy criticism describes brushwork with a compact vocabulary---a stroke turns squarely or
roundly, sits heavy or light, ends returned or pointed. These terms are used by archives, by
teachers, and increasingly by CJK font pipelines, as if their meaning were settled. No public
resource reports whether a term can be used as a label at all: whether two trained readers agree
on it, whether the judgement tracks the character rather than its script, and whether it is
recoverable from the image.

This resource asks that question for ten terms; eight enter the AUC evaluation, while Form is directly measured and Staccato was retired.

## Composition

| Item | Size | Notes |
|---|---|---|
| Corpus images | 6,818 characters x 256x256 PNG | 49 calligraphers, 5 scripts; 3,683 tiel (rubbings of inscriptions) and 3,135 bei (stone inscriptions) |
| Annotated characters | 1,312 (19.2% of the corpus) | 256 carry all eight terms; 651 carry one |
| Human judgements | 4,761 | one row per character x term, `DATA/annotations/labels_master.csv` |
| Scripts | running 2,242, cursive 1,708, standard 1,799, clerical 712, seal 357 | calligrapher coverage uneven in the tail |
| Split | 5,296 / 715 / 807 characters | calligrapher-isolated: 39 / 5 / 5 calligraphers |
| Reliability probes | 80 + 80 characters | blind re-annotation by the same reader; independent annotation by a second reader |

Terms (ten annotation targets; eight enter AUC evaluation): Turn (square/round), Weight (heavy/light),
Linkage (connected/broken), Density (compact/sparse), Exposure (concealed/exposed), Tilt
(slanted/upright), Spread (outward/inward), Ending (pointed/returned), Form (converted to direct measurement),
and Staccato (retired).

## Collection process

Annotation was done character by character in a custom tool. The calligrapher and script were
hidden from the annotator. Each item offers two categories and a third, explicit
"indistinguishable" option. The instrument is a written rule document with exemplars and
boundary cases (`original_zh/书法笔法属性标注规范.docx`); where it was ambiguous agreement
collapsed, and where it was sharpened agreement recovered.

Four annotation rounds plus a final expansion round; 1,312 characters were covered in the end.

## Preprocessing

None on the images: they are HCSU crops at their native 256x256, not re-cropped. 20 geometric
descriptors, a 512-d HOG and a 1536-d ResNet18 crop representation are derived for the
evaluation and ship in `DATA/derived/`.

## Uses

- per-character style constraints for research and archival pipelines;
- indexing by brushwork rather than only by calligrapher and date;
- a reliability report for builders who intend to reuse style labels.

## Distribution

Annotations, scores, splits and the annotated images: CC BY-NC 4.0.
Code: MIT. Upstream images: HCSU, CC BY-NC 4.0.
The full corpus is redistributed unchanged; the upstream licence is non-commercial, so the
release does not license commercial type foundries.

## Maintenance

Versioned releases; a roadmap of known gaps (a reliability probe for Ending, tighter
stroke-level criteria) is maintained in the repository. Files are checksummed
(`CHECKSUMS.sha256`).

## Ethics

- Provenance: all images derive from HCSU; no rights are claimed over them.
- Human subjects: none. The subjects are historical calligraphers and published works.
- Bias: the corpus inherits HCSU's bias toward canonical literati calligraphy and pre-modern
  male figures.
- Misuse: the resource must not be used to attribute works to individual calligraphers or to
  generate forgeries. Every label is human.
