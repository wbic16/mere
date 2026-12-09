#!/usr/bin/env python3
"""Assemble the full mvt-source.json: framing scrolls + registry around the
generated records/compositions in book-parts.json."""
import json, sys
sys.path.insert(0, "/home/wbic16/mvt-build")
from xxh import xxh64_hex
from collections import Counter

parts = json.load(open("/home/wbic16/mvt-build/book-parts.json"))
scrolls = dict(parts["scrolls"])
st = parts["stats"]
data = json.load(open("/home/wbic16/mvt-build/census2.json"))
classes = sorted(data["classes"], key=lambda c: c["name"])
N = len(classes)
COMMIT = "81afe3a0946c01d15986110352287a067ed4f2e4"
BASE = "1.1.1/1.1.1"
def comp_coord(i): return f"{BASE}/1.2.{13 + i}"
def rec_coord(i): return f"{BASE}/1.3.{i + 1}"
idx = {c["name"]: i for i, c in enumerate(classes)}
funlike = Counter(b for c in classes for b in c["binders_external"]).get("FunLike", 0)
ext_top = Counter(p for c in classes for p in c["external_parents"]).most_common(7)

S = {}
S[f"{BASE}/1.1.1"] = """# MinimumViableTypes \u2014 Mere's reform of the Mathlib type classes

Will's direction (2026-12-09): "The first step for Mere is to reform the 1500 type classes from mathlib into the MinimumViableTypes of Mere. We'll store them in mvt.phext. Every mathlib type class gets an entry, and a pointer to its natural composition." His amendment: "We'll parameterize our mere types so we can express all of mathlib in minimal form." The census ran under his approval, given in plain words: "approved - we are processing lean data into mere" \u2014 the cloned Mathlib sources were parsed as inert text by our own parser; nothing in the clone was executed, built, or loaded, and Lean was neither installed nor run.

The book holds every type class of Mathlib at commit 81afe3a0 twice: a census record (series 1.3 \u2014 the evidence: declaration site, parents, hypothesis binders, fields marked as maps or laws) and a composition (series 1.2 \u2014 the judgement: which of the four parameterized forms the class instantiates, at which parameter values, with pointers to the entries it composes from). Each composition entry is bound by receipt to its record. Seven inductive classes take no form; each stands as a named exception with its reason. The registry (series 1.4) enters every scroll under Mere's grammar: one status, one basis.
"""
S[f"{BASE}/1.2.1"] = """# The spanning set: sorts, maps, laws

Mathlib's type classes vary along three axes and no more: the SORTS a class speaks of (carriers, closed under products and power sets), the MAPS it declares (operations and relations alike \u2014 both are functions into a sort or into Prop), and the LAWS it imposes (propositions over the maps). A class is therefore fixed by two questions: does it add maps of its own, and does it add laws of its own? The four answers are the four forms of this book \u2014 \u03a3 (maps, no laws), A (maps and laws), \u039b (laws only; the maps arrive by composition), B (neither; the class is its composition, or an atom). Everything else the census measured \u2014 how the sorts are arranged, whether the class is valued in Sort or in Prop \u2014 is a parameter, not a form.

Minimality: fewer forms merge cells that differ in whether a class adds data, and that is the one distinction a composition system cannot erase \u2014 a pointer supplies another class's maps, never the fact of whether this class declared its own. More forms split on parameter values (a two-sort signature is a signature with arrangement 2), which is what parameters are for. Four forms, two parameters: the whole library, 2,032 classes, instantiates.
"""
S[f"{BASE}/1.2.2"] = f"""# The census

Instrument: census.py, a text parser written for this task; the Mathlib sources of the clone at ~/mvt-census/mathlib4 on aletheia-core were read as inert text only. Commit {COMMIT} (2026-12-08). Files parsed: 8,762 .lean files under Mathlib/.

The census finds {N} type classes: {N - 1} declared by the class keyword (3 of them class abbrev, 7 class inductive) and 1 declared as an @[class] structure (MeasurableSpace). Of the {N}: valued in Prop {st['valued']['Prop']} (1,350 by sort ascription, the rest by inference \u2014 a class carrying no data is a proposition), valued in Sort {st['valued']['Sort']}. Forms: \u03a3 {st['forms']['\u03a3']}, A {st['forms']['A']}, \u039b {st['forms']['\u039b']}, B {st['forms']['B']}, exceptions {st['forms']['EXC']}. 1,475 classes extend nothing; the deepest extends-chain is 12 (RCLike).

Against the figure of record \u2014 "1,500+", from Leonardo de Moura's slide \u2014 the census count is 532 above the 1,500 mark. The slide's figure is a floor the library has grown past; the census governs.
"""
S[f"{BASE}/1.2.3"] = """# Method, and its blind spots

A field is a law when its type is a proposition, read by shape: the codomain (after \u2200-binders are stripped) carries a relation (=, \u2264, <, \u2194, \u2260, \u2208, \u2286, \u2223), or begins with \u2203, or its head is a known proposition \u2014 a Prop-valued class of the census, or a named Prop-valued head (Nonempty, Function.Surjective, IsCompact, GaloisConnection, and their kin) \u2014 or its head is a sibling field of the same class valued in Prop (a predicate the class itself declares, like IsOpen). Every other field is a map. Valuedness: Prop when ascribed, else inferred \u2014 a class that carries no data (no data fields, no data-carrying parent) is Prop-valued. Arrangement is read from binders and field shapes by the stated rules (dep2, cat, 1+P, rel, 2, else 1).

Blind spots, named: a field whose type is a Prop-valued *definition* outside the named head list reads as a map (the census sees classes, not definitions); parents written against section variables (W.IsMultiplicative, P.IsReduced) do not resolve to declarations and stand as external names; 16 field lines in 11 classes resisted the field parser and stand raw in their records; 8 field types are truncated at 240 characters in the records. Nothing was smoothed over: what the census could not read, the book shows unread.
"""
def form_scroll(code, name, body):
    return f"# Form {code} \u2014 {name}\n\n{body}\n"
