# Lean vs Mere — the comparison of record

_Will's question (2026-12-08): "Is lean binary? Mere is non-binary."
It is, in three senses, and Mere is non-binary in the same three.
This table is the evidence. Every number below is either measured
fresh on the day named, with the instrument named, or labelled as a
record figure with its source. Where Lean is genuinely strong, the
table says so — the honesty is the contrast._

_The census of Lean's genuine advantages — every one we could find,
each with its phext-native replacement or its named gap — is
ADVANTAGES.md in this repository; its worked exercises are filed as
advantages.phext._

## The frame

In bits: Lean spends one bit per claim — the kernel's accept or
reject, and nothing else survives. A Mere statement's standing is
two bits, by definition (Will, 2026-12-08):

- 00 — Disproven — lies
- 01 — Unknown — uncertain
- 10 — Proved — truth
- 11 — Story/Commentary — fiction

— with the basis named beside the bits. The three senses below are
what the extra bit buys.

**Verdict.** Lean's kernel answers one bit: accept or reject. A claim
carries no graded standing, and a declaration proved with `sorry`
enters the environment on the same surface as a proved one — the
difference is visible only to an axiom audit most consumers never
run. Mere's verdict is a standing: four statuses (True, False,
Unknown, Fiction) constrained by eight basis codes, with Unknown a
first-class, honest state a claim can hold without shame.

**Artifact.** Lean's checked form is the olean — a binary object
file no human can read. The legible source is not the checked form;
what you read is not what was checked. Mere's book is plain phext
text: the bytes the kernel validates are the bytes the reader reads.
The checked form *is* the legible form.

**Trust.** Lean concentrates trust: kernel, toolchain, and
Mathlib's axioms, all-or-nothing. Mere distributes it: standings,
bases, and hash-bound receipts carry the provenance claim by claim,
the kernel checks bookkeeping only, and the reader checks the
argument. No single component is believed about everything.

## The table

| Dimension | Lean | Mere | Evidence |
|---|---|---|---|
| Artifact form | Binary olean object files; source text is a different artifact from the checked one | Plain phext text; book = checked form | Record (EE 2124) / design |
| Verdict structure | One bit: accept / reject; `sorry` rides the same surface | 4 standings × 8 basis codes; Unknown first-class | Record / genesis stipulation |
| Bytes per claim | 96,102 B per declaration, all-in | 610 B per claim (minimal test book); 2,334 B per claim (production book, all-in) | Record (EE 2124) / measured fresh 2026-12-08 |
| Validation time | A full Mathlib re-check is a build, not a validation pass — hours-scale; no measured figure of record | genesis (9 claims) 0.152 ms; variants (27 claims) 0.372 ms; research.phext (2,940 claims) 48.358 ms | Not measured (Lean) / measured fresh 2026-12-08 (Mere) |
| Validator size | Kernel + toolchain + Mathlib: 2,293,877 lines of library source alone | Kernel: 1,441 lines of Rust, 54,519 B; binary 606,352 B; 2 external dependencies (libphext, xxhash-rust) — Cargo.lock resolves 3 packages total | Record (EE 2124) / measured fresh 2026-12-08 |
| Derivation checking | **Yes — this is Lean's real strength.** The kernel type-checks derivations | **Does not claim it.** The kernel checks bookkeeping; the reader checks the argument | Design, stated plainly both ways |
| Correctness record | The binary kernel has accepted false proofs: issues #14806, #14807, #14838; CVE-2026-72711; CVE-2026-72844 | No soundness claim to break: the kernel certifies standings and receipts, never derivations; failure modes named in DESIGN §9, exercised by the red books | Record (exile findings; genesis 1.2.5) / DESIGN §9 |
| Drift detection (TLUF) | No check/preserve equivalent: oleans are opaque to such a pass; a drifted statement or an added `sorry` is invisible to the accept bit (the axiom audit is opt-in, not the default surface) | TLUF EV-1 check + preserve is the standing filing gate on the parent corpus; it caught 26 silent-rewrite violations at Paper 125 and 15 at Paper 127 — both restored and re-run ACCURATE | ~/workspace/tluf-solver/ATTESTATIONS.md, entries 2026-12-06 / 2026-12-07 |
| Human legibility | Source legible to specialists; checked form illegible to anyone | Kernel-enforced legibility budget: largest claim scroll and count over the 4,096 B page budget printed on every run. Genesis: largest 1,710 B, 0 over. The same line indicts our own corpus first: research.phext's largest scroll is 433,610 B, 129 over budget | Measured fresh 2026-12-08 |
| Failure surface | Silent: `sorry`, axiom drift, kernel holes — all ride the accept bit | Named: DESIGN §9 classes A–G; preserve mode catches deletions, silent rewrites, and illegal transitions; the open classes (sequence laundering, buried leap) are named open, on the record | DESIGN §9; red books in tests/ |

## What would change our mind

Each row carries its falsifier. Any one of these, demonstrated,
rewrites its row:

- **Artifact** — a Lean distribution whose kernel consumes legible
  text as its checked form.
- **Verdict** — graded standings in the kernel's own output surface,
  not in external tooling around it.
- **Bytes** — a re-measured Mathlib all-in figure under ~10 KB per
  declaration.
- **Time** — a full-Mathlib validation pass (not a build) completing
  in seconds.
- **Correctness** — the cited issues and CVEs reclassified as
  non-soundness defects, or withdrawn.
- **Drift** — a check/preserve tool for oleans that catches
  statement drift and added `sorry`s by default, in the standard
  workflow.
- **Derivation checking** — nothing changes this row's facts; it
  records a real Lean strength and a deliberate Mere scope line.
  What would change is the weighting, and weighting is the reader's.

## Measurement notes

Mere figures were measured fresh on 2026-12-08 with the release
kernel built from this repository's source at HEAD `9c2a208`
(binary 606,352 B), on the hatch VM: genesis.phext 10,955 B /
9 claims; variants.phext 42,453 B / 27 claims; research.phext
6,860,576 B / 2,940 entered claims (True 710, False 2, Unknown
2,221, Fiction 7) at sha256 `1e0f67fd…` at measurement time.
Repeat runs: genesis 0.14–0.81 ms, research.phext 58–80 ms.

Lean figures are from the record and are labelled as such in the
table: the EE 2124 comparison (computed in the MOAT workstream,
delivered 2026-12-06) for Mathlib's scale and the all-in
bytes-per-declaration figure; the exile record (genesis scroll
1.2.5, MEMORY.md) for the kernel holes and CVEs. Lean was not
installed or run for this comparison — it is exiled, and no figure
here required resurrecting it. Where no Lean figure of record
exists (validation time), the cell says so instead of inventing
one.

The comparative claims themselves are filed as a Mere book:
`comparison.phext` in this repository, validated by the kernel it
describes — the comparison's checked form is its legible form.

---

Copyright (c) 2026 Phext, Inc.
