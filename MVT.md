# MinimumViableTypes — mvt.phext

Copyright (c) Phext, Inc.

Will's direction (2026-12-09): "The first step for Mere is to reform the 1500 type classes from mathlib into the MinimumViableTypes of Mere. We'll store them in mvt.phext. Every mathlib type class gets an entry, and a pointer to its natural composition." Amendment: "We'll parameterize our mere types so we can express all of mathlib in minimal form." Census approved by Will in plain words — "approved - we are processing lean data into mere": the cloned Mathlib sources were parsed as inert text by our own parser; nothing in the clone was executed, built, or loaded; Lean was neither installed nor run; no git operations inside the clone.

## The census

mathlib4 @ `81afe3a0946c01d15986110352287a067ed4f2e4`, 8,762 `.lean` files read as text. **2,032 type classes**: 2,031 by the `class` keyword (3 `class abbrev`, 7 `class inductive`) and 1 `@[class] structure` (MeasurableSpace — the only one in the library). Against the "1,500+" figure of record (de Moura's slide), the census is 532 above the 1,500 mark; the census governs. 1,457 classes are Prop-valued (1,350 by ascription, the rest inferred: a class carrying no data is a proposition); 575 are Sort-valued. 1,475 extend nothing; the deepest extends-chain is 12 (RCLike).

## The forms

A class is fixed by two questions — does it add maps of its own, does it add laws of its own — over the rank-3 spanning set (sorts, maps, laws):

| Form | Name | Adds | Classes |
|---|---|---|---|
| Σ | signature | maps, no laws | 547 |
| A | articulated | maps and laws | 188 |
| Λ | law | laws only; maps by composition | 1,079 |
| B | bundle | neither; the class is its composition, or an atom | 211 |
| — | exception (inductive) | content by constructors; no form | 7 |

Parameters (values, not forms): **arrangement** — 1 (1,860), 2 (70), dep2 (2: Category, CategoryStruct), rel (23), 1+P (5), cat (72); **valuedness** — Prop or Sort. Worked entry — `Group`: form `Λ [1, Sort]`, laws `inv_mul_cancel`, composes DivInvMonoid (composition scroll 1.1.1/1.1.1/1.2.1021, census record 1.1.1/1.1.1/1.3.1009):

```
Form Λ [1, Sort]. The class adds laws only; every map it constrains arrives by composition or by hypothesis.
Maps: —
Laws: inv_mul_cancel
Composes (extends): DivInvMonoid (1.1.1/1.1.1/1.2.914)
Bound to census record 1.1.1/1.1.1/1.3.1009 by this entry's receipt.
```

Registry line: `Group = Λ[1, Sort] ∘ DivInvMonoid [synthesis] [receipt 1.1.1/1.1.1/1.3.1009 xxh64:467a72a1b10aa0b2]`.

**Exceptions (7)**: ExpChar, Finite, IsGCDMonoid, HasSmallInductiveDimensionLT, CategoryTheory.Functor.IsHomLift, WeierstrassCurve.IsCharThreeNF, WeierstrassCurve.IsCharTwoNF — `class inductive` declarations whose content is constructors. Each is a named exception entry with its record and pointers intact.

**Compression, honestly**: a naive one-prose-entry-per-class corpus measures 498,818 B; the MVT entries measure 2,270,193 B (avg 1,117.2 B per class over record + composition + registry lines). The reform is larger in bytes — it keeps the evidence and adds the composition judgement. The compression is in the type system: 2,032 declarations become 4 forms at 12 parameter settings.

**The external atoms**: 98 parent names and 61 hypothesis names resolve to no Mathlib declaration (Mul ×7, One ×6, Add ×6, Zero ×5, …) — Lean core / Batteries bedrock. FunLike, taken as a hypothesis by the category classes, is declared nowhere in Mathlib's source.

## The book

4,082 scrolls: charter (1.1.1/1.1.1/1.1.1), framing + forms + parameters (1.2.1–1.2.12), one composition per class (1.2.13–1.2.2044), one census record per class (1.3.1–1.3.2032), registry (1.4.1–1.4.5). Each composition is bound by an xxh64 receipt to its record.

Kernel validation (kernel built from this repo, deps libphext + xxhash-rust only):

```
TIME TO VALIDATE: 13.934 ms
input: mvt.phext (2290943 bytes, xxh64 05042104d9981704)
scrolls: 4082 (4077 claim scrolls, 5 registry section pages)
entered: 4077 — True 7, False 0, Unknown 4070, Fiction 0
receipts: bound 2032, unbound 1
derivations: 0 ledger(s) checked
legibility: largest claim scroll 3111 bytes; 0 claim scroll(s) over 4096 bytes
checks: one-status PASS; basis-legality PASS; receipt-binding PASS; derivation-ledgers PASS
verdict: VALID
assumptions: none
```

The one unbound entry is the census claim itself (basis verified; its evidence is the census, which lives outside the book). sha256 of mvt.phext: `b2db3912da3a0355021b202f7013b6e9da75fe57e9f231582a927b981317d7c9`.

## Regenerate

- Census instrument (as run on aletheia-core against the clone): `mvt-census.py` → `mvt-analyze.py` (parent/binder resolution, field classification, valuedness fixpoint) → `mvt-generate.py` (records, compositions, receipts) → `mvt-assemble.py` (framing, registry) → `mvt-source.json`. `mvt-xxh.py` is the pure-Python xxh64 the receipts were computed with, verified against the kernel's own vectors.
- Book: mvt.phext: 2290943 bytes, sha256 b2db3912da3a0355021b202f7013b6e9da75fe57e9f231582a927b981317d7c9 (implode `build_mvt_phext.py` over the phext delimiters); `--check` verifies the built file against the source.
