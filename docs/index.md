---
title: CalligraphyBench
---

<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']]
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }
};
</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

# CalligraphyBench

> A Benchmark for Learning Chinese Calligraphy Style Attributes<br>
> **WWW '27 Companion — Resource Track**

**Authors**: Yihai Sun, Aoxiang Zhou, Fangli Ying<br>
**Affiliation**: East China University of Science and Technology

Project Page: https://fangli-ying.github.io/CalligraphyBench<br>
GitHub Repository: https://github.com/Fangli-Ying/CalligraphyBench

## Abstract
Chinese calligraphy style is commonly described using domain-specific vocabulary, yet these descriptive terms remain subjective and lack validated measurement criteria. Existing calligraphy datasets either provide coarse style annotations at the collection level or record provenance metadata rather than fine-grained brushwork and structural attributes.

We introduce **CalligraphyBench**, a benchmark for evaluating whether qualitative calligraphy style terms can be reliably and validly recovered directly from ink imagery. Starting from the HCSU corpus of 6,818 character images, we derive ten widely-used style attributes covering brushwork and character structure and collect per-character annotations over **1,312 samples (4,761 judgements)**.

We assess each attribute along a three-stage measurement chain:
1. Inter-annotator reliability (Gwet's AC1 with bootstrap CI)
2. Discriminant validity against script identity
3. Construct evidence: decodability purely from visual ink patterns

Three evaluation protocols:
- **WS (Within-script)**: evaluate inside each script
- **LOCO (Leave-one-calligrapher-out)**: generalize to unseen writers
- **LOSO (Leave-one-script-out)**: generalization across script families

Key finding: **strong negative correlation between human annotation agreement and machine within-script prediction performance ($\rho=-0.96$, Spearman)**. High human inter-rater agreement **does not guarantee** that a computational model can recover that style attribute from character images.

![Figure1: annotated samples & AC1-WS-AUC inversion scatter plot](assets/fig1.png)

> Figure 1: (a) annotated positive / negative character examples for each attribute. (b) Scatter plot showing inversion between annotator agreement (AC1) and within-script AUC.

## Dataset Overview
Source images are sampled from **HCSU corpus (CC BY-NC 4.0)**, native resolution $256\times256$, median stroke width ~11 px.

Scripts covered: running, cursive, standard, clerical, seal.

Total source corpus size: **6,818 characters from 49 distinct calligraphers**. Released annotated subset: **1,312 characters**.

Attributes (binary judgement + explicit "indistinguishable" escape option):

> Turn, Weight, Linkage, Density, Exposure, Tilt, Spread, Ending, Form, Staccato

### Measurability Map (Main Results Table)

| Attribute | $n$ | AC1 | LOCO | LOSO | WS-AUC | $\Delta$ | $\eta^2$ | Reading |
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

> Gates (conjunctive pre-registered): $\text{AC1} \ge 0.50$; $\Delta \le 0.05$; $\eta^2 \le 0.15$; $\text{WS-AUC} \ge 0.60$.
> $n$ excludes "indistinguishable" judgements. $\Delta=\text{LOCO}-\text{LOSO}$. $\eta^2$ = fraction of score variance explained by script identity.

### Inter-annotator Reliability (Gwet AC1, 80 double-annotated samples)

| Term | AC1 | 95% Bootstrap CI |
|---|---|---|
| Weight | .515 | [.322, .702] |
| Density | .582 | [.396, .753] |
| Spread | .640 | [.457, .794] |
| Linkage | .696 | [.534, .845] |
| Turn | .759 | [.550, .845] |
| Tilt | .714 | [.555, .850] |
| Exposure | .848 | [.720, .925] |
| Form | .460 | [.297, .611] |
| Staccato | .300 | [.082, .505] |

> Ending has no reliability probe (annotated after double-label set closed).

### Data Splits (calligrapher-isolated, **no writer leakage**)
- Train: 39 calligraphers (5,296 characters)
- Validation: 5 calligraphers (715 characters)
- Test: 5 calligraphers (807 characters)

> Random per-character split is discouraged here, as a single calligrapher can contribute up to 180 samples.

## Download & Artifacts
All artifacts are hosted in this GitHub repository, archived with Zenodo DOI (**TODO fill after Zenodo archive**).

- `labels_master.csv`: master annotation table with 4761 rows
- Annotation instrument rulebook (operational definition document + revision history)
- Pre-computed score tables
- Calligrapher-isolated train / val / test split csv files
- Released annotated 1,312 character crops
- Evaluation code: `code/eval_axes.py` — reproduce the measurability-map table purely with NumPy.

> ⚠️ Important note: **We do NOT mirror the full upstream HCSU corpus**. Only our annotated 1312 character crops are redistributed. Original HCSU follows CC BY-NC 4.0.

## Licenses
- Dataset, annotations, annotation instrument document: **CC BY-NC 4.0** (inherited from HCSU corpus).
- Evaluation source-code: **MIT License**.

<a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/">
<img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc/4.0/80x15.png" />
</a>

> This resource is for **non-commercial research purposes only**. Commercial type-foundry usage is excluded.
> Prohibited usages: artwork attribution to historical calligraphers; forgery generation.

## Ethical Notes
1. No human-subject experimental data. Materials are historical public calligraphy artworks.
2. Corpus inherits bias toward canonical pre-modern literati calligraphy.
3. Every label is subjective human judgement; always report reliability metrics together with model results.

## Citation
```bibtex
@inproceedings{sun2027calligraphybench,
  title={CalligraphyBench: A Benchmark for Learning Chinese Calligraphy Style Attributes},
  author={Yihai Sun and Aoxiang Zhou and Fangli Ying},
  booktitle={Companion Proceedings of The Web Conference 2027 (WWW '27 Companion)},
  year={2027},
  location={Dublin, Ireland},
  doi={TODO ACM DOI}
}

```
