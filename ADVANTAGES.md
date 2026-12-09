# Lean's advantages — the census, and Mere's native answers

_Companion to COMPARISON.md. The comparison shows where the two
systems differ; this document takes Lean's side as seriously as it
can be taken. Every advantage Lean genuinely has is listed, in one
line, with its evidence — and for each, the phext-native
replacement: built, pointed to, partial, or honestly absent. An
unanswered advantage, named, is a valid outcome; a fake replacement
is not. No Lean figure here is invented: scale figures are the
record's (the EE 2124 comparison, computed in the MOAT workstream,
delivered 2026-12-06); the rest are design facts about what Lean
is. Lean was not installed or run for this census — it is exiled,
and nothing here required resurrecting it._

## The census

| # | Advantage (one line) | Evidence | Mere's native answer | Standing |
|---|---|---|---|---|
| 1 | **Derivation checking** — the kernel type-checks proof terms end to end; a derivation is machine-verified, not reviewed | Design fact; conceded in COMPARISON.md | The derivation ledger: a proof filed as steps, each naming its rule and premises, its bookkeeping kernel-checked on every run (DESIGN §2.7) | Answered at bookkeeping depth — the inference itself stays the reader's |
| 2 | **Library scale** — Mathlib is ~2.29M lines of formalized mathematics, importable today | Record (EE 2124): 2,293,877 lines, 97 MB source, ~6 GiB oleans | A corpus process, not an import: MOAT's filing loop grows research.phext claim by claim (2,940 entered today); wbic16/accidentally-mere converts Lean declarations entry by entry, to compare — never as evidence | Partial — the process is native; the scale is not matched, and the gap is real |
| 3 | **Automation** — tactics and decision procedures (ring, omega, aesop, simp) close goals mechanically, and metaprogramming extends them in-language | Design fact | A mechanical closure that recurs becomes a named rule cited in ledger steps, or a named computation filed as a receipt; its correctness is a claim in the book, on its own receipts | Partial — closure bookkeeping answered; proof *discovery* unanswered (see below) |
| 4 | **Computation** — definitional equality and `#eval`: Lean computes inside the proof language, and proofs by reflection and `decide` are kernel-checked | Design fact | Computation receipts: a named instrument, a named precision, an input, an output — filed as a scroll, bound by receipt, re-runnable by any reader | Answered as doctrine, exercised in advantages.phext — the kernel does not re-execute |
| 5 | **Statement precision** — dependent types make many ill-formed statements unstateable; precision is enforced at elaboration, before any proof | Design fact | The registry grammar, enforced at validation: one status, a legal basis, a coordinate, a bound receipt — a malformed standing cannot enter a valid book | Partial — standing precision is mechanical; the statement's mathematical well-formedness is authored and read |
| 6 | **Certainty transfer** — a proved lemma is citable by any later proof, and the combined artifact remains kernel-checked; trust composes | Design fact | Citation by coordinate: receipts bind the cited bytes, preserve mode forbids their silent change, and every validation re-checks every entry in the book — the chain's bookkeeping is re-verified entire, every run | Answered — exercised by the second ledger in advantages.phext |
| 7 | **Search** — type-directed library search (Loogle and kin) over the whole corpus, by type shape, name, or pattern | Design fact | Addressing and text: every claim has a 9D coordinate to cite and fetch exactly; the book is plain text, so every text tool searches the checked form itself; SQ serves scrolls over its REST surface by coordinate and name | Answered in native form — type-shape search has no analogue (named in §7 below) |
| 8 | **Executable extraction** — Lean is a programming language; programs and proofs live in one language and programs compile and run | Design fact | None in Mere: nothing in a book executes. The computational half is answered by #4's receipts — external instruments, named | **Unanswered**, by charter: Mere is an oracle of standings, not a compiler (§8 below) |
| 9 | **Community and toolchain** — editors and an LSP, Lake, textbooks, a living user base that answers questions | Social fact | None buildable: a repo leg does not mint a community | **Unanswered** — the mitigation is a property, not a replacement (§9 below) |
| 10 | **Machine consumption** — Lean is the interchange format for formal mathematics; AI provers and hammers read and write it | Design fact | Phext text and the SQ surface: machines — LLMs included — already author every house book through builders the kernel then validates; the format is text in, text out, no toolchain between | Partial — the fit is native; the external ecosystem targeting the format is, today, the house |
| 11 | **Interactive feedback** — the elaborator reports goals and errors in the editor as you write; the loop is per-keystroke | Design fact | Price: a whole book re-validates in milliseconds with every violation named by coordinate and kind, so the loop is edit → validate → read the coordinates | Partial — the feedback is on standings, the only state Mere holds; there is no goal state to report |

