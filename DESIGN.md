# Mere — Design

*The distilled genesis of MOAT, as a design. Everything here is either
in `genesis.phext` as a founding scroll or in `src/main.rs` as running
code; this document is the map between them.*

## 1. What Mere is

A minimal math oracle. An oracle, in this house, is a body of claims
held at epistemic fidelity: every claim classified, every classification
grounded, every movement between classifications licensed by a receipt.
Mere is the smallest system that holds claims that way — small enough
that its entire trust surface (the input bytes and the validator's
code) can be read whole by the human who stands behind the verdict.

Mere is the genesis of MOAT in the literal sense: MOAT's corpus
(`research.phext`) grew the discipline across 125 papers; Mere
distills the discipline out of the corpus and holds it alone, so the
corpus can be re-derived — and continuously reframed — against it.

## 2. The minimal kernel

### 2.1 Claims are scrolls

A claim lives as a phext scroll at a 9D coordinate
(`Library.Shelf.Series/Collection.Volume.Book/Chapter.Section.Scroll`).
A proof, in Mere, is a scroll (or a scroll set) offered against a
claim. There is no other representation: no AST dump, no proof term in
a binary format, no extracted model. The scroll is the claim; the
scroll is the proof; the coordinate is the address both are cited by.

### 2.2 One status, on a basis

Every claim-bearing unit carries exactly one status — **True, False,
Unknown, Fiction** — assigned by a **basis code** that constrains which
status it may take:

| basis | stands |
|---|---|
| stipulation, verified | True |
| refuted | False |
| attributed, open, synthesis, estimate | Unknown |
| construction | Fiction |

The basis is the receipt kind: True stands on stipulation or a
verification receipt; False on a refutation receipt; Fiction on being
a deliberate construction; Unknown on attribution, openness, our own
labeled inference, or calibrated estimate. A status that violates its
basis row is an accuracy defect by definition.

### 2.3 The registry

The registry is the oracle's organized form: one entry per
claim-bearing unit — coordinate, one-line claim, status, basis —
rendered inside the phext itself as four list scrolls (`# Registry:
True`, and so on) in a registry section. The section's own pages are
entered by self-entry (True/stipulation): a registry cannot list
itself without regress, and the convention is a contract term printed
in the open, not a hidden premise. There is no sidecar, no JSON
registry, no second source of truth.

### 2.4 The seven founding laws

Distilled from TLUF's property set (itself distilled from the MVO
rules when Lean was exiled):

1. **Totality** — every unit entered exactly once; every entry names a
   unit that exists.
2. **Uniqueness** — no unit on more than one entry.
3. **Basis legality** — every basis is one of the eight codes, standing
   where its row allows.
4. **Receipt-backed** — no standing stands bare.
5. **No deletions** — retirement is relocation with a redirect, never
   removal.
6. **Legal transitions only** — standings move only along
   receipt-licensed edges; no edge enters True without a verification
   receipt; Fiction never goes directly to True; every transition is
   recorded.
7. **No silent rewrites** — a surviving entry's claim text does not
   change in place.

The founding kernel enforces laws 1–4 mechanically (they are the two
checks of §3). Laws 5–7 are properties of a *pair* of states (before →
after); they bind every restructure and are decided by the same
discipline in preservation mode, as TLUF already does for MOAT. The
genesis states all seven as law from day one: the kernel grows into
its laws, never around them.

### 2.5 The validator

`mere <file.phext>`:

1. Loads the phext through libphext (the house line; the only other
   dependency is xxhash-rust, for the input fingerprint).
2. Enumerates the claim scrolls and the registry section.
3. Runs the two founding checks:
   - **one-status** — every scroll outside the registry section is
     entered exactly once; no duplicates, no phantom entries, no
     section page listed in its own lists.
   - **basis legality** — every entry names a basis; the basis is one
     of the eight codes; the list it stands in is the list its basis
     row allows.
4. Prints **TIME TO VALIDATE** as the headline line, then the counts
   by status, the two checks' verdicts, and the overall verdict —
   VALID, or NOT VALID with every violation named by coordinate.

Deterministic apart from the clock: the same input yields the same
verdict, and the verdict prints `assumptions: none` — the input bytes
and this code are the whole argument.

## 3. Time to validate

The headline metric is the wall-clock interval from the input bytes
arriving to the verdict standing — read, parse, checks, all of it,
nothing excluded. It is printed on every run because it is the
operation the whole system exists to perform: validation is what the
reframing loop does forever, and the loop can only run as often as
validation is cheap.

First measurements (founding day, 2026-12-06, this VM):

- `genesis.phext` — 14 scrolls, 10,904 bytes: **25.056 ms**
- `research.phext` — 2,885 scrolls, 6,692,202 bytes: **128.375 ms**

