# Census: the Khan Academy mathematics curriculum

For the baseline Oracle (baseline.phext, wbic16/mere). Recorded EE 3502–3503, 2026-12-09.

Copyright (c) 2026 Phext, Inc.

## Source and method

Source: the public listing at khanacademy.org/math and the public course pages beneath it,
fetched 2026-12-09 (UTC 06:33–06:38), no account, human-scale rates. The legacy Khan Academy
API v1 is dead (HTTP 410 Gone), so the census rests on the rendered course pages. Renders are
partial on some pages: collapsed topic lists and a few error pages. Every gap is named below —
nothing is silently filled.

The listing carries **91 course entries**. Most are standards-aligned variants of the
canonical courses (IM v.360, Eureka Math/EngageNY, Eureka Math Squared, FL B.E.S.T., TX TEKS,
NY Next Gen, "essentials" lines, "Get ready for …" lines) that duplicate the canonical content
under another standard. Census decision: the canonical line gets full unit/lesson
enumeration; variants are recorded at course level only.

## Totals

- Listed course entries: **91**
- Canonical courses enumerated below: **35** (incl. the legacy superset and the held-out four)
- Canonical courses rendered with unit structure: **24**
- Units across those 24 courses: **at least 234**
- Lessons across those 24 courses (rendered counts, approximate): **more than 3,200**

## The canonical line

Skills = the course page's own skill count where rendered. Lessons = rendered numbered
items, approximate. Status: T1 = distilled in tranche 1 (this book); T2+ = scheduled tranche;
HELD OUT = never distilled (Will's ruling).

| Course | Skills | Units | Lessons ≈ | Status |
|---|---|---|---|---|
| Early math review | 120 | 8 | 85 | T1 (Book 2) |
| Kindergarten math | — | — | — | T2; page did not render (gap) |
| 1st grade | 29 | 3 | 28 | T2 |
| 2nd grade | 75 | 8 | 90 | T2 |
| 3rd grade | 142 | 14 | 170 | T2 (unit 9 header unrendered) |
| 4th grade | — | 14 clusters | 190 | T2 (unit headers unrendered) |
| 5th grade | 130 | 16 | 110 | T2 |
| 6th grade | 148 | 11 | 140 | T2 (unit 6 header unrendered; unit 11 statistics-adjacent, flagged) |
| 7th grade | — | — | — | T2; page errored (gap) |
| 8th grade | 121 | 7 | 180 | T2 (unit 7 statistics-adjacent, flagged) |
| Arithmetic | 203 | 19 | 330 | T1 (Book 3) |
| Arithmetic (all content) | — | 6+ rendered | — | legacy superset; census only — tranche 1 distills the current Arithmetic course |
| Basic geometry and measurement | 127 | 14 | 130 | T3 |
| Pre-algebra | 179 | 15 | 230 | T1 (Book 4) (units 6, 10 headers unrendered) |
| Algebra basics | — | — | — | T3; page not extractable (gap) |
| Algebra 1 | — | — | — | T4; page errored (gap); scope from the listing description |
| Integrated math 1 | 200 | 16+ | 230 | T4 |
| Integrated math 2 | 132 | 13 | 180 | T4 |
| Integrated math 3 | — | — | — | T4; page did not render (gap) |
| High school geometry | 90 | 9 | 135 | T5 |
| Algebra 2 | 113 | 12 | 190 | T6 |
| Trigonometry | 36 | 4 | 110 | T7 |
| Precalculus | 131 | 10 | 280 | T7 (unit 8 probability, statistics-adjacent, flagged) |
| AP/College Precalculus | 117 | 4 | 200 | T7 |
| Differential Calculus | 117 | 6 | — | T8 = Calculus I (units 4, 6 headers unrendered) |
| Integral Calculus | 97 | 5 | — | T8 = Calculus II |
| AP/College Calculus AB | 175 | 8 | — | T8 (CED units; 1–4 rendered in detail) |
| AP/College Calculus BC | 211 | 10 | — | T8 (AB's 8 + 2) |
| Multivariable calculus | 48 | 5 | 125 | T9 = Calculus III |
| Linear algebra | — | 3 | 132 | T10 = Linear Algebra |
| Differential equations | — | — | — | T11 = Differential Equations; page errored (gap); units from the listing description only |

## The five required inclusions (Will, 2026-12-09)

| Required | Khan Academy counterpart | Mapping |
|---|---|---|
| Calculus I | Differential Calculus (+ first half of AP/College Calculus AB) | approximate — KA splits the calculus line by topic, not by semester |
| Calculus II | Integral Calculus (+ rest of the AB/BC core) | approximate, as above |
| Calculus III | Multivariable calculus | exact |
| Linear Algebra | Linear algebra | exact |
| Differential Equations | Differential equations | exact counterpart exists; page did not render (gap named, not a missing counterpart) |

All five have counterparts. There is no gap in the mapping.

## Held out — statistics (Will's ruling, 2026-12-09)

"Statistics is held out as an anomaly. We do not trust it." The following are enumerated and
**never distilled**, in any tranche:

| Course | Skills | Units | Note |
|---|---|---|---|
| Statistics essentials | — | — | page errored (gap); enumerated from the listing |
| Statistics and probability | 152 | 14 | units 1–12 and 14 rendered; unit 13 header unrendered |
| AP/College Statistics | 130 | 4+ rendered | held out |
| Statistics (TX TEKS) | — | — | variant line; held out |

Statistics-adjacent units inside non-statistics courses — 6th grade Unit 11 (Data and
statistics), 8th grade Unit 7 (Data and modeling), Precalculus Unit 8 (Probability and
combinatorics) — are flagged here and in the book. Recorded reading of the ruling: its stated
scope is statistics/probability **course material**, so these units ride with their courses
in their tranches, flagged, rather than being silently dropped or silently absorbed.

## Gaps named

- Pages that did not render at all: Kindergarten math, 7th grade, Algebra 1, Algebra basics,
  Integrated math 3, Differential equations, Statistics essentials.
- Partial renders (some units' lessons collapsed): Early math review, 3rd grade (unit 9),
  4th grade (unit headers), 6th grade (unit 6), Pre-algebra (units 6 and 10),
  Differential Calculus (units 4 and 6), Statistics and probability (unit 13),
  AP/College Calculus AB (units 5–8 in outline), Arithmetic (all content) (page tail unread).
- Where a tranche-1 unit's topic list was not rendered, the unit organization scroll in
  baseline.phext says so and the distillation organizes the unit's span itself.
