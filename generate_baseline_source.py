#!/usr/bin/env python3
"""Generate baseline-source.json (+ census file + builder) for the
baseline Oracle: the Khan Academy mathematics curriculum distilled into
Mere, tranche 1 (Early math review, Arithmetic, Pre-algebra).

Run locally; outputs land in the current directory:
  baseline-source.json, build_baseline_phext.py, census-baseline.md
"""
import json
import os
import platform
import sys
from decimal import Decimal
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baseline_xxh import xxh64_hex
import baseline_content_early as content_early
import baseline_content_arith as content_arith
import baseline_content_prealg as content_prealg

DATE = "2026-12-09"
PYVER = platform.python_version()

# ---------------------------------------------------------------------------
# Exact computation helpers
# ---------------------------------------------------------------------------

def fmt(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return str(v.numerator)
        return f"{v.numerator}/{v.denominator}"
    if isinstance(v, Decimal):
        s = format(v, "f")
        if "." in s:
            s = s.rstrip("0").rstrip(".")
        return s
    return str(v)


def evaluate(expr):
    return eval(expr, {"__builtins__": {}}, {"Fraction": Fraction, "Decimal": Decimal})


def display_of(expr):
    return expr.replace("**", "^").replace("//", "/")


# ---------------------------------------------------------------------------
# Extra refuted claims (appended to the named unit's last topic):
# (book, unit_index_1based) -> [(false_statement, expr, correction)]
# ---------------------------------------------------------------------------

REFUTED = {
    (2, 4): [
        ("7 + 5 = 13.", "7 + 5",
         "Counting on from 7 by 5 lands at 12; the unit computation record computes 7 + 5 = 12."),
    ],
    (3, 2): [
        ("9 x 7 = 56.", "9 * 7",
         "56 is 8 x 7 (and 9 x 6 is 54); the unit computation record computes 9 x 7 = 63, and a derivation ledger in this unit grounds the same fact from the repeated-addition definition."),
    ],
    (3, 4): [
        ("1/4 > 1/2.", ("1/2 - 1/4", "Fraction(1,2) - Fraction(1,4)"),
         "Unit fractions shrink as the denominator grows: cutting a whole into 4 parts makes smaller parts than cutting it into 2. The unit computation record computes 1/2 - 1/4 = 1/4, a positive difference, so 1/2 is the greater."),
    ],
    (3, 13): [
        ("1/2 + 1/3 = 2/5.", ("1/2 + 1/3", "Fraction(1,2) + Fraction(1,3)"),
         "Adding numerators and denominators is not addition of fractions; over a common denominator, 1/2 + 1/3 = 3/6 + 2/6 = 5/6, as the unit computation record computes."),
    ],
    (4, 4): [
        ("50% of 200 is 25.", ("50% of 200", "Fraction(50,100) * 200"),
         "50% is one half; half of 200 is 100, as the unit computation record computes."),
    ],
    (4, 11): [
        ("The square root of 16 is 8.", ("8^2", "8**2"),
         "8 squared is 64, not 16; the number whose square is 16 is 4."),
    ],
}

# ---------------------------------------------------------------------------
# Scroll assembly
# ---------------------------------------------------------------------------

scrolls = {}          # coord -> text
entries = []          # (coord, statement, basis, receipt_coord_or_None)
claim_coord = {}      # (book, unit_i, topic_i, claim_i) -> coord (0-based idx)


def coord(book, ch, sec, sc):
    return f"1.1.1/1.1.{book}/{ch}.{sec}.{sc}"


def add_scroll(c, text):
    assert c not in scrolls, c
    if not text.endswith("\n"):
        text += "\n"
    scrolls[c] = text


def add_entry(c, statement, basis, receipt_coord=None):
    entries.append((c, statement, basis, receipt_coord))


COURSES = [content_early.COURSE, content_arith.COURSE, content_prealg.COURSE]

ledger_targets = {}   # 'A'|'B'|'C' -> conclusion claim coord
ledger_defs = {}      # 'A'|'B'|'C' -> dict(def=coord, extra=[coords], unit=(book,ch))

for course in COURSES:
    book = course["book"]
    b = book
    # Course organization scroll.
    cc = coord(b, 1, 1, 1)
    unit_list = "\n".join(
        f"- Unit {i + 1}: {u['title']}" for i, u in enumerate(course["units"]))
    add_scroll(cc, f"# Course: {course['title']}\n\n{course['ka']}\n\n"
                   f"This book of the baseline Oracle distills the course in census order, unit by unit.\n\nUnits:\n{unit_list}")
    add_entry(cc, f"{course['title']} (Khan Academy): course organization and unit map of the baseline distillation", "stipulation")

    for ui, unit in enumerate(course["units"]):
        ch = ui + 2  # chapter = unit# + 1
        topics = [(t, list(cs)) for (t, cs) in unit["topics"]]
        # Append any refuted extras to the last topic.
        for (fb, fu), extras in REFUTED.items():
            if fb == b and fu == ui + 1:
                for stmt, expr, _corr in extras:
                    topics[-1][1].append((stmt, "refuted", expr, "REFUTED"))
        # Gather computations for the unit record.
        computations = []  # (display, result_str)
        for _t, claims in topics:
            for cl in claims:
                if len(cl) >= 3 and cl[2]:
                    expr = cl[2]
                    if isinstance(expr, tuple):
                        disp, ev = expr
                    else:
                        disp, ev = display_of(expr), expr
                    computations.append((disp, fmt(evaluate(ev))))
        rec_coord = None
        if computations:
            rec_coord = coord(b, ch, 1, 2)
            lines = "\n".join(f"- {d} = {r}" for d, r in computations)
            add_scroll(rec_coord,
                       f"# Computation record — {course['title']}, Unit {ui + 1}: {unit['title']}\n\n"
                       f"Computation record\n"
                       f"Instrument: Python {PYVER} exact arithmetic (fractions.Fraction / decimal.Decimal), run {DATE} on aletheia-core\n"
                       f"Precision: exact — arbitrary-precision integers and rationals; no rounding\n\n"
                       f"{lines}")
            add_entry(rec_coord,
                      f"Computation record for {course['title']}, Unit {ui + 1} ({unit['title']}): the exact computations the unit's verified claims cite",
                      "verified", rec_coord)
        # Unit organization scroll.
        uc = coord(b, ch, 1, 1)
        topic_list = "\n".join(f"- {t}" for t, _cs in topics)
        add_scroll(uc, f"# {course['title']} — Unit {ui + 1}: {unit['title']}\n\n{unit['org']}\n\nTopics:\n{topic_list}")
        add_entry(uc, f"{course['title']}, Unit {ui + 1} ({unit['title']}): unit organization and span", "stipulation")
        # Topic claims.
        for ti, (ttitle, claims) in enumerate(topics):
            sec = ti + 2
            for ci, cl in enumerate(claims):
                stmt, basis = cl[0], cl[1]
                expr = cl[2] if len(cl) >= 3 else None
                extra = cl[-1] if len(cl) >= 4 else ""
                c = coord(b, ch, sec, ci + 1)
                claim_coord[(b, ui, ti, ci)] = c
                result = None
                if expr:
                    ev = expr[1] if isinstance(expr, tuple) else expr
                    disp = expr[0] if isinstance(expr, tuple) else display_of(expr)
                    result = fmt(evaluate(ev))
                    stmt_filled = stmt.replace("{r}", result)
                else:
                    disp = None
                    stmt_filled = stmt
                body = f"# {course['title']} — {unit['title']} — {ttitle}\n\n{stmt_filled}"
                if extra == "REFUTED":
                    corr = [e[2] for e in REFUTED[(b, ui + 1)] if e[0] == cl[0]][0]
                    body = (f"# Refuted claim — {course['title']} — {unit['title']} — {ttitle}\n\n"
                            f"Claim: {stmt_filled}\n\nRefuted: {corr}")
                elif expr and basis in ("verified", "refuted"):
                    body += f"\n\nComputation: {disp} = {result} (unit computation record, {rec_coord})."
                if extra.startswith("LEDGER:"):
                    ledger_targets[extra.split(":")[1]] = c
                    add_entry(c, stmt_filled, basis, "LEDGER:" + extra.split(":")[1])
                elif basis == "verified":
                    add_entry(c, stmt_filled, basis, rec_coord)
                elif basis == "refuted":
                    add_entry(c, stmt_filled, basis, rec_coord)
                else:
                    add_entry(c, stmt_filled, basis)
                add_scroll(c, body)

# ---------------------------------------------------------------------------
# Derivation ledgers (premise coordinates resolved from the layout above)
# ---------------------------------------------------------------------------

def C(book, ui, ti, ci):
    return claim_coord[(book, ui, ti, ci)]


LEDGERS = [
    {
        "key": "A",
        "book": 3, "ch": 3,  # Arithmetic, Unit 2
        "title": "9 x 7 = 63",
        "target": ledger_targets["A"],
        "steps": [
            ("unfold", "9 x 7 = 7 + 7 + 7 + 7 + 7 + 7 + 7 + 7 + 7", [C(3, 0, 0, 1)]),
            ("evaluate", "7 + 7 + 7 + 7 + 7 + 7 + 7 + 7 + 7 = 63", ["step 1", coord(3, 3, 1, 2)]),
            ("conclude", "9 x 7 = 63", ["step 1", "step 2"]),
        ],
    },
    {
        "key": "B",
        "book": 3, "ch": 5,  # Arithmetic, Unit 4
        "title": "3/4 = 6/8",
        "target": ledger_targets["B"],
        "steps": [
            ("apply", "3/4 = (3 x 2)/(4 x 2)", [C(3, 3, 2, 0)]),
            ("evaluate", "(3 x 2)/(4 x 2) = 6/8", ["step 1", C(3, 1, 1, 3), C(3, 1, 2, 3)]),
            ("conclude", "3/4 = 6/8", ["step 1", "step 2"]),
        ],
    },
    {
        "key": "C",
        "book": 3, "ch": 18,  # Arithmetic, Unit 17
        "title": "10^3 = 1000",
        "target": ledger_targets["C"],
        "steps": [
            ("unfold", "10^3 = 10 x 10 x 10", [C(3, 16, 1, 0)]),
            ("evaluate", "10 x 10 x 10 = 100 x 10", ["step 1", C(3, 4, 2, 3)]),
            ("evaluate", "10^3 = 1000", ["step 2", C(3, 16, 0, 1)]),
        ],
    },
]

ledger_coord = {}
for led in LEDGERS:
    lc = coord(led["book"], led["ch"], 1, 3)
    ledger_coord[led["key"]] = lc
    step_lines = "\n".join(
        f"step {i + 1} [{rule}]: {stmt} — from {', '.join(prems)}"
        for i, (rule, stmt, prems) in enumerate(led["steps"]))
    add_scroll(lc, f"# Derivation: {led['title']}\n\nderivation-for: {led['target']}\n\n{step_lines}")
    add_entry(lc, f"Derivation ledger for the claim {led['title']}", "verified")

# Resolve ledger receipts in entries.
entries = [
    (c, s, b, ledger_coord[r.split(":")[1]] if isinstance(r, str) and r.startswith("LEDGER:") else r)
    for (c, s, b, r) in entries
]

# ---------------------------------------------------------------------------
# Front matter (Book 1)
# ---------------------------------------------------------------------------

CHARTER = """# The Baseline Oracle — Charter

Copyright (c) 2026 Phext, Inc.

This book is the baseline Oracle of Mere: the undergraduate mathematics curriculum, distilled into claims, that both oracles balance against — oracle.phext (organic) and moat.phext (constructed). It lives in wbic16/mere beside genesis, variants, comparison, advantages, and mvt.

## Direction

Will's direction (2026-12-09, verbatim): "Let's start small with Mere - run it through every math textbook from Kindergarten to college-level - everything you can find on Khan Academy, in essence. Distill every math lesson an undergrad is expected to know into the baseline Oracle. We'll rebuild our paper understanding from there."

Scope emphasis (Will, 2026-12-09, verbatim): "Be sure to include these: Calc I, II, III / Linear Algebra / Differential Equations" — Calculus I, Calculus II, Calculus III (multivariable), Linear Algebra, and Differential Equations are required inclusions, carried by name in the census and the tranche plan.

## The statistics hold-out

Ruling (Will, 2026-12-09, verbatim): "Statistics is held out as an anomaly. We do not trust it."

Statistics and probability course material is HELD OUT of this baseline, in every tranche. The census records it as enumerated-but-held-out under this ruling; no statistics claim is distilled into this book, and the tranche plan carries statistics as a held-out line, never a scheduled tranche.

## Distillation discipline

Every lesson becomes atomic claims, one per scroll, each standing at exactly one status on exactly one basis. Definitions and conventions stand [stipulation]. Computable facts stand [verified], bound by receipt to a computation record that names its instrument, its precision, its inputs, and its outputs. Derived theorems carry derivation ledgers where the derivation is short, else stand [attributed] to the curriculum source. Nothing stands True on the curriculum's say-so alone where a receipt or a ledger is feasible. Common false claims stand [refuted], bound to the computation that refutes them.

## Census summary

The census (scroll 1.1.1/1.1.1/1.2.1 of this book; full data in census-baseline.md in this repository) enumerates the Khan Academy mathematics listing at khanacademy.org/math as fetched 2026-12-09: 91 listed course entries. Of these, 24 canonical courses rendered with their unit structure (at least 234 units; more than 3,200 lessons in rendered counts); the remaining entries are standards-aligned variants of the canonical courses, recorded at course level in the census file. Four statistics courses are enumerated-but-held-out under the ruling above. The tranches follow the census order, kindergarten upward; tranche 1 is landed in this book.
"""

CENSUS = """# Census: the Khan Academy mathematics curriculum

Source: khanacademy.org/math and its course pages, public pages only, fetched 2026-12-09. Full per-course data: census-baseline.md in this repository.

The listing carries 91 course entries. The canonical line — the courses the tranches distill — is: Early math review; Kindergarten math; 1st grade; 2nd grade; 3rd grade; 4th grade; 5th grade; 6th grade; 7th grade; 8th grade; Arithmetic; Arithmetic (all content, legacy superset, census only); Basic geometry and measurement; Pre-algebra; Algebra basics; Algebra 1; Integrated math 1, 2, 3; High school geometry; Algebra 2; Trigonometry; Precalculus; AP/College Precalculus; Differential Calculus; Integral Calculus; Multivariable calculus; Linear algebra; Differential equations; AP/College Calculus AB; AP/College Calculus BC. The remaining listing entries are standards-aligned variants of these courses (IM v.360, Eureka Math/EngageNY, Eureka Math Squared, FL B.E.S.T., TX TEKS, NY Next Gen, 'essentials' and 'Get ready for' lines), recorded at course level in the census file.

24 canonical courses rendered with unit structure: at least 234 units and more than 3,200 lessons in rendered counts. Pages that did not render (Kindergarten math, 7th grade, Algebra 1, Algebra basics, Integrated math 3, Differential equations) are enumerated from the listing only; the gap is named in the census file and carried as an open item of this book.

## The five required inclusions, mapped

- Calculus I -> Khan Academy 'Differential Calculus' (6 units), with the first half of AP/College Calculus AB.
- Calculus II -> Khan Academy 'Integral Calculus' (5 units), with the rest of the AB/BC core.
- Calculus III -> Khan Academy 'Multivariable calculus' (5 units). Exact counterpart.
- Linear Algebra -> Khan Academy 'Linear algebra' (3 units). Exact counterpart.
- Differential Equations -> Khan Academy 'Differential equations'. Exact counterpart exists; its course page did not render for the census, so its units are known from the listing description only.

All five have Khan Academy counterparts; there is no gap in the mapping.

## Held out (enumerated, never distilled)

Under Will's ruling ("Statistics is held out as an anomaly. We do not trust it."): Statistics essentials; Statistics and probability (152 skills, 14 units); AP/College Statistics (130 skills); Statistics (TX TEKS). Enumerated here and in the census file; no tranche distills them.
"""

PLAN = """# Tranche plan

The tranches follow the census order, kindergarten upward. Whole units only: a tranche never lands a half-distilled unit.

- Tranche 1 — LANDED in this book: Early math review (Book 2), Arithmetic (Book 3), Pre-algebra (Book 4), every unit whole.
- Tranche 2 — the grade line: Kindergarten math, 1st grade, 2nd grade, 3rd grade, 4th grade, 5th grade, 6th grade, 7th grade, 8th grade.
- Tranche 3 — Basic geometry and measurement; Algebra basics.
- Tranche 4 — Algebra 1; Integrated math 1, 2, 3.
- Tranche 5 — High school geometry.
- Tranche 6 — Algebra 2.
- Tranche 7 — Trigonometry; Precalculus; AP/College Precalculus.
- Tranche 8 — Calculus I (Differential Calculus + AP/College Calculus AB core); Calculus II (Integral Calculus + AP/College Calculus BC core).
- Tranche 9 — Calculus III (Multivariable calculus).
- Tranche 10 — Linear Algebra (Linear algebra).
- Tranche 11 — Differential Equations (Differential equations; begins with a fresh census pass on that course's page, which did not render in leg 1).
- HELD OUT — never scheduled: Statistics essentials; Statistics and probability; AP/College Statistics; Statistics (TX TEKS). Held out as an anomaly under Will's ruling of 2026-12-09: "Statistics is held out as an anomaly. We do not trust it."
"""

GAPS = """# Census gaps and deferred items

Open items carried by the baseline Oracle:

- The Khan Academy course pages for Kindergarten math, 7th grade, Algebra 1, Algebra basics, Integrated math 3, and Differential equations did not render during the leg-1 census (2026-12-09); those courses are enumerated from the listing only, and their unit-level enumeration awaits the census pass of the tranche that distills them.
- Kindergarten's span is covered in tranche 1 by Early math review; Kindergarten's own distillation is deferred to tranche 2.
- Several rendered pages collapsed some units' topic lists (named in the affected unit organization scrolls); where a topic list was not rendered, the distillation organizes the unit's span itself and says so in that unit's organization scroll.
"""

ADJACENT = """# Statistics-adjacent units inside non-statistics courses

The census flags three statistics-adjacent units sitting inside non-statistics courses: 6th grade, Unit 11 (Data and statistics); 8th grade, Unit 7 (Data and modeling); Precalculus, Unit 8 (Probability and combinatorics). Will's hold-out ruling names statistics/probability course material; as recorded here, these units ride with their own courses in their tranches and are flagged at this scroll and in the census file, so the boundary of the hold-out stays visible rather than silent.
"""

add_scroll(coord(1, 1, 1, 1), CHARTER)
add_entry(coord(1, 1, 1, 1), "Charter of the baseline Oracle: Will's direction, the distillation discipline, the census summary, and the statistics hold-out", "stipulation")
add_scroll(coord(1, 1, 2, 1), CENSUS)
add_entry(coord(1, 1, 2, 1), "Census of the Khan Academy mathematics curriculum (khanacademy.org/math, fetched 2026-12-09): 91 listed course entries; 24 canonical courses rendered with at least 234 units; the five required inclusions mapped; four statistics courses enumerated-but-held-out", "attributed")
add_scroll(coord(1, 1, 3, 1), PLAN)
add_entry(coord(1, 1, 3, 1), "Tranche plan of the baseline Oracle: tranches follow census order; tranche 1 landed in this book; statistics carried as a held-out line, never a scheduled tranche", "stipulation")
add_scroll(coord(1, 2, 1, 1), GAPS)
add_entry(coord(1, 2, 1, 1), "Census gaps and deferred items: six course pages did not render in leg 1; Kindergarten's own distillation deferred to tranche 2", "open")
add_scroll(coord(1, 2, 1, 2), ADJACENT)
add_entry(coord(1, 2, 1, 2), "Statistics-adjacent units inside non-statistics courses (6th grade Unit 11; 8th grade Unit 7; Precalculus Unit 8) ride with their courses and are flagged, per the recorded reading of the hold-out ruling", "attributed")

# ---------------------------------------------------------------------------
# Registry lists
# ---------------------------------------------------------------------------

STATUS_OF = {"stipulation": "True", "verified": "True", "refuted": "False",
             "attributed": "Unknown", "open": "Unknown", "synthesis": "Unknown",
             "estimate": "Unknown", "construction": "Fiction"}

lists = {"True": [], "False": [], "Unknown": [], "Fiction": []}
for (c, s, b, r) in sorted(entries):
    line = f"- {c} — {s} [{b}]"
    if r is not None:
        line += f" [receipt {r} xxh64:{xxh64_hex(scrolls[r])}]"
    lists[STATUS_OF[b]].append(line)

for i, name in enumerate(["True", "False", "Unknown", "Fiction"]):
    body = f"# Registry: {name}\n\n"
    body += "\n".join(lists[name]) if lists[name] else "None entered."
    add_scroll(coord(1, 1, 4, i + 1), body)

# ---------------------------------------------------------------------------
# Outputs
# ---------------------------------------------------------------------------

out = {c: scrolls[c] for c in sorted(scrolls)}
with open("baseline-source.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False, sort_keys=True)

counts = {}
for (_c, _s, b, _r) in entries:
    counts[STATUS_OF[b]] = counts.get(STATUS_OF[b], 0) + 1
print(f"scrolls: {len(scrolls)} (claim {len(scrolls) - 4}, registry 4)")
print(f"entered: {len(entries)} — {counts}")
print(f"receipts bound: {sum(1 for e in entries if e[3] is not None)}")