The second number is the design's proof of shape: MOAT's entire
corpus — 2,879 entered claims at four-status fidelity — re-validates
in about an eighth of a second, from its readable form alone.

## 4. The legibility gate

Legibility is a hard gate, not a preference. An artifact a human
cannot read whole is not a proof in Mere, whatever the machine says.

Mere has **one form — the readable form**. There is no compiled
shadow: no second, machine-only representation the verdict secretly
rests on. This rule is a measured refusal, not an aesthetic one. The
2026-12-02 census of the Lean world found a project's compiled
checked form costing ~41× its source per claim unit (96,102 bytes per
declaration all-in, against ~2,325 bytes per registry entry in MOAT's
only form) — and the compiled form is not readable at all. Lean buys
its certainty with a shadow 41× the size of the thing it certifies,
which no human can inspect. Mere declines the trade at the root:

- if it cannot be read, it cannot be entered;
- if it is entered, it can be read — all of it, by a person, in one
  sitting.

This also bounds the validator itself: `src/main.rs` is kept small
enough to read in one sitting, because the code is part of the trust
surface. A validator nobody can read is a compiled shadow wearing a
source costume.

## 5. The target pair

Two design targets, each with an operational meaning and a falsifier:

- **99% machine accuracy.** On a calibration corpus — a set of
  artifacts whose correct verdicts are established independently of
  the validator, by hand — the validator's verdicts agree with ground
  truth at ≥99%. *Falsifier:* one measured corpus run below 99%.
- **100% human legible.** Every artifact in the corpus passes the
  read-whole test: a human reader can read the entire artifact and
  state what it claims and why the verdict follows. *Falsifier:* one
  artifact that fails the test.

Until the calibration corpus exists and both numbers are measured on
it, the pair stands in the genesis registry as what it is: an
**estimate**, Unknown — a target the design must hit, not a result it
has achieved. The genesis does not grade its own homework.

## 6. Deliberately not in Mere

- **No Lean, in any form.** No Lean builds, artifacts, or evidence
  weight. Exiled for cause (kernel holes #14806/#14807/#14838,
  CVE-2026-72711, CVE-2026-72844, lean4#16198); the return condition
  is AGI at ≤20 watts.
- **No compiled form.** No olean-analogue, no bytecode, no cached
  verdicts standing in for re-validation. Re-validate, every time;
  it is cheap — that is the point of the metric.
- **No fifth status, no ninth basis.** The vocabulary is closed. A
  claim that seems to need a new bin is a claim not yet understood.
- **No pruning.** The minimum is a minimum of structure, never of
  content. False claims stay visible as False; retirement is
  relocation with a redirect.
- **No probabilities smeared across bins.** A calibrated estimate is a
  claim standing Unknown on an estimate basis — one bin, named.
- **No tactics, no automation theatre.** Mere decides the bookkeeping
  of standing: what is claimed, on what ground, and whether the
  keeping is accurate. Whether a receipt-backed True is true in the
  world rests on the receipts — checks, reproductions, measurements —
  and Mere says so on its face. That honesty boundary is inherited
  from the MVO model deliberately and kept verbatim in spirit: the
  oracle makes the bookkeeping incorruptible; the evidence standard
  makes the bookkeeping worth trusting.

## 7. The reframing loop

Mere's work is a loop, not a gate:

1. MOAT ingests — a paper, a receipt, a correction.
2. The delta is written: new claims entered, touched claims re-stood
   along legal edges, transitions recorded as events.
3. Mere validates the whole corpus again — totality, uniqueness,
   basis legality — and prints the time it took.
4. The corpus is restructured to the minimum viable oracle for what
   is now known: de-duplicated, linked instead of restated, split
   where one unit's claims no longer share one status. Nothing
   discarded.

Run at every change, the loop *is* the continuous reframing of math
and science that Mere exists for. Being wrong inside it is a
first-class, survivable state: a claim falls True → False on a
refutation receipt and the registry gets *more* accurate, not
invalid. Binary-truth systems have no native state for "held, useful,
possibly wrong," so one contradiction trivializes the edifice. Mere
was built around the state they cannot represent.

## 8. Lineage

- **2026-11-07** — the MVO discipline (MOAT charter rule 14): four
  statuses, eight bases, a registry, restructuring without pruning.
- **2026-11-24** — Lean exiled; TLUF written from first principles to
  decide registry accuracy from the phext itself, totality included —
  the property the Lean model had rested on an extractor instead of
  the proof.
- **2026-12-06** — Mere founded: the discipline distilled out of the
  corpus into its own oracle, with time-to-validate as its headline
  and legibility as its gate.

---

Copyright (c) 2026 Phext, Inc.