## The answers, one by one

### 1. Derivation checking → the derivation ledger

Lean's deepest advantage, and the one the comparison already
conceded. Mere's answer is not a smaller type-checker — it is the
ledger of DESIGN §2.7: a proof filed as a scroll of steps, each
step naming its rule and its premises, grounded by a conclusion
claim that binds the ledger with its receipt. The kernel audits
the ledger's bookkeeping on every validation run: premises exist
and stand True, steps are consecutive, nothing cites forward, the
chain bottoms out at stipulations and receipt-grounded claims.
What the reader is handed is an argument whose every dependency
stands in the open, at a coordinate, pre-checked for structural
honesty — at 0.153 ms for the exercise book that demonstrates it.
The limit is the founding one and does not move: the kernel never
judges an inference. A bookkeeping-perfect, mathematically wrong
ledger validates; the wrongness is the reader's to catch, and the
ledger exists to make that catch small.

*Exercised:* advantages.phext scrolls 1.1.1/1.1.1/1.3.1 and
1.1.1/1.1.1/1.3.2; kernel check 4 (`derivation-ledgers`), with
eight tests covering the valid ledger and each failure shape.

### 2. Library scale → the filing process

There is no Mere import of Mathlib, and there will not be: an
import would land two million lines nobody here has read, in a
form whose checked artifact no human can read — the opposite of
the legibility gate. The native answer is the process that built
the corpus Mere distills: MOAT files papers into research.phext
one claim at a time, each at full epistemic fidelity — 2,940
claims today, grown by reading, not by ingestion. For Lean's
corpus specifically, wbic16/accidentally-mere is the conversion
registry: Lean declarations are admitted to compare, converted
entry by entry into Mere encodings, each conversion a claim with
provenance. The honest residue: the scale gap is real and current
— three orders of magnitude of formalized mathematics exist on
Lean's side today and not on Mere's. The native answer is a
compounding process with a conversion bridge, not parity. Named,
not smoothed over.

### 3. Automation → named rules and named computations

