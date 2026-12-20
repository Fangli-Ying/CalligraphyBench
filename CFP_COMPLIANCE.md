# CFP compliance map (WWW '27 Resource Track)

Every requirement in the resource-track call maps to a place in this artifact.

| CFP requirement | Where |
|---|---|
| context, motivation, value and contributions | `README.md` §1; paper §1-2 |
| explicit descriptions of real-world use cases for intended target users | `README.md` §4 (three user groups); paper §3.1 |
| stable access link | GitHub repo (in `README.md` §2); Zenodo concept archive: https://doi.org/10.5281/zenodo.25406429 |
| explicit open-source or open-data licence statement | `DOCUMENTATION/LICENSE.md`; `ACCESS_AND_LICENSE.md`; `README.md` §3 |
| comprehensive supporting documentation | `DOCUMENTATION/` (datasheet, data index, codebook, data statement, original instrument) |
| full access to the intact dataset for independent verification | `DATA/` — corpus, annotations, scores, results, derived features |
| data quality, novelty, annotation accuracy | `DOCUMENTATION/DATASHEET.md`; `DATA/results/ac1_ci.csv`; the 80+80 reliability probes in `DATA/annotations/` |
| experimental reproducibility | `CODE/code/eval_axes.py` + `DATA/derived/`; reproduces Table 1 byte-for-byte in seconds (verified) |
| ethics: provenance, privacy, licence, bias, misuse | `DOCUMENTATION/DATASHEET.md` (Ethics); paper §6; `ACCESS_AND_LICENSE.md` |
| maintenance feasibility and sustainability | `DOCUMENTATION/DATASHEET.md` (Maintenance), `README.md` §7, and the [Zenodo concept archive](https://doi.org/10.5281/zenodo.25406429) |
| practical usability | `DOCUMENTATION/DATA_INDEX.md`, `CODE/` scripts, `DATA/annotations/labels_wide.csv` (one row per character) |
| 4-page single PDF including references | The manuscript is submitted through the conference system and is intentionally excluded from this data/code archive |
| non-anonymous submission, single-blind review | Author metadata is maintained in the conference submission and Zenodo metadata; no manuscript tree is distributed here |
| presentation and poster | no additional material in the artifact |

## Known gaps (stated rather than implied)

- The corpus is 19.2% annotated; the rest carries model scores only.
- The upstream licence is non-commercial; commercial type foundries are not users.
- The 80-item bootstrap AC1 intervals are wide (e.g., Weight .322-.702); Ending has no AC1.
- No downstream generation evidence is claimed (a pilot is documented in `original_zh/生成实验记录.md`).
- The `PAPER/` source and compiled PDF are not distributed in this archive; manuscript references describe the associated submission but are not archive file links.
- A bilingual character/crop browser is included at `demo/index.html`; it embeds the
  released scores and links to the redistributed corpus crops. An optional GitHub Pages
  deployment and leaderboard may be hosted separately.
