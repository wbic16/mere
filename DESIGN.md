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

The founding kernel enforces laws 1–4 mechanically (they are the
checks of §2.5). Laws 5–7 are properties of a *pair* of states
(before → after); since the hardening leg (2026-12-06) they are
enforced mechanically too, by preserve mode (§2.6) — the same
discipline TLUF applies to MOAT. The genesis states all seven as law
from day one: the kernel grows into its laws, never around them.

### 2.5 The validator

`mere <file.phext>`:

1. Loads the phext through libphext (the house line; the only other
   dependency is xxhash-rust, for the input fingerprint and receipt
   hashes).
2. Enumerates the claim scrolls and the registry section.
3. Runs four checks:
   - **one-status** — every scroll outside the registry section is
     entered exactly once; no duplicates, no phantom entries, no
     section page listed in its own lists, and no coordinate
     materialized twice in the byte stream.
   - **basis legality** — every entry names a basis; the basis is one
     of the eight codes; the list it stands in is the list its basis
     row allows.
   - **receipt binding** — an entry may carry a receipt pointer as a
     second bracketed token, `[receipt <coordinate>
     <algorithm>:<hash>]`; when present, the kernel verifies the
     receipt scroll exists in the book and its text hashes to the
     named value. An entry claiming verified or refuted *without* a
     pointer is counted, not failed: the run prints `receipts: bound
     X, unbound Y`, and the unbound count is the reframing loop's
     work list. (MOAT's corpus carries no pointers yet; hardening
     that invalidated the corpus by fiat would defeat the loop.)
   - **derivation ledgers** — every ledger scroll (§2.7) is audited:
     its conclusion stands True [verified] and binds the ledger by
     receipt; its steps are numbered consecutively from 1; every
     step names a rule and at least one premise; every claim premise
     stands True; no step cites forward, itself, the ledger, or its
     own conclusion. The run prints `derivations: N ledger(s)
     checked`. The kernel audits the ledger's bookkeeping — never
     an inference.
4. Prints a **legibility line**: the largest claim scroll's byte
   size, and how many claim scrolls exceed the house page budget of
   4,096 bytes. A report, not a verdict (§9, class G).
5. Prints **TIME TO VALIDATE** as the headline line, then the counts
   by status, the checks' verdicts, and the overall verdict — VALID,
   or NOT VALID with every violation named by coordinate.

Deterministic apart from the clock: the same input yields the same
verdict, and the verdict prints `assumptions: none` — the input bytes
and this code are the whole argument.

### 2.6 Preserve mode

`mere preserve <before.phext> <after.phext>` decides laws 5–7 on a
pair of books. Preservation is a relation between two valid states:
each book must first validate on its own; if either does not, its
violations are the verdict and no pair check runs. On two valid
books:

- **no deletions** — a claim scroll or a registry entry present
  before and absent after is a violation. The grammar carries no
  retirement-record construct yet, so no absence reads as a legal
  retirement; giving retirement a recorded form is future grammar
  work, named in §9.
- **legal transitions only** — a status change must follow the MVO
  transition table (Unknown→True, Unknown→False, True→False,
  False→Unknown, Fiction→Unknown, Unknown→Fiction), and the after
  entry must carry a bound receipt pointer: the receipt is what
  licenses the edge. An illegal edge, and a legal edge walked
  without its receipt, are both violations.
- **no silent rewrites** — a scroll whose bytes changed while its
  entry's claim and basis stand unchanged, or an entry whose claim
  text changed on the same basis, is a violation. A changed claim is
  a new claim, not an edit.

The output keeps validate mode's shape: TIME TO VALIDATE first, the
transitions listed, the three laws' verdicts, the verdict last.
Identity is legal: `mere preserve book.phext book.phext` reads VALID
with zero transitions.

### 2.7 Derivation ledgers

The comparison of record (COMPARISON.md) concedes Lean its real
strength: its kernel type-checks derivations. Mere's answer is not a
type-checker — §6 fixes the honesty boundary: the kernel decides
bookkeeping, the reader decides arguments. The ledger is the form
that boundary takes when a proof is filed for audit. The census
that called for it — every advantage Lean genuinely has, each with
its native answer or its named gap — is ADVANTAGES.md.

A **derivation ledger** is a scroll carrying one marker line,
`derivation-for: <coordinate>`, naming the claim it grounds,
followed by step lines:

```
step 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from 1.1.1/1.1.1/1.2.1
step 2 [add-succ]: 2 + S(S(0)) = S(2 + S(0)) — from 1.1.1/1.1.1/1.2.2, step 1
```

