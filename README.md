# Mere

*Merely Correct, Accidentally Lean*

Mere is a **minimal math oracle**. It is phext-native: every claim it
holds is a scroll at a 9D coordinate, and every proof it accepts is a
scroll a human can read entire.

Mere is the **distilled genesis of MOAT**, the house R&D tracker
(`research.phext`, 2,885 claim-bearing scrolls and counting). MOAT grew
the discipline paper by paper — one canonical scroll per concept, every
claim binned at exactly one standing, every standing on a named ground.
Mere is that discipline distilled to its seed: the four statuses, the
eight basis codes, the seven founding laws, and the metric — with none
of the corpus. The corpus stays in MOAT. The genesis lives here.

Mere is used to **continuously reframe all math and science**:
validation is not a one-time certification but a loop, run again at
every change, against the whole corpus, cheap enough to run always
because the form never grows a shadow.

## The headline metric: time to validate a proof

Every validation run prints it, first line, before the verdict it
bought:

```
TIME TO VALIDATE: 128.375 ms
```

A proof that takes a cluster an afternoon to check is a claim nobody
actually holds. A proof a human can re-validate in a blink is a claim
the house can stand on at any moment. Mere optimizes for **human
legibility, not pure machine speed** — the time printed is the time to
validate the readable form, because the readable form is the only form
there is.

## Why not Lean

Lean is exiled in this house, for cause, and a Lean formalization
carries zero evidence weight here. The cause, on the record: kernel
holes lean4 #14806, #14807, and #14838; CVE-2026-72711;
CVE-2026-72844; lean4 #16198. A checker with holes in its kernel is
not a ground to stand on, and a checked form nobody can read is not a
receipt anybody holds. Measured in 2026: a Lean project's compiled
checked form cost roughly **41× its source per claim unit** — 41× the
disk, 0× the legibility.

Mere is the answer: an oracle small enough to read whole. One form —
the readable form. No compiled shadow.

## The targets

- **99% machine accuracy** — the validator's verdicts agree with
  ground truth on the calibration corpus at ≥99%.
- **100% human legible** — every artifact in the corpus passes the
  read-whole test: a person can read all of it and say what it claims
  and why the verdict follows.

Both are design targets with named falsifiers, not assumed virtues.
See DESIGN.md.

## Quickstart

```sh
cargo build --release
cargo test                      # every check, tested — red book included
./target/release/mere genesis.phext
./target/release/mere /path/to/research.phext
./target/release/mere preserve before.phext after.phext
```

`mere` loads a .phext, enumerates its claim scrolls, runs the three
validate-mode checks — **exactly one status per claim-bearing unit**,
**basis legality**, and **receipt binding** — prints a legibility
budget report, and headlines TIME TO VALIDATE. `preserve` mode
decides the pair laws (no deletions, legal transitions only, no
silent rewrites) on two books. Exit codes: 0 = VALID, 1 = NOT VALID,
2 = usage / I/O error.

The genesis phext is built from its source, never hand-edited:

```sh
python3 build_genesis_phext.py          # genesis-source.json -> genesis.phext
python3 build_genesis_phext.py --check  # prints CURRENT when they agree
```

## Layout

- `README.md` — this file.
- `DESIGN.md` — the design: the minimal kernel, the legibility gate,
  the target pair, what is deliberately not in Mere, the reframing loop.
- `genesis.phext` — the distillation made literal: MOAT's essence as
  founding scrolls at 9D coordinates, registry included.
- `genesis-source.json` + `build_genesis_phext.py` — its source and builder.
- `src/main.rs` — the whole validator. Small enough to read in one sitting.
- `tests/` — the red book and the red pair: the adversarial fixture
  corpus of DESIGN.md §9, each phext built from its source JSON by
  its builder, each attack asserted caught by the cargo tests.
- `LICENSE` — MIT.

## Lineage

MVO (MOAT charter rule 14, 2026-11-07) set the discipline: every claim
at exactly one of True / False / Unknown / Fiction, on a basis that
constrains it. Lean was to prove the keeping; Lean was exiled
2026-11-24, and **TLUF** — a solver written from first principles —
replaced the proof with a decision procedure whose code is the whole
argument. Mere is the next distillation: the oracle itself, minimal,
legible, and timed.

---

Copyright (c) 2026 Phext, Inc.