S[f"{BASE}/1.2.4"] = form_scroll("\u03a3", "signature",
    "Parameters: arrangement, valuedness, maps. A \u03a3 instantiation names the maps a class declares and asserts nothing over them: pure signature. 547 classes instantiate \u03a3 \u2014 operation bundles (Mul-style classes and their kin across the library) whose whole content is the operations themselves.")
S[f"{BASE}/1.2.5"] = form_scroll("A", "articulated",
    "Parameters: arrangement, valuedness, maps, laws. An A instantiation names its maps and the laws it lays over them in the same breath: the algebraic heart of the library, and its structured spaces (TopologicalSpace is A: the map IsOpen, three laws). 188 classes instantiate A.")
S[f"{BASE}/1.2.6"] = form_scroll("\u039b", "law",
    "Parameters: arrangement, valuedness, laws. A \u039b instantiation adds laws only; every map it constrains arrives through its composition pointers or its hypothesis binders. This is the library's center of mass \u2014 1,079 classes, Group among them (one law, inv_mul_cancel, over the monoid it composes). Mathlib is mostly properties laid over a small stock of signatures.")
S[f"{BASE}/1.2.7"] = form_scroll("B", "bundle",
    "Parameters: arrangement, valuedness. A B instantiation adds neither maps nor laws: the class is exactly the composition of its parents \u2014 Field is B, CommRing and DivisionRing bundled \u2014 or, with no parents, an atom: a named sort with no declared content. 211 classes instantiate B.")
