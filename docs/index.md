```
# CalligraphyBench

> A Reliability‑Gated Benchmark for Which Chinese Calligraphy Style Terms Are Computable
> WWW '27 Companion Resource Track

**Authors**: Yihai Sun, Aoxiang Zhou, Fangli Ying
**Institution**: East China University of Science and Technology

Project page: https://TimeScavenger0.github.io/calligraphy-benchmark
GitHub Repository: https://github.com/TimeScavenger0/calligraphy-benchmark

## Abstract
Judgements of calligraphy style rest mainly on subjective experience and verbal description, lacking a systematic framework of evaluative dimensions and objective perceptual attributes.
We derive ten calligraphic style terms split into **brushwork** and **structure**, and evaluate each term along the measurement chain:
**reliability → discriminant validity → construct evidence**.

Key negative finding: **Annotation agreement and machine computability are strongly inversely correlated (Spearman $-0.96$)**.
High human inter‑rater agreement **does not guarantee** that a model can recover the style attribute from ink raster images.

- 1,312 annotated Chinese calligraphy characters (subset from HCSU 6,818 corpus)
- Total judgements: **4,761 rows** in `labels_master.csv`
- 10 style attributes: Weight, Density, Spread, Linkage, Turn, Tilt, Ending, Exposure, Form, Staccato
- Calligrapher‑isolated train/val/test splits (no writer leakage)
- Three evaluation protocols: **WS (within‑script), LOCO (leave‑one‑calligrapher), LOSO (leave‑one‑script)**
- Metrics: Gwet AC1 reliability, orientation‑corrected AUC, $\Delta$, $\eta^2$ variance explained by script

## Dataset Overview

Source images are from **HCSU** (CC BY‑NC 4.0), native 256×256 resolution, five scripts:
running, cursive, standard, clerical, seal.

| Category | Attributes | Reading |
|---|---|---|
| ✅ Computable & transportable | Weight, Density, Spread | Valid across scripts, usable as conditioning knobs |
| ⚠️ Computable **only within a script** | Linkage, Turn, Tilt | Strong script confound; do not cross script boundaries |
| ⚖️ Moderate | Ending | Decodable but unmeasured reliability, large script dependence |
| ❌ Weak | Exposure | Above chance but insufficient for measurement; highest human agreement |
| 🚫 Retired / Abandoned | Form, Staccato | Staccato retired; Form replaced by numerical ratio measurement |

### Main Measurement Table (Measurability Map)
| Attribute | $n$ | AC1 | LOCO‑AUC | LOSO‑AUC | WS‑AUC | $\Delta$ | $\eta^2$ | Reading |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Weight | 558 | .515 | .913 | .882 | **.796** | .031 | .088 | computable |
| Density | 493 | .582 | .822 | .806 | **.715** | .016 | .059 | computable |
| Spread | 673 | .640 | .758 | .724 | **.693** | .034 | .148 | computable |
| Linkage | 758 | .696 | .798 | .546 | .693 | .252 | .538 | within script only |
| Turn | 580 | .759 | .816 | .623 | .618 | .193 | .448 | within script only |
| Tilt | 598 | .714 | .737 | .539 | .606 | .198 | .317 | within script only |
| Ending | 461 | — | .721 | .602 | .627 | .119 | .405 | moderate |
| Exposure | 640 | .848 | .805 | .721 | .582 | .084 | .497 | weak |
| Form | 492 | .460 | — | — | — | — | — | label abandoned |
| Staccato | 220 | .300 | — | — | — | — | — | retired |

> Gates: $\text{AC1} \ge 0.50$; $\Delta \le 0.05$; $\eta^2 \le 0.15$; $\text{WS‑AUC} \ge 0.60$, conjunctive rule.

## Download & Artifacts
All artifacts are hosted in this GitHub repository, archived with DOI (TODO fill DOI after Zenodo archive).

- `labels_master.csv`: full annotation table, 4761 rows
- Annotation instrument document (annotation rulebook)
- Pre‑computed score tables
- Calligrapher‑isolated train / val / test split files
- Annotated 1312 character crops
- Code: `code/eval_axes.py` — reproduce the measurability map table with NumPy only

> ⚠️ **Important**: We do **not mirror the full original HCSU image corpus**, only released annotated crops. Original HCSU follows CC‑BY‑NC‑4.0.

## Licenses
- Dataset, annotations, instrument document: **CC BY‑NC 4.0** (inherited from HCSU)
- Source evaluation code: **MIT License**

<a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/">
<img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc/4.0/80x15.png" />
</a>

> This resource is for non‑commercial research only. Commercial type foundries are excluded from usage.
> Prohibited usage: attribution of artworks to calligraphers, forgery generation.

## Ethical Notes
1. No human‑subject data; materials are historical public calligraphy works.
2. Corpus inherits bias toward canonical literati pre‑modern calligraphy.
3. All labels are human subjective judgements; always report reliability numbers alongside model results.

## Citation
```bibtex
@inproceedings{sun2027calligraphybench,
  title={CalligraphyBench: A Reliability-Gated Benchmark for Which Chinese Calligraphy Style Terms Are Computable},
  author={Yihai Sun and Aoxiang Zhou and Fangli Ying},
  booktitle={Companion Proceedings of The Web Conference 2027 (WWW '27 Companion)},
  year={2027},
  location={Dublin, Ireland},
  doi={TODO: ACM DOI}
}
```
