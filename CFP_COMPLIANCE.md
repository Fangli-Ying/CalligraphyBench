# CFP Compliance Map (WWW '27 Resource Track)

This document maps the Resource Track requirements to the corresponding sections of the paper, repository, and submission materials.

| CFP requirement | Where addressed |
|---|---|
| Context, motivation, value, and contributions | README introduction; paper §§1–2 |
| Intended users and real-world applications | `README.md` §4; paper §3.1 |
| Stable access | GitHub repository; Zenodo concept archive: https://doi.org/10.5281/zenodo.25406429 |
| Open-data and open-source licensing | `DOCUMENTATION/LICENSE.md`, `ACCESS_AND_LICENSE.md`, and `README.md` §3 |
| Supporting documentation | `DOCUMENTATION/` (datasheet, data index, codebook, data statement, and original annotation instrument) |
| Full dataset access for independent verification | `DATA/` (corpus, annotations, scores, results, and derived features) |
| Data quality, novelty, and annotation reliability | `DOCUMENTATION/DATASHEET.md`, `DATA/results/ac1_ci.csv`, and the reliability-probe records in `DATA/annotations/` |
| Experimental reproducibility | `CODE/code/eval_axes.py` and `DATA/derived/`; the script regenerates the evaluation results reported in Table 1 using the released features and annotations |
| Ethics, including provenance, privacy, licensing, bias, and potential misuse | `DOCUMENTATION/DATASHEET.md` (Ethics), paper §6, and `ACCESS_AND_LICENSE.md` |
| Maintenance and sustainability | `DOCUMENTATION/DATASHEET.md` (Maintenance), `CHECKSUMS.sha256`, and the versioned Zenodo archive |
| Practical usability | `DOCUMENTATION/DATA_INDEX.md`, `CODE/` scripts, and `DATA/annotations/labels_wide.csv` |
| Four-page paper, including references | Manuscript submitted separately through the conference submission system; not included in this data and code archive |
| Non-anonymous submission and single-blind review | Author information is maintained in the conference submission and associated Zenodo metadata; no manuscript source tree is distributed here |
| Presentation and poster | No additional presentation or poster materials are included in this artifact |

## Known Gaps

- Human annotations cover 19.2% of the corpus. The remaining characters do not have human judgements; model-generated scores are released separately.
- The upstream image licence is non-commercial. Commercial applications, including commercial type-foundry use, require separate permission or an appropriately licensed image source.
- Some bootstrap AC1 confidence intervals are wide (e.g., Weight: 0.322–0.702), and Ending has no available AC1 estimate.
- No downstream image-generation performance is claimed. A preliminary pilot is documented in `original_zh/生成实验记录.md`.
- The `PAPER/` source files and compiled manuscript PDF are not included in this archive. References to the manuscript concern the associated conference submission.
- A bilingual character and crop browser is included at `demo/index.html`. It displays released scores and links to the corresponding corpus images. GitHub Pages deployment and a leaderboard are optional extensions, not part of the current artifact.