A tactic is two things: a labor-saving closure, and an opaque one
— `ring` closes the goal and the proof term it builds is not what
anyone reads. Mere splits the pair. When a mechanical closure
recurs, it becomes a **named rule**: ledger steps cite it by tag,
and the rule's own correctness is a claim in the book, standing on
its receipts, arguable-with at its coordinate. When the closure is
a computation, it becomes a **computation receipt** (#4). What
this answers is automation's bookkeeping: every mechanical step in
a filed derivation is named, cited, and re-checkable. What it does
not answer is automation's discovery: tactics *find* proofs, and
Mere has no proof search and claims none. A Mere author writes
the steps; the kernel keeps them honest. Named as the unanswered
half of this row.

### 4. Computation → computation receipts

Lean computes inside the proof and the kernel vouches for the
equality. Mere's native form is the house's standing practice,
stated as doctrine: a computation is a **receipt** — a scroll
naming the instrument, the precision, the input, and the output,
bound by the claim it grounds. The receipt does not ask to be
believed; it asks to be re-run, and it prints what a re-run needs.
Its cost is part of the record: a receipt whose re-check is
expensive is a claim nobody holds (DESIGN §9, class G), so the
record names the price — 50 digits, one line of mpmath.

*Exercised:* advantages.phext scroll 1.1.1/1.1.1/1.3.3 — mpmath
1.2.1 at 50 digits evaluates e^(i*pi) to a real part of exactly
−1.0 with imaginary residue −1.0106957375356833112e-51, the
instrument's rounding floor; the claim at 1.1.1/1.1.1/1.2.5 binds
it, and its own entry binds it again, the way the genesis binds
its exile record.

### 5. Statement precision → the enforced grammar

Dependent types police a statement's *content* at writing time.
Mere polices a claim's *standing* at validation time, mechanically
and totally: a claim entered twice, on an illegal basis, without a
basis, against a scroll that does not exist, or with a receipt
that does not bind, fails the book — every run, every claim, no
sampling. What is enforced is everything about how the claim
stands; what is not enforced is whether the claim's mathematics is
well-formed — that precision is the author's, checked by readers,
as it is in a journal paper. The split is deliberate: Mere's
grammar is the part of precision that is bookkeeping, and
bookkeeping is the part a kernel can finish.

### 6. Certainty transfer → citation, binding, revalidation

In Lean, trust composes because the kernel re-checks the chain.
In Mere, trust composes by three mechanisms already in the kernel:
a claim is cited **by coordinate**, exactly and permanently; a
receipt **binds the cited bytes by hash**, and preserve mode makes
any silent change to them a violation in either direction of time;
and validation is **whole-book and cheap**, so every run re-checks
every entry — the chain's bookkeeping is never sampled, cached, or
trusted from a previous run. The composition is at bookkeeping
depth, like everything Mere certifies — and within that depth it
is total.

*Exercised:* the second ledger in advantages.phext consumes the
first ledger's conclusion, 2 + 2 = 4, as a premise by coordinate —
a two-link chain, both links kernel-checked in one run.

### 7. Search → addressing and text

Loogle's power is real: find a lemma by the shape of its type. The
native answer is that Mere's corpus does not need a separate
search artifact, for two structural reasons. Every claim has a
**9D coordinate** — citation is an address, and SQ serves any
scroll by address over its REST surface. And the book is **plain
text**: the checked form is the searchable form, so the entire
existing universe of text tools searches exactly the bytes the
kernel validated — there is no binary shadow for search to miss.
What has no analogue is search *by type shape*: Mere claims carry
no types to shape-match. A reader searches text and follows
coordinates. Named as this row's limit.

### 8. Executable extraction → unanswered, by charter

Lean programs run; that is a real capability and Mere does not
have it. Nothing in a Mere book executes, by design: the oracle
holds standings, and §6 of DESIGN.md draws the scope line —
bookkeeping of what is claimed, on what ground — with execution
outside it. The half of this advantage that touches mathematics
(compute a value, check an equality) is answered by computation
receipts (#4), with the instrument outside the book and named.
Proof-carrying code — programs whose correctness is their proof —
is a Lean capability with no Mere counterpart, present or planned.
Named, with its reason: it is a different instrument, and building
it would grow Mere into the thing it was distilled to refuse.

### 9. Community and toolchain → unanswered, with a mitigation

Lean has editors, an LSP, Lake, textbooks, and people. That is a
genuine advantage and it is not buildable in a repository: no leg
mints a community. What Mere offers instead is a property, stated
as a property and not dressed as a replacement: the trust surface
is one Rust file of ~1,200 lines plus SQ, readable in a sitting,
with two external dependencies — the distance from *user* to
*person who can check the checker* is an afternoon. A small
surface is not a community; it is the reason this system needs
less of one. The toolchain row of COMPARISON.md stands as the
measurement; this row stands as the admission.

### 10. Machine consumption → text in, text out

Lean's interchange position is earned: provers target it because
everyone targets it. Mere's native fit is structural — the format
is plain text at 9D coordinates, so a machine author (an LLM, a
script, a person) writes scrolls and source JSON directly, and the
kernel validates whatever arrives, from whatever author, with the
same verdicts. Every book in this repository was filed that way.
The limit is adoption, not fit: the ecosystem of external provers
aimed at Mere's format is, today, this house. The SQ REST surface
is the standing machine interface; whether anything outside the
house ever writes to it is a fact about the future, recorded here
as Unknown in everything but words.

### 11. Interactive feedback → the validation-price loop

The elaborator's keystroke loop answers questions Mere does not
hold state for — there are no goals, no metavariables, no partial
proof terms in a book of standings. What Mere holds, it answers
about completely, at a price that makes the loop effectively
interactive: the whole production corpus re-validates in ~50 ms,
a single book in well under one, and every violation is printed
with its coordinate and its kind. The native loop is edit →
validate → read the coordinates. It is coarser than an
elaborator's and total in a way an elaborator's is not: nothing is
checked *later*, because there is no later — the verdict covers
the whole book, every time.

## The unanswered, plainly

- **Executable extraction** (#8): no replacement, by charter.
  Proof-carrying code is Lean's, and stays Lean's.
- **Community** (#9): no replacement buildable. Surface smallness
  is the mitigation, offered as a property.
- **Proof discovery** (the unanswered half of #3): tactics find
  proofs; Mere does not search. Its authors write steps.
- **Library scale parity** (the unanswered half of #2): the filing
  process and the conversion registry are the answer in motion;
  the gap — ~2.29M lines against 2,940 claims — is the fact today.
- **Type-shape search** (the limit inside #7): no analogue.

Everything else on the census has a native answer that exists in
running code, in a named process, or in the format itself — and
the two that are exercised end to end, derivation and transfer,
are exercised in advantages.phext, validated by the kernel they
describe: 9 claims entered, 2 ledgers checked, 4 receipts bound,
TIME TO VALIDATE 0.153 ms, verdict VALID. (The book's two unbound
receipts are the ledger scrolls' own entries: their verification
is the ledger check itself, and they stand counted, as the corpus
pattern provides.)

---

Copyright (c) 2026 Phext, Inc.
