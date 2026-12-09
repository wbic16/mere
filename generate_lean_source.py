#!/usr/bin/env python3
"""Generate lean-source.json from the per-section distillation files.

Inputs:  distill-a.json .. distill-e.json beside this script — each
         {"section", "section_title", "lessons":[{id, title, url,
         builds_on[], claims[]}]} distilled from the live course at
         https://www.leanmath.ai/ (fetched 2026-12-09).
Output:  lean-source.json — flat map of 9D coordinate -> scroll text,
         the source of truth for build_lean_phext.py.

Layout (Book 1 = front matter; chapters 2-6 = sections A-E):
  1.1.1/1.1.1/1.1.1  charter                 [stipulation]
  1.1.1/1.1.1/1.2.1  census                  [verified — our own fetch]
  1.1.1/1.1.1/1.3.1  the route map (edges)   [verified — as published]
  1.1.1/1.1.1/1.4.1  registry intro          (unentered, house rule)
  1.1.1/1.1.1/1.4.2  Registry: True          (unentered)
  1.1.1/1.1.1/1.4.3  Registry: False         (unentered)
  1.1.1/1.1.1/1.4.4  Registry: Unknown       (unentered)
  1.1.1/1.1.1/1.4.5  Registry: Fiction       (unentered)
  1.1.1/1.1.1/<ch>.1.1        section intro  [verified]
  1.1.1/1.1.1/<ch>.<l+1>.1   lesson record   [verified]
  1.1.1/1.1.1/<ch>.<l+1>.<k> claim k (k>=2)  [attributed]

Copyright (c) 2026 Phext, Inc.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECTIONS = ["a", "b", "c", "d", "e"]
FETCH_DATE = "2026-12-09"


def coord(ch, sec, scr):
    return f"1.1.1/1.1.1/{ch}.{sec}.{scr}"


def main():
    distill = {}
    for s in SECTIONS:
        with open(os.path.join(HERE, f"distill-{s}.json"), encoding="utf-8") as f:
            distill[s.upper()] = json.load(f)

    lessons = {}  # id -> lesson record (with section letter)
    order = []    # lesson ids in course order
    for s in SECTIONS:
        S = s.upper()
        for les in distill[S]["lessons"]:
            les = dict(les)
            les["section"] = S
            lessons[les["id"]] = les
            order.append(les["id"])

    # Normalise builds_on labels ("B2 · Propositions and proofs") to ids.
    def edge_id(label):
        m = re.match(r"\s*([A-E]\d+)\b", label)
        return m.group(1) if m else None

    edges = {}
    for lid, les in lessons.items():
        ids = []
        for lab in les.get("builds_on", []):
            e = edge_id(lab)
            if e is None:
                print(f"WARN: unparseable builds_on label on {lid}: {lab!r}")
                continue
            if e not in lessons:
                print(f"WARN: builds_on target {e} of {lid} not in census")
                continue
            ids.append(e)
        edges[lid] = ids
    total_edges = sum(len(v) for v in edges.values())
    total_claims = sum(len(les["claims"]) for les in lessons.values())

    # Coordinates for every lesson: chapter = section index + 2,
    # section-in-chapter = lesson index within section + 2 (1 = intro),
    # scroll 1 = record, scrolls 2.. = claims.
    lesson_coord = {}
    for si, s in enumerate(SECTIONS):
        S = s.upper()
        ch = si + 2
        for li, les in enumerate(distill[S]["lessons"]):
            lesson_coord[les["id"]] = (ch, li + 2)

    scrolls = {}
    true_entries = []    # (coord, one-line claim, basis)
    unknown_entries = [] # (coord, one-line claim)  basis attributed

    # ---- Book 1: front matter -------------------------------------------
    charter = """# Charter — lean.phext, the leanmath.ai course in Mere

Copyright (c) 2026 Phext, Inc.

This book incorporates the lessons of the course "Learn Lean through code and mathematics" at leanmath.ai into Mere, at Will Bickford's direction (2026-12-09: "incorporate the lessons from that site into mere as well").

