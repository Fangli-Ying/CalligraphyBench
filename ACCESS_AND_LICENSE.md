# Access, licence and reviewer instructions

## Stable access

GitHub: https://github.com/Fangli-Ying/CalligraphyBench
Zenodo concept DOI: [10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429). The concept record resolves to the latest published version, while each published Zenodo release has a separate immutable version DOI.

## For reviewers

Everything needed to verify the claims is here and requires no download:

- annotation accuracy and coverage: `DATA/annotations/labels_master.csv` + `DOCUMENTATION/书法笔法属性标注规范.docx`
- reliability: `DATA/results/ac1_ci.csv` and the double-labelled probes in `DATA/annotations/`
- reproducibility: `CODE/code/eval_axes.py` regenerates Table 1 in seconds; precomputed features are in `DATA/derived/`
- novelty relative to HCSU / MCCD: `DOCUMENTATION/DATASHEET.md`, section "why this is not another calligraphy dataset"

## Licence statement

Data: CC BY-NC 4.0. Code: MIT. The images are derived from HCSU and redistributed under the upstream terms;
commercial use requires separate permission from the upstream rights holder.

## Ethics

See `DOCUMENTATION/DATASHEET.md` and Section 6 of the paper: provenance and licence, redistribution scope,
human subjects (none), bias (canonical literati corpus), misuse (attribution of works, forgery), and the
non-commercial limitation.
