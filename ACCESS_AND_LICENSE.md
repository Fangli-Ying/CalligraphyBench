# Access, Licence and Reviewer Instructions

## Stable Access

- **GitHub:** https://github.com/Fangli-Ying/CalligraphyBench
- **Zenodo concept DOI:** [10.5281/zenodo.25406429](https://doi.org/10.5281/zenodo.25406429)

The Zenodo concept record resolves to the latest published version, while each release has its own immutable version DOI.

## For Reviewers

The materials required to inspect and verify the resource are publicly available in the repository:

- **Annotation coverage and labels:** `DATA/annotations/labels_master.csv` and `DOCUMENTATION/书法笔法属性标注规范.docx`
- **Inter-annotator reliability:** `DATA/results/ac1_ci.csv` and the double-annotated records in `DATA/annotations/`
- **Reproducibility:** `CODE/code/eval_axes.py` reproduces the evaluation results in Table 1 using the precomputed features in `DATA/derived/`
- **Dataset motivation and scope:** `DOCUMENTATION/DATASHEET.md`; the paper provides the comparison with HCSU and MCCD.

The repository can be inspected directly on GitHub. Reproducing the evaluation locally requires downloading the relevant files.

## Licence Statement

Data, annotations, and derived materials are released under **CC BY-NC 4.0**. Source code is released under the **MIT License**.

The images originate from HCSU and are redistributed under the applicable upstream licence terms. Commercial use of the images requires permission from the upstream rights holder or an appropriately licensed alternative.

## Ethics

See `DOCUMENTATION/DATASHEET.md` and Section 6 of the accompanying paper for information on data provenance, licensing, redistribution scope, human subjects (none), dataset bias, potential misuse, and non-commercial restrictions.