The book is DESCRIPTION, not evidence. Lean is exiled as evidence in this house: no Lean artifact, and no statement in this book, carries any evidence weight for any mathematical claim. What stands here is what Lean IS — its concepts, definitions, and machinery, as its own teachers present them — the same standing the Lean-versus-Mere comparison book holds. A reader who wants the standing of a mathematical claim looks in the baseline Oracle or the research book, never here.

Basis discipline: the course's statements about Lean stand attributed to leanmath.ai; Lean's own definitions are reported as Lean's stipulations, attributed as such. Nothing stands verified except what we checked ourselves: the census of the course (its sections, lessons, and titles) and the route map's builds-on edges, exactly as published. No claim in this book carries a receipt: its evidence lives at the source, and the registry says so by leaving every entry unbound.

Scope: the course publishes each lesson twice — a Learn page, the course's main line, and a detailed companion that goes further. This book distills the Learn line. The companions exist and are named in the census; they are not distilled here.
"""
    scrolls[coord(1, 1, 1)] = charter
    true_entries.append((coord(1, 1, 1),
        "Charter of lean.phext: the leanmath.ai course incorporated into Mere as description, not evidence, under the exile boundary",
        "stipulation"))

    census_lines = [
        "# Census: the leanmath.ai course as found live",
        "",
        f"Source: https://www.leanmath.ai/ — index and every lesson page fetched {FETCH_DATE}, public pages only, nothing executed.",
        "",
        f"The course as found: 5 sections, {len(order)} lessons, {total_edges} published builds-on edges, distilled here into {total_claims} attributed claims.",
        "",
    ]
    for s in SECTIONS:
        S = s.upper()
        d = distill[S]
        census_lines.append(f"## {S} · {d['section_title']} ({len(d['lessons'])} lessons)")
        census_lines.append("")
        for les in d["lessons"]:
            census_lines.append(f"- {les['id']} {les['title']}")
        census_lines.append("")
    census_lines += [
        "Delta against the commissioning brief: the brief named 44 lessons; the live index lists 42 (A 10, B 9, C 9, D 7, E 7). The live site governs; the difference is recorded here, not smoothed over.",
        "",
        "Each lesson also carries a detailed companion page (the index's \"Go deeper\" line). The companions are part of the course as published; this book distills the Learn line only.",
        "",
    ]
    scrolls[coord(1, 2, 1)] = "\n".join(census_lines)
    true_entries.append((coord(1, 2, 1),
        f"Census of the leanmath.ai course as found live {FETCH_DATE}: 5 sections, {len(order)} lessons, {total_edges} published builds-on edges (the brief's 44 lessons corrected to the live 42)",
        "verified"))

    route_lines = [
        "# The route map — builds-on edges as published",
        "",
        "The course publishes, for each lesson, the lessons it builds on. Those edges are the course's dependency structure; they are carried here as data, one pointer per edge, each target naming the lesson record's coordinate in this book. Edge count: "
        f"{total_edges}.",
        "",
    ]
    for s in SECTIONS:
        S = s.upper()
        d = distill[S]
        route_lines.append(f"## {S} · {d['section_title']}")
        route_lines.append("")
        for les in d["lessons"]:
            lid = les["id"]
            tgts = edges[lid]
            if tgts:
                desc = "; ".join(
                    f"{t} at {coord(*lesson_coord[t], 1)}" for t in tgts)
                route_lines.append(f"- {lid} {les['title']} builds on: {desc}.")
            else:
                route_lines.append(f"- {lid} {les['title']} builds on: nothing — an entry point of the course.")
        route_lines.append("")
    scrolls[coord(1, 3, 1)] = "\n".join(route_lines)
    true_entries.append((coord(1, 3, 1),
        f"The route map of the leanmath.ai course: all {total_edges} published builds-on edges carried as dependency pointers to lesson records",
        "verified"))

    # ---- Chapters 2-6: the sections --------------------------------------
    for si, s in enumerate(SECTIONS):
        S = s.upper()
        d = distill[S]
        ch = si + 2
        roster = "; ".join(f"{les['id']} {les['title']}" for les in d["lessons"])
        intro = (f"# Section {S} — {d['section_title']}\n\n"
                 f"The course's section {S}, \"{d['section_title']}\": "
                 f"{len(d['lessons'])} lessons, as published at leanmath.ai "
                 f"(fetched {FETCH_DATE}): {roster}.\n")
        scrolls[coord(ch, 1, 1)] = intro
        true_entries.append((coord(ch, 1, 1),
            f"Section {S} of the leanmath.ai course is \"{d['section_title']}\", {len(d['lessons'])} lessons as published",
            "verified"))
        for li, les in enumerate(d["lessons"]):
            lid = les["id"]
            sec = li + 2
            tgts = edges[lid]
            if tgts:
                desc = "; ".join(
                    f"{t} ({lessons[t]['title']}) at {coord(*lesson_coord[t], 1)}"
                    for t in tgts)
                edge_text = f"Builds on: {desc}."
            else:
                edge_text = "Builds on: nothing — an entry point of the course."
            record = (f"# {lid} — {les['title']}\n\n"
                      f"Section {S} · {d['section_title']}, lesson {li + 1} of {len(d['lessons'])} of the leanmath.ai course.\n\n"
                      f"Source: {les['url']}\n\n"
                      f"{edge_text}\n\n"
                      f"The lesson's distilled claims stand in the {len(les['claims'])} scrolls after this one.\n")
            scrolls[coord(ch, sec, 1)] = record
            true_entries.append((coord(ch, sec, 1),
                f"Lesson {lid} of the leanmath.ai course is \"{les['title']}\"; its published builds-on edges are: "
                + (", ".join(tgts) if tgts else "none"),
                "verified"))
            for k, claim in enumerate(les["claims"]):
                statement = claim.strip()
                if statement.endswith("[attributed]"):
                    statement = statement[: -len("[attributed]")].rstrip()
                csc = coord(ch, sec, k + 2)
                scrolls[csc] = (f"# {lid} — {les['title']} — claim {k + 1}\n\n"
                                f"{statement}\n")
                unknown_entries.append((csc, statement))

    # ---- Registry ---------------------------------------------------------
    intro_reg = """# The registry