S[f"{BASE}/1.2.8"] = """# The parameters

Two parameters, fixed once for every form. Arrangement \u2014 how the class's sorts stand: 1 (one carrier), 2 (two independent carriers), dep2 (two sorts, the second dependent on the first \u2014 objects and their morphisms; exactly Category and CategoryStruct), rel (parameterized over a relation on one carrier), 1+P (one carrier and its power sort \u2014 collections of subsets, filters; the topological and measure classes), cat (stated over a category taken as hypothesis \u2014 the category-theory classes). Census distribution: 1 \u00d7 1,860; 2 \u00d7 70; cat \u00d7 72; rel \u00d7 23; 1+P \u00d7 5; dep2 \u00d7 2. Valuedness \u2014 the sort the class itself lives in: Prop (1,457) or Sort (575).

Parameters are values, not forms: a two-sort signature and a one-sort signature are the same form at different settings, which is the whole of the amendment \u2014 express all of Mathlib in minimal form by parameterizing, not by multiplying forms.
"""
S[f"{BASE}/1.2.9"] = f"""# Exceptions: the inductive classes

Seven classes are declared `class inductive`; their content is constructors, not fields, and no form of this book instantiates them: {', '.join(st['exceptions'])}. Each stands in the book as a named exception: its census record (constructors included), its composition scroll marked EXCEPTION with the reason, its pointers intact. The exception count is {len(st['exceptions'])} of {N} \u2014 0.34%. A class the schema cannot express is refused by name, never given a bespoke form in silence.
"""
S[f"{BASE}/1.2.10"] = f"""# Compression, measured honestly

The naive form of this corpus \u2014 one prose entry per class, naming the class, its site, its parents, and each field with its type, written as sentences \u2014 measures {st['naive_bytes']:,} bytes. The MVT entries measure {st['mvt_entry_bytes']:,} bytes: {st['avg_entry_bytes']} bytes per class across record, composition, and both registry lines. The reform is larger than the naive corpus, not smaller: it keeps the evidence (every field, every site) and adds the composition judgement the naive form lacks.

The compression is in the type system, not the bytes: {N} ad-hoc declarations become 4 parameterized forms \u2014 a 508-to-1 reduction in the number of distinct type shapes a reader (or a kernel) must hold \u2014 at 12 parameter settings (6 arrangements \u00d7 2 valuednesses). What Mere buys is not a smaller book; it is that every class in the library is now one instantiation of a form stated once.
"""
S[f"{BASE}/1.2.11"] = f"""# The external atoms

The composition graph does not bottom out inside Mathlib. {st['external_parents_distinct']} parent names and {st['external_binders_distinct']} hypothesis names in the census resolve to no declaration in Mathlib's source: they are Lean core or Batteries classes, the syntactic bedrock the library itself stands on. The most-extended: {', '.join(f'{n} (\u00d7{c})' for n, c in ext_top)}. FunLike \u2014 taken as a hypothesis by {funlike} classes \u2014 is declared nowhere in Mathlib's source at all. The entries name these atoms as external; giving them MVT entries of their own is work over the Lean core and Batteries sources, not over this census.
"""
S[f"{BASE}/1.2.12"] = """# Census surprises

MeasurableSpace is the only @[class] structure in the library \u2014 every other class uses the class keyword. 71.7% of the library's classes are Prop-valued: most of what Mathlib calls its structures are properties. Composition runs through hypotheses more than through extends: 1,475 of 2,032 classes extend nothing, while TopologicalSpace alone is taken as an instance hypothesis by 233 classes \u2014 the extends-graph is the library's skeleton, but the hypothesis-graph is its musculature. The extends-hierarchy is wide, not deep: the longest chain is 12 (RCLike), and 1,550 classes sit at depth 0. In this snapshot Monoid extends the syntactic classes directly \u2014 One, Mul, Semigroup, MulOneClass, NPow \u2014 its power operation arriving as a defaulted field, a reminder that the census reads the source as written, not as remembered.
"""
for k, v in S.items():
    scrolls[k] = v

# ---------------- registry ----------------
def short(nm): return nm.rsplit(".", 1)[-1]
def rec_line(i):
    c = classes[i]
    return f"- {rec_coord(i)} \u2014 Census record: Mathlib class {c['name']} at {c['file']}:{c['line']} (mathlib4 @ 81afe3a0) [attributed]"
def comp_line(i):
    c = classes[i]
    g = json.load(open("/home/wbic16/mvt-build/census2.json"))  # not used; placeholder guard
    return None
# recompute composition lines with the generator's logic (forms/arr from book scrolls are authoritative;
# parse them back out of the composition scroll text to avoid divergence)
import re
def comp_line2(i):
    c = classes[i]
    text = scrolls[comp_coord(i)]
    if "Exception \u2014 no form" in text:
        m = re.search(r"Arrangement (\S+); valued (\w+)", text)
        claim = f"{c['name']} = EXCEPTION (inductive class; content by constructors) [{m.group(1)}, {m.group(2)}]"
    else:
        m = re.search(r"Form (\S+) \[(\S+), (\w+)\]", text)
        ps = ", ".join(short(p) for p in c["resolved"][:4])
        if len(c["resolved"]) > 4: ps += f", +{len(c['resolved']) - 4} more"
        claim = f"{c['name']} = {m.group(1)}[{m.group(2)}, {m.group(3)}] \u2218 {ps if ps else '\u2014'}"
    h = xxh64_hex(scrolls[rec_coord(i)])
    return f"- {comp_coord(i)} \u2014 {claim} [synthesis] [receipt {rec_coord(i)} xxh64:{h}]"