Each step names its rule (a bracketed tag) and its premises: claim
coordinates, or earlier steps of the same ledger (`step k`, with k
strictly less than the citing step's number). The premise tail is
reserved grammar — a step line's last ` — from ` introduces its
premises, so a statement may carry its own em-dashes.

The kernel's fourth check audits every ledger in the book:

- the conclusion is an entered claim standing True on a verified
  basis, and its entry's receipt pointer names this ledger scroll
  (the pointer's hash is receipt binding's verdict, as always);
- steps are numbered consecutively from 1, and there is at least
  one;
- every step names a rule and at least one premise — a step citing
  nothing is a stipulation in disguise, and stipulations belong in
  claims, not steps;
- every claim premise names an entered claim standing True — a step
  may not consume an Unknown, a False, or a Fiction, and may not
  cite the ledger itself or its own conclusion;
- no step cites forward.

What this buys, stated exactly: a derivation filed as a ledger is
**fully auditable at validation prices**. Every premise the
argument uses stands in the open, at a coordinate, with a standing
the kernel has checked; the chain bottoms out at claims the book
itself holds — stipulations and receipt-grounded claims — because
nothing else may be cited; and the whole structure re-checks on
every validation run, in the same milliseconds as the rest of the
book. An edited ledger breaks its conclusion's receipt; a deleted
premise scroll breaks totality; a premise whose standing falls
breaks the ledger on the next run.

What it does not buy, stated as exactly: the kernel never judges an
inference. A ledger whose steps are bookkeeping-perfect and
mathematically wrong validates — the wrongness is the reader's to
catch, and the ledger's service is that the reader's work is small,
named, and complete: a handful of short steps, each with its rule
and its grounds in the open, instead of a proof term no human can
read. Whether the final step's statement matches the conclusion
claim's statement is likewise the reader's check; the two texts
stand adjacent in the book, and both are short. This is §9 class
G's territory — a readable artifact that is still not a proof — and
the ledger narrows it without closing it: bulk is now per-step and
addressable, but no mechanical test distinguishes a sound step from
a confident one.

House style, beyond the kernel's reach: cite conclusions, not
ledgers. A later derivation consumes the claim a ledger grounded,
by its coordinate — never the ledger scroll itself. The ledger is
evidence, and evidence is what receipts are for.

The worked form lives in `advantages.phext`: two ledgers — the
second consuming the first's conclusion — and a computation
receipt, exercised end to end and validated by the kernel above.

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

Hardening-leg measurements (2026-12-06, same VM; wall-clock varies
run to run):

- `genesis.phext` with its receipt bound — **0.325 ms**, bound 1,
  unbound 0.
- `research.phext` — **104.492 ms**, bound 0, unbound 258 (the
  corpus's verified/refuted entries carry no pointers yet — the
  count is the work list, not a failure).
- the red book — **0.213 ms** to a NOT VALID verdict naming seven
  violations; the red pair under preserve mode — **0.269 ms** to
  five. Refutation is as cheap as validation; that is the point.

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
- **2026-12-06** — the hardening leg: preserve mode (laws 5–7),
  receipt binding, the legibility budget report, and the red book —
  the adversarial fixture corpus of §9.
- **2026-12-08** — the comparison of record (COMPARISON.md,
  comparison.phext): Lean binary in verdict, artifact, and trust;
  Mere non-binary in the same three senses — with derivation
  checking conceded to Lean, plainly.
- **2026-12-08** — the advantages leg: the census of Lean's genuine
  advantages (ADVANTAGES.md), each answered by a phext-native
  replacement or named unanswered; the derivation ledger (§2.7)
  added as the kernel's fourth check, exercised in advantages.phext.

## 9. Hardening — the threat model

Everything above assumes the book is edited in good faith. This
section assumes the opposite. **Adversarial cognition** is a thinking
attacker — human or AI — crafting claims, proofs, receipts, or
registry edits that make Mere certify a false standing or lose track
of a true one. The attack classes, and what stands against each:

**A. Registry manipulation** — duplicate standings, phantom entries,
entries naming scrolls that do not exist. *Killed* by laws 1–4
(one-status and basis legality), with fixtures in the founding test
suite and again in the red book.

**B. Silent rewrite** — a scroll's bytes change while its registry
entry stands unchanged, so the book says one thing and holds
another. *Killed* by preserve mode (law 7), in both its forms: the
scroll-bytes form, and the registry form — an entry whose claim text
changed on the same basis. A change that rides on a re-grounding
(a new basis) is visible in the pair diff by construction; the law
names the *silent* case, and the silent case is closed.

**C. Deletion** — a False claim (knowledge) quietly removed.
*Killed* by preserve mode (law 5): a claim scroll or an entry
present before and absent after is a violation. One honest limit:
the grammar carries no retirement-record construct yet, so preserve
mode treats *every* absence as a deletion. Retirement in MOAT is
relocation with a redirect; giving that move a recorded form inside
Mere's grammar — so a legal retirement stops reading as a deletion —
is future work, named here rather than smoothed over.

**D. Status laundering** — a standing changed along an illegal edge,
or without the receipt that licenses a legal one. *The single-step
form is killed* by preserve mode (law 6): the edge must exist in the
transition table, and the after entry must carry a bound receipt.
**The sequence form is OPEN.** A chain of individually legal,
individually receipted edges can net an effect no single step
permits — Fiction→Unknown→True walks around the table's direct
Fiction→True ban in two licensed steps. Preserve mode sees pairs of
books, not paths through a chain of them; auditing a standing's
whole path — every intermediate state, every receipt — is the open
problem, and it stays open on the record until a path mode exists.

**E. Receipt fraud** — an entry claims verified or refuted, but no
receipt exists, or the receipt does not say what the entry claims.
*Bound, as far as bytes can bind it.* The pointer grammar —
`[receipt <coordinate> <algorithm>:<hash>]` — lets the kernel verify
the receipt scroll exists and its text hashes to the named value;
a forged hash and an absent target are both violations (the red
book carries one of each). Two honest limits. First, an entry with
*no* pointer is counted unbound, not failed — the parent corpus
carries 258 such entries today, and the count is their work list.
Second, the hash is **xxh64, and xxh64 is a fingerprint, not a
collision-resistant hash**: it catches rewrites, miscopying, and
non-adaptive forgery outright; an adversary who can grind 64-bit
collisions is outside this binding's strength. The algorithm label
travels in the grammar for exactly this reason — a future leg can
re-bind every book under a collision-resistant hash without a
grammar change. What binding never does, under any hash: judge
whether the receipt's *contents* support the claim. The kernel
verifies the receipt is the named bytes; whether those bytes prove
the claim is the reader's work. That is the honesty boundary of §6,
and hardening does not move it.

**F. Parser games** — attacks on the segmentation itself. Delimiter
injection: a claim scroll whose text carries raw phext delimiter
bytes, splitting it into a phantom scroll. The parse materializes
the phantom as a real scroll — and totality then catches it standing
unentered (the red book's host scroll does exactly this; the phantom
lands at 1.1.1/1.1.1/1.2.6 and is named). A second scroll claiming a
`# Registry: X` heading is a registry-section-malformed violation.
Coordinate spoofing: entries are matched against the canonical
coordinate strings the parse produces, so a look-alike form
(leading zeros, a near-miss address) lands as a phantom entry while
the real scroll stands missing — both fire. A byte stream that
materializes one coordinate twice is a uniqueness violation in its
own right. (Revisiting a coordinate is inexpressible in a delimiter
stream — coordinates move monotonically — so spoofing reduces to
the entry side, which is covered.) The stub-segmentation class the
house census found in MOAT's Chapter 50 — bytes present that a
parser drops — came from a parser that was not the book's own;
Mere's defense is structural: phokenize *is* the segmentation, and
every scroll it materializes must be entered or the book fails.

**G. Legibility attacks** — a proof readable in form and adversarial
in cognition: the one real leap buried under thousands of trivial
steps, notation shifting meaning mid-proof, a receipt re-runnable
in principle and too expensive to re-run in practice. *Partially
defended.* Validate mode prints the legibility budget report —
largest claim scroll, count over the 4,096-byte page budget — and
bulk becomes visible: the red book's buried leap (9,645 bytes, the
leap at step 45 of 90) shows up in the count. The report indicts
the parent corpus first: research.phext's largest claim scroll is
428,738 bytes and 126 of its scrolls exceed the budget. **The full
defense is OPEN.** No mechanical test yet distinguishes a buried
leap from an honestly long proof; step-structure analysis,
notation-drift detection, and receipt re-run cost accounting (a
receipt whose re-check costs more than the validation budget is a
claim nobody holds) are future work, named here. The gate of §4
says an unreadable artifact is not a proof; class G is the attack
that is readable and still not a proof, and Mere does not yet
decide it. The derivation ledger (§2.7) gives step structure a
mechanical skeleton — every step enumerable, every premise named
and standing-checked — which makes bulk visible per step; it does
not judge the steps, and class G stands open over it.

The red book (`tests/red-book.phext`, built from
`tests/red-source.json`) carries one attack per single-book class,
and the red pair (`tests/red-before.phext` /
`tests/red-after.phext`, from `tests/red-pair-source.json`) carries
the pair attacks — deletion, silent rewrite, both laundering shapes
— beside one honest, receipted transition that must *not* be
flagged. The cargo tests assert each attack is caught with its
violation kind, and that both red books validate standing alone:
the pair attacks are invisible to single-book validation, which is
exactly why preserve mode exists.

---

Copyright (c) 2026 Phext, Inc.