This section is the registry for lean.phext: one entry per claim-bearing scroll, rendered as four lists — True, False, Unknown, Fiction — each entry naming its scroll's coordinate, its one-line claim, and its basis.

The lesson claims stand as attributions: they report what the course teaches, and attribution is the whole of their standing — the exile boundary stated in the charter (1.1.1/1.1.1/1.1.1) is what keeps them there. The census, the route map, and the lesson records stand verified: they are our own fetch, checked against the live site at the filing. The charter stands as a stipulation: it is ours to state. The section's own pages are not listed in their own lists; by the standing rule inherited from MOAT, they are entered by self-entry as True on a stipulation basis. Every scroll outside this section is listed exactly once. No entry carries a receipt: this book's evidence lives at its source.
"""
    scrolls[coord(1, 4, 1)] = intro_reg

    def reg_list(title, entries, empty_text):
        lines = [f"# Registry: {title}", ""]
        if entries:
            for c, claim, basis in entries:
                lines.append(f"- {c} — {claim} [{basis}]")
        else:
            lines.append(empty_text)
        lines.append("")
        return "\n".join(lines)

    scrolls[coord(1, 4, 2)] = reg_list("True", true_entries, "None.")
    scrolls[coord(1, 4, 3)] = reg_list("False", [],
        "The False list stands empty. This book refutes nothing: it describes a course, and a description is not a refutation.")
    unk = [(c, claim, "attributed") for c, claim in unknown_entries]
    scrolls[coord(1, 4, 4)] = reg_list("Unknown", unk, "None.")
    scrolls[coord(1, 4, 5)] = reg_list("Fiction", [],
        "The Fiction list stands empty. Nothing in this book is an invented entity held for exposition: it describes Lean as its teachers present it, and labels the description as theirs.")

    # Legibility budget: warn on oversized claim scrolls.
    for c, text in scrolls.items():
        n = len(text.encode("utf-8"))
        if n > 4096:
            print(f"WARN: scroll {c} is {n} bytes, over the 4,096 B legibility budget")

    out = os.path.join(HERE, "lean-source.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(scrolls, f, indent=1, ensure_ascii=False, sort_keys=True)
    print(f"lean-source.json: {len(scrolls)} scrolls "
          f"({len(true_entries)} True entries, {len(unknown_entries)} Unknown entries, "
          f"{total_edges} edges, {len(order)} lessons)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