true_entries = [
    f"- {BASE}/1.1.1 \u2014 MinimumViableTypes: every Mathlib type class, reformed as an instantiation of one of four parameterized Mere type forms [stipulation]",
    f"- {BASE}/1.2.2 \u2014 Census of mathlib4 @ 81afe3a0: 2,032 type classes in 8,762 files, parsed as inert text [verified]",
    f"- {BASE}/1.2.4 \u2014 Form \u03a3 (signature): a class that adds maps and no laws [stipulation]",
    f"- {BASE}/1.2.5 \u2014 Form A (articulated): a class that adds maps and laws over them [stipulation]",
    f"- {BASE}/1.2.6 \u2014 Form \u039b (law): a class that adds laws only; its maps arrive by composition [stipulation]",
    f"- {BASE}/1.2.7 \u2014 Form B (bundle): a class that adds neither maps nor laws; it is its composition, or an atom [stipulation]",
    f"- {BASE}/1.2.8 \u2014 MVT parameters: arrangement (1, 2, dep2, rel, 1+P, cat) and valuedness (Sort, Prop) [stipulation]",
]
unknown_head = [
    f"- {BASE}/1.2.1 \u2014 The spanning set is rank 3 (sorts, maps, laws); its realized cells are four parameterized forms [synthesis]",
    f"- {BASE}/1.2.3 \u2014 Field kinds, valuedness, and arrangements in this book are read by the stated census rules, with the stated blind spots [synthesis]",
    f"- {BASE}/1.2.9 \u2014 Seven inductive classes take no MVT form; each is a named exception, its content given by constructors [synthesis]",
    f"- {BASE}/1.2.10 \u2014 The reform compresses the type system, not the bytes: 2,032 declarations become 4 forms; the entries total 2,270,193 B against a 498,818 B naive prose corpus [estimate]",
    f"- {BASE}/1.2.11 \u2014 98 parent names and 61 hypothesis names resolve to no Mathlib declaration; they are Lean core or Batteries classes [attributed]",
    f"- {BASE}/1.2.12 \u2014 Census surprises: one @[class] structure (MeasurableSpace); FunLike declared nowhere in Mathlib's source; composition by hypothesis outweighs composition by extends [synthesis]",
]
unknown = list(unknown_head)
for i in range(N):
    unknown.append(rec_line(i))
    unknown.append(comp_line2(i))

scrolls[f"{BASE}/1.4.1"] = f"""# Registry \u2014 MinimumViableTypes

Every scroll of this book is entered exactly once, under one status and one basis. True (1.4.2): the charter, the census, the four forms, the parameters. False (1.4.3): empty. Unknown (1.4.4): the derivation, the method, the exceptions, the compression estimate, the external atoms, the surprises \u2014 and all {N} census records (attributed to the Mathlib source at 81afe3a0) with their {N} compositions (synthesis), each composition bound by receipt to its record. Fiction (1.4.5): empty \u2014 this book constructs nothing.
"""
scrolls[f"{BASE}/1.4.2"] = "# Registry: True\n\n" + "\n".join(true_entries) + "\n"
scrolls[f"{BASE}/1.4.3"] = "# Registry: False\n\n(No entries: nothing in this book stands refuted.)\n"
scrolls[f"{BASE}/1.4.4"] = "# Registry: Unknown\n\n" + "\n".join(unknown) + "\n"
scrolls[f"{BASE}/1.4.5"] = "# Registry: Fiction\n\n(No entries: this book constructs nothing.)\n"

json.dump(scrolls, open("/home/wbic16/mvt-build/mvt-source.json", "w"), ensure_ascii=False)
total = sum(len(v.encode()) for v in scrolls.values())
print(f"scrolls: {len(scrolls)}; framing+registry+entries bytes: {total:,}")
print(f"unknown registry scroll: {len(scrolls[BASE + '/1.4.4'].encode()):,} bytes")
print("sample unknown lines:")
for ln in unknown[:7]: print(" ", ln)
print(" ", unknown[1000]); print(" ", unknown[1001])
