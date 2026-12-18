# Codebook — the eight evaluated terms and the gates

| Term | Positive | Negative | n | Positive rate |
|---|---|---|---|---|
| Turn | square (方折) | round (圆转) | 580 | 37.8% |
| Weight | heavy (厚重) | light (轻灵) | 558 | 63.8% |
| Linkage | connected (连绵) | broken (断笔) | 758 | 37.6% |
| Density | compact (紧密) | sparse (疏朗) | 493 | 55.4% |
| Exposure | concealed (藏锋) | exposed (露锋) | 640 | 81.4% |
| Tilt | slanted (欹侧) | upright (平正) | 598 | 22.2% |
| Spread | outward (外拓) | inward (内敛) | 673 | 29.4% |
| Ending | pointed (出锋) | returned (回锋) | 461 | 19.5% |

Every item also has a third, explicit "cannot judge" option. Those cases are excluded from
scoring and retained in the agreement computation (they are 0.4--3.5% of judgements per term,
1--20% per annotator).

Form was annotated in three classes (square, elongated, flat), had a default bucket (79% of
judgements), and was replaced by a winsorised width/height ratio.
Staccato was annotated over three rounds and retired (AC1 .300).

## The gate rule for the Reading column of Table 1 in the paper

Applied conjunctively:

- agreement: Gwet's AC1 >= .50
- transportability: Delta <= .05 and eta^2 <= .15
- decodability: within-script AUC >= .60

A term clearing agreement and decodability but failing transportability is usable only inside a
script; failing decodability is weak; no AC1 is moderate.

## Where each field is defined

- `DATA/annotations/labels_master.csv` — one row per character x term: axis, work_id, file,
  y (0/1), value (the term in Chinese), source (batch), split, script, carrier, calligrapher.
- `DATA/results/codebook.json` — machine-readable version of this table with counts.
