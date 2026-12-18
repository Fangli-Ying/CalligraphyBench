# CalligraphyBench — Artifact

A character-level resource for asking a prior question about Chinese calligraphy style terms:
**can a given term be used as a label at all?**

Submitted to the Resource Track of The Web Conference 2027 (WWW '27).
Licence: CC BY-NC 4.0 for data, MIT for code. See LICENSE.md.

---

## 1. What this artifact contains

| Path | Contents |
|---|---|
| `DATA/corpus/` | 6,818 glyph images, 256x256 PNG, from HCSU (CC BY-NC 4.0), arranged `tie/<calligrapher-script>/<char>.png` and `bei/...` |
| `DATA/annotations/labels_master.csv` | **authoritative**: 4,761 human judgements, one row per character x term, 1,312 characters |
| `DATA/annotations/labels_wide.csv` | same judgements, one row per character (view, values in English) |
| `DATA/annotations/full_library_hierarchy.csv` | all 6,818 characters: metadata + nine per-term values + `_source` (human / model) + `_confidence` |
| `DATA/annotations/hierarchy_labelled.csv` | the 1,312 characters that carry at least one human judgement |
| `DATA/annotations/splits.csv` | calligrapher-isolated split: 5,296 / 715 / 807 characters (39 / 5 / 5 calligraphers) |
| `DATA/scores/predicted_scores_6818_v10.csv` | released per-character scores (MobileNetV3-small), with per-term status and confidence |
| `DATA/results/eval_axes.csv` | **Table 1 of the paper**: AUC under leave-one-calligrapher, leave-one-script, within-script |
| `DATA/results/ac1_ci.csv` | inter-annotator agreement (Gwet's AC1) with bootstrap intervals |
| `DATA/results/script_composition.csv` | per-term script composition and eta-squared |
| `DATA/derived/` | precomputed features used by the evaluation, so Table 1 can be regenerated without the upstream corpus |
| `DOCUMENTATION/` | English datasheet, data index, codebook, data statement; `original_zh/` holds the Chinese originals and the annotator instrument (docx) |
| `CODE/` | evaluation, agreement, annotation tooling |
| `PAPER/` | manuscript sources and compiled PDFs |

---

CFP compliance map: see `CFP_COMPLIANCE.md`.

## 2. Access

- Repository (stable): https://github.com/TimeScavenger0/calligraphy-benchmark
- Archival copy with a DOI: Zenodo release (DOI inserted on camera-ready; this artifact is the exact tree that will be archived)
- No registration, no request form, no credentialing: the full dataset is in `DATA/`.

## 3. Licence

- Images: derived from HCSU, redistributed under **CC BY-NC 4.0** (attribution, non-commercial, no additional restrictions).
- Annotations and derived scores: **CC BY-NC 4.0**.
- Code: **MIT**.

Because the upstream licence is non-commercial, this release is not licensed for commercial type foundries.
A commercial deployment needs a differently licensed base corpus or permission from the upstream rights holder.

## 4. Intended users and use cases

1. **Research and archival pipelines** needing per-character style constraints rather than a work-level description:
   the map in Table 1 tells which terms may be used as cross-script conditioning knobs (Weight, Density, Spread),
   which only as context inside a known script (Linkage, Turn, Tilt), and which should not be used as labels at all (Exposure).
2. **Cultural-heritage archives** indexing by brushwork, not only by calligrapher and date.
3. **Dataset builders** who need a reliability report before reusing style labels.

## 5. Reproduce Table 1 (about 5 seconds, numpy only)

```
pip install numpy scipy pillow
cd CODE
DATA_DIR=../DATA/annotations DERIVED_DIR=../DATA/derived python code/eval_axes.py
```

Windows PowerShell:

```
cd CODE
$env:DATA_DIR="..\DATA\annotations"; $env:DERIVED_DIR="..\DATA\derived"; python code\eval_axes.py
```

The output should match `DATA/results/eval_axes.csv` byte for byte.

## 6. Three things a re-user must know

1. **A blank is "not annotated", not "negative".** `labels_master` has no row for a term the character was not judged on.
   Always subset per term; an inner join collapses the table to the 256 characters that carry all eight.
2. **Human and model values are separated** by the `_source` column in the hierarchy table.
   Table 1 in the paper uses the linear probe; the shipped scores come from a MobileNetV3. Both are included.
3. **Inter-annotator agreement and computability are not interchangeable.** Across the seven terms with both quantities
   the rankings invert (Spearman -0.96), which is the paper's main negative finding.

## 7. Integrity

`CHECKSUMS.sha256` lists every file. Verify with:

```
sha256sum -c CHECKSUMS.sha256
```

## 8. Citation

See `PAPER/refs.bib` and the repository README.
