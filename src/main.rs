//! mere — a minimal math oracle.
//!
//! Reads a phext through libphext and validates its registry: the section
//! of the phext that enters every claim-bearing scroll exactly once, each
//! entry carrying one status on a named basis. Two modes:
//!
//!   mere <phext>                     validate one book
//!   mere preserve <before> <after>   decide a pair of books (laws 5–7)
//!
//! Validate mode runs four checks:
//!
//!   1. one-status      — every scroll outside the registry section is
//!                        entered exactly once across the four lists
//!                        (True / False / Unknown / Fiction); no entry is
//!                        duplicated, none names a scroll that does not
//!                        exist, no coordinate materializes twice in the
//!                        byte stream, and no registry-section page is
//!                        listed in its own lists (section pages stand
//!                        by self-entry, True on a stipulation basis).
//!   2. basis legality  — every entry names a basis; the basis is one of
//!                        the eight codes; and the status of the list it
//!                        stands in is the status its basis row allows.
//!   3. receipt binding — an entry may carry a receipt pointer as a
//!                        second bracketed token, [receipt <coordinate>
//!                        <algorithm>:<hash>]; when present, the kernel
//!                        verifies the receipt scroll exists and its
//!                        text hashes to the named value. Entries that
//!                        claim verified/refuted without a pointer are
//!                        counted (receipts: bound X, unbound Y), not
//!                        failed: the parent corpus carries no pointers
//!                        yet, and it must still validate.
//!   4. derivation        — a scroll carrying a `derivation-for:
//!      ledgers              <coordinate>` line is a ledger: a proof
//!                        filed as a step list, each step naming its
//!                        rule and its premises. The kernel checks the
//!                        ledger's bookkeeping — the conclusion stands
//!                        True [verified] and binds the ledger by
//!                        receipt; steps are numbered consecutively;
//!                        every claim premise stands True; no step
//!                        cites forward, itself, the ledger, or its
//!                        own conclusion. Whether a step's inference
//!                        is sound is the reader's work, as with any
//!                        receipt's contents; the ledger's service is
//!                        that the work is small, named, and complete.
//!
//! Preserve mode decides laws 5–7 on a pair of individually valid
//! books: no deletions (a claim scroll or entry present before and
//! absent after is a violation), legal transitions only (a status
//! change must follow the MVO transition table and the after entry
//! must carry a bound receipt), and no silent rewrites (a scroll whose
//! bytes changed while its entry's claim and basis stand unchanged, or
//! an entry whose claim text changed on the same basis).
//!
//! Validate mode also prints a legibility line: the largest claim
//! scroll's byte size and how many claim scrolls exceed the house page
//! budget of 4,096 bytes. A report, not a verdict — the budget is how
//! the buried-leap attack becomes visible.
//!
//! The headline of every run is TIME TO VALIDATE: the wall-clock from
//! the input bytes arriving to the verdict standing. Mere has one
//! form — the readable form — and this file is most of it. The trust
//! surface is the input bytes and this code.

use std::collections::HashMap;
use std::time::Instant;

use libphext::phext;
use xxhash_rust::xxh64::xxh64;

// ---------------------------------------------------------------------------
// The vocabulary (distilled from MOAT's minimum-viable-oracle discipline).
// ---------------------------------------------------------------------------

#[derive(Clone, Copy, PartialEq, Eq, Debug, Hash)]
enum Status {
    True,
    False,
    Unknown,
    Fiction,
}

impl Status {
    fn name(self) -> &'static str {
        match self {
            Status::True => "True",
            Status::False => "False",
            Status::Unknown => "Unknown",
            Status::Fiction => "Fiction",
        }
    }
    const ALL: [Status; 4] = [Status::True, Status::False, Status::Unknown, Status::Fiction];
}

/// The assignment table: the one status a basis may carry.
fn status_of_basis(basis: &str) -> Option<Status> {
    match basis {
        "stipulation" | "verified" => Some(Status::True),
        "refuted" => Some(Status::False),
        "attributed" | "open" | "synthesis" | "estimate" => Some(Status::Unknown),
        "construction" => Some(Status::Fiction),
        _ => None,
    }
}

const BASES: [&str; 8] = [
    "stipulation",
    "verified",
    "refuted",
    "attributed",
    "open",
    "synthesis",
    "estimate",
    "construction",
];

/// The MVO transition table: the edges a standing may move along, each
/// licensed by the receipt its target basis names. No edge enters True
/// without a verification receipt; Fiction never goes directly to True.
fn legal_transition(from: Status, to: Status) -> bool {
    matches!(
        (from, to),
        (Status::Unknown, Status::True)
            | (Status::Unknown, Status::False)
            | (Status::True, Status::False)
            | (Status::False, Status::Unknown)
            | (Status::Fiction, Status::Unknown)
            | (Status::Unknown, Status::Fiction)
    )
}

/// The house page budget: a claim scroll larger than this is flagged in
/// the legibility report (SciNet work, proposed 4,096 B / 64 lines).
const PAGE_BUDGET: usize = 4096;

// ---------------------------------------------------------------------------
// The report.
// ---------------------------------------------------------------------------

#[derive(Debug)]
struct Violation {
    coord: String,
    check: &'static str,
    kind: &'static str,
    detail: String,
}

#[derive(Debug)]
struct Report {
    scrolls: usize,
    section_pages: usize,
    entered: usize,
    counts: [(Status, usize); 4],
    receipts_bound: usize,
    receipts_unbound: usize,
    derivations: usize,
    legibility_largest: usize,
    legibility_oversized: usize,
    violations: Vec<Violation>,
}

impl Report {
    fn valid(&self) -> bool {
        self.violations.is_empty()
    }
    fn check_failed(&self, check: &str) -> bool {
        self.violations.iter().any(|v| v.check == check)
    }
}

// ---------------------------------------------------------------------------
// Entry lines: `- <coordinate> — <claim> [<basis>]` (the MOAT grammar),
// with an optional receipt pointer as a second bracketed token:
// `[<basis>] [receipt <coordinate> <algorithm>:<hash>]`.
// ---------------------------------------------------------------------------

fn is_coordinate_token(tok: &str) -> bool {
    let groups: Vec<&str> = tok.split('/').collect();
    if groups.len() != 3 {
        return false;
    }
    groups.iter().all(|g| {
        let parts: Vec<&str> = g.split('.').collect();
        parts.len() == 3
            && parts
                .iter()
                .all(|p| !p.is_empty() && p.chars().all(|c| c.is_ascii_digit()))
    })
}

#[derive(Debug, Clone, PartialEq, Eq)]
struct Receipt {
    coord: String,
    algo: String,
    hash: String,
}

#[derive(Debug)]
struct Entry {
    coord: String,
    claim: String,
    status: Status,
    basis: Option<String>,
    receipt: Option<Receipt>,
    receipt_malformed: Option<String>,
}

/// Split a trailing bracketed token off the end of `s`:
/// "claim text [token]" -> ("claim text ", "token").
fn split_bracket_suffix(s: &str) -> Option<(&str, &str)> {
    if !s.ends_with(']') {
        return None;
    }
    let open = s.rfind('[')?;
    Some((&s[..open], &s[open + 1..s.len() - 1]))
}

fn is_basis_token(tok: &str) -> bool {
    !tok.is_empty() && tok.chars().all(|c| c.is_ascii_lowercase())
}

/// Parse the inside of a receipt token: "receipt <coord> <algo>:<hash>".
fn parse_receipt_token(tok: &str) -> Option<Receipt> {
    let inner = tok.strip_prefix("receipt ")?;
    let mut parts = inner.split_whitespace();
    let coord = parts.next()?;
    let algo_hash = parts.next()?;
    if parts.next().is_some() {
        return None;
    }
    if !is_coordinate_token(coord) {
        return None;
    }
    let (algo, hash) = algo_hash.split_once(':')?;
    if algo.is_empty()
        || !algo
            .chars()
            .all(|c| c.is_ascii_lowercase() || c.is_ascii_digit())
    {
        return None;
    }
    if hash.is_empty()
        || !hash
            .chars()
            .all(|c| c.is_ascii_hexdigit() && !c.is_ascii_uppercase())
    {
        return None;
    }
    Some(Receipt {
        coord: coord.to_string(),
        algo: algo.to_string(),
        hash: hash.to_string(),
    })
}

/// Parse one entry line. Returns None when the line is not an entry line.
fn parse_entry_line(line: &str, status: Status) -> Option<Entry> {
    let rest = line.strip_prefix("- ")?;
    let (coord, rest) = rest.split_once(" — ")?;
    if !is_coordinate_token(coord) {
        return None;
    }
    // Trailing bracketed tokens are reserved grammar: the last is the
    // basis, or the receipt pointer; when a receipt pointer is present
    // the basis is the token before it. The claim may itself contain
    // brackets and em-dashes — only the reserved tail is consumed.
    let mut basis: Option<String> = None;
    let mut receipt: Option<Receipt> = None;
    let mut receipt_malformed: Option<String> = None;
    let mut claim_part = rest;
    if let Some((head, tok)) = split_bracket_suffix(rest) {
        if let Some(r) = parse_receipt_token(tok) {
            receipt = Some(r);
            claim_part = head;
        } else if tok.starts_with("receipt ") {
            receipt_malformed = Some(tok.to_string());
            claim_part = head;
        } else if is_basis_token(tok) {
            basis = Some(tok.to_string());
            claim_part = head;
        }
    }
    if receipt.is_some() || receipt_malformed.is_some() {
        // The head before the receipt token ends "... [basis] " — the
        // separating space must go before the basis suffix can split.
        let trimmed = claim_part.trim_end();
        if let Some((head, tok)) = split_bracket_suffix(trimmed) {
            if is_basis_token(tok) {
                basis = Some(tok.to_string());
                claim_part = head;
            }
        }
    }
    Some(Entry {
        coord: coord.to_string(),
        claim: claim_part.trim_end().to_string(),
        status,
        basis,
        receipt,
        receipt_malformed,
    })
}

// ---------------------------------------------------------------------------
// The book: a parsed phext — scrolls, registry section, entries.
// ---------------------------------------------------------------------------

struct Book {
    order: Vec<String>,
    texts: HashMap<String, String>,
    section_pages: Vec<String>,
    entries: HashMap<String, Entry>,
    entry_order: Vec<String>,
}

/// Parse the phext and run the structural (one-status) work: registry
/// section discovery, entry extraction, totality, uniqueness. Returns
/// the book and the structural violations.
fn parse_book(doc: &str, section_prefix: &str) -> (Book, Vec<Violation>) {
    let positioned = phext::phokenize(doc);
    let mut scroll_order: Vec<String> = Vec::new();
    let mut texts: HashMap<String, String> = HashMap::new();
    let mut violations: Vec<Violation> = Vec::new();
    for ps in &positioned {
        let c = ps.coord.to_string();
        match texts.get(&c) {
            None => {
                texts.insert(c.clone(), ps.scroll.clone());
                scroll_order.push(c);
            }
            Some(prev) => {
                // One address, one scroll. A byte stream that
                // materializes a coordinate twice puts a second text
                // in the first's shadow — the segmentation attack.
                violations.push(Violation {
                    coord: c.clone(),
                    check: "one-status",
                    kind: "uniqueness-duplicate-scroll",
                    detail: if *prev == ps.scroll {
                        "the byte stream materializes this coordinate twice with \
                         identical text; one address, one scroll"
                            .to_string()
                    } else {
                        "the byte stream materializes this coordinate twice with \
                         different texts; the second text stands in the first's shadow"
                            .to_string()
                    },
                });
            }
        }
    }

    let section_pages: Vec<String> = scroll_order
        .iter()
        .filter(|c| c.starts_with(section_prefix))
        .cloned()
        .collect();

    // Find the four lists inside the section, by heading.
    let mut lists: HashMap<Status, String> = HashMap::new();
    for coord in &section_pages {
        let text = &texts[coord];
        let heading = text.lines().find(|l| !l.trim().is_empty()).unwrap_or("");
        if let Some(st) = Status::ALL
            .iter()
            .find(|s| heading == format!("# Registry: {}", s.name()))
        {
            if lists.contains_key(st) {
                violations.push(Violation {
                    coord: coord.clone(),
                    check: "one-status",
                    kind: "registry-section-malformed",
                    detail: format!("a second scroll claims the heading '# Registry: {}'", st.name()),
                });
            } else {
                lists.insert(*st, coord.clone());
            }
        }
    }
    if section_pages.is_empty() {
        violations.push(Violation {
            coord: section_prefix.trim_end_matches('.').to_string(),
            check: "one-status",
            kind: "registry-section-malformed",
            detail: format!("no scrolls under the registry section prefix '{section_prefix}'"),
        });
    }
    for st in Status::ALL {
        if !lists.contains_key(&st) {
            violations.push(Violation {
                coord: section_pages
                    .first()
                    .cloned()
                    .unwrap_or_else(|| section_prefix.trim_end_matches('.').to_string()),
                check: "one-status",
                kind: "registry-section-malformed",
                detail: format!("the registry section carries no '# Registry: {}' list scroll", st.name()),
            });
        }
    }

    // Parse the entry lines of the four lists, in document order.
    let mut entries: HashMap<String, Entry> = HashMap::new();
    let mut entry_order: Vec<String> = Vec::new();
    let mut list_coords: Vec<String> = lists.values().cloned().collect();
    list_coords.sort_by_key(|c| scroll_order.iter().position(|s| s == c).unwrap_or(usize::MAX));
    let status_of_list: HashMap<String, Status> =
        lists.iter().map(|(s, c)| (c.clone(), *s)).collect();
    for list_coord in &list_coords {
        let status = status_of_list[list_coord];
        for line in texts[list_coord].lines() {
            let Some(entry) = parse_entry_line(line, status) else {
                continue;
            };
            let coord = entry.coord.clone();
            if coord.starts_with(section_prefix) {
                violations.push(Violation {
                    coord: coord.clone(),
                    check: "one-status",
                    kind: "uniqueness-duplicate-entry",
                    detail: "a registry-section page is also listed in its own lists; \
                             a section page is entered once, by self-entry"
                        .to_string(),
                });
                continue;
            }
            if entries.contains_key(&coord) {
                violations.push(Violation {
                    coord: coord.clone(),
                    check: "one-status",
                    kind: "uniqueness-duplicate-entry",
                    detail: format!(
                        "entered more than once (again in the {} list); a unit carries exactly one standing",
                        status.name()
                    ),
                });
                continue;
            }
            if !texts.contains_key(&coord) {
                violations.push(Violation {
                    coord: coord.clone(),
                    check: "one-status",
                    kind: "totality-phantom-entry",
                    detail: "an entry line names a scroll the phext does not contain".to_string(),
                });
            }
            entries.insert(coord.clone(), entry);
            entry_order.push(coord);
        }
    }

    // Totality: every scroll outside the section is listed.
    for coord in &scroll_order {
        if coord.starts_with(section_prefix) {
            continue;
        }
        if !entries.contains_key(coord) {
            violations.push(Violation {
                coord: coord.clone(),
                check: "one-status",
                kind: "totality-missing-entry",
                detail: "a scroll of the phext carries no registry entry".to_string(),
            });
        }
    }

    (
        Book {
            order: scroll_order,
            texts,
            section_pages,
            entries,
            entry_order,
        },
        violations,
    )
}

// ---------------------------------------------------------------------------
// Receipt verification, shared by validate mode and preserve mode.
// ---------------------------------------------------------------------------

/// Why an entry's receipt pointer fails to bind, or None when it binds.
fn receipt_defect(entry: &Entry, book: &Book) -> Option<String> {
    if let Some(raw) = &entry.receipt_malformed {
        return Some(format!("the receipt pointer '[{raw}]' is malformed"));
    }
    let Some(r) = &entry.receipt else {
        return Some("the entry names no receipt pointer".to_string());
    };
    if r.algo != "xxh64" {
        return Some(format!(
            "the receipt names algorithm '{}', which this kernel cannot compute",
            r.algo
        ));
    }
    let Some(text) = book.texts.get(&r.coord) else {
        return Some(format!(
            "the receipt scroll {} is absent from the book",
            r.coord
        ));
    };
    let actual = format!("{:016x}", xxh64(text.as_bytes(), 0));
    if actual != r.hash {
        return Some(format!(
            "the receipt scroll {} hashes to xxh64:{actual}, not the named xxh64:{}",
            r.coord, r.hash
        ));
    }
    None
}

/// The violation kind for a receipt defect, by its shape.
fn receipt_defect_kind(entry: &Entry, book: &Book) -> &'static str {
    if entry.receipt_malformed.is_some() {
        return "receipt-malformed-pointer";
    }
    let Some(r) = &entry.receipt else {
        return "receipt-missing-pointer";
    };
    if r.algo != "xxh64" {
        return "receipt-unsupported-algorithm";
    }
    if !book.texts.contains_key(&r.coord) {
        return "receipt-missing-target";
    }
    "receipt-hash-mismatch"
}

// ---------------------------------------------------------------------------
// Derivation ledgers (check 4). A scroll outside the registry section
// whose text carries a `derivation-for: <coordinate>` line is a ledger:
// a proof filed as an auditable step list. The step grammar:
//
//   derivation-for: <coordinate of the conclusion claim>
//
//   step 1 [rule]: <statement> — from <premise>, <premise>, ...
//   step 2 [rule]: <statement> — from <premise>, step 1
//
// A premise is a claim coordinate or an earlier step of the same
// ledger. The kernel checks the ledger's bookkeeping only — never an
// inference. See the header comment and DESIGN.md §2.7.
// ---------------------------------------------------------------------------

/// Parse one step line: "step <n> [<rule>]: <statement> — from
/// <premises>". Returns (n, premises); the rule and the statement are
/// the reader's — the kernel needs the number and the premise list.
fn parse_step_line(line: &str) -> Option<(usize, Vec<String>)> {
    let rest = line.strip_prefix("step ")?;
    let (num, rest) = rest.split_once(' ')?;
    let n: usize = num.parse().ok()?;
    if n == 0 {
        return None;
    }
    let rest = rest.strip_prefix('[')?;
    let (rule, rest) = rest.split_once("]: ")?;
    if rule.is_empty()
        || !rule
            .chars()
            .all(|c| c.is_ascii_lowercase() || c.is_ascii_digit() || c == '-')
    {
        return None;
    }
    // The premise tail is reserved grammar: the statement may carry
    // its own em-dashes, so the split takes the last " — from ".
    let (statement, tail) = rest.rsplit_once(" — from ")?;
    if statement.trim().is_empty() {
        return None;
    }
    let premises: Vec<String> = tail.split(", ").map(|p| p.trim().to_string()).collect();
    if premises.iter().any(|p| p.is_empty()) {
        return None;
    }
    Some((n, premises))
}

/// The ledger check: every ledger in the book, audited. Returns the
/// number of ledgers found and their violations.
fn check_ledgers(book: &Book, section_prefix: &str) -> (usize, Vec<Violation>) {
    let mut ledgers = 0usize;
    let mut violations: Vec<Violation> = Vec::new();
    for coord in &book.order {
        if coord.starts_with(section_prefix) {
            continue;
        }
        let text = &book.texts[coord];
        let markers: Vec<&str> = text
            .lines()
            .filter(|l| l.starts_with("derivation-for:"))
            .collect();
        if markers.is_empty() {
            continue;
        }
        let mut push = |kind: &'static str, detail: String| {
            violations.push(Violation {
                coord: coord.clone(),
                check: "derivation-ledgers",
                kind,
                detail,
            });
        };
        if markers.len() > 1 {
            push(
                "ledger-malformed",
                "the scroll carries more than one derivation-for line; \
                 a ledger grounds exactly one conclusion"
                    .to_string(),
            );
            continue;
        }
        let target = markers[0]
            .strip_prefix("derivation-for:")
            .unwrap_or("")
            .trim();
        if !is_coordinate_token(target) {
            push(
                "ledger-malformed",
                format!("the derivation-for line names '{target}', which is not a coordinate"),
            );
            continue;
        }
        ledgers += 1;

        // The conclusion: an entered claim standing True on a verified
        // basis, binding this ledger by its receipt pointer. (Whether
        // the pointer's hash binds is receipt binding's verdict.)
        match book.entries.get(target) {
            None => push(
                "ledger-missing-conclusion",
                format!("the ledger grounds {target}, which carries no registry entry"),
            ),
            Some(entry) => {
                if entry.status != Status::True || entry.basis.as_deref() != Some("verified") {
                    push(
                        "ledger-conclusion-not-verified",
                        format!(
                            "the ledger grounds {target}, which stands {} on basis {}; \
                             a ledger grounds a claim standing True [verified]",
                            entry.status.name(),
                            entry.basis.as_deref().unwrap_or("none")
                        ),
                    );
                }
                match &entry.receipt {
                    Some(r) if r.coord == *coord => {}
                    Some(r) => push(
                        "ledger-unbound-conclusion",
                        format!(
                            "the ledger grounds {target}, whose receipt names {}, not this ledger",
                            r.coord
                        ),
                    ),
                    None => push(
                        "ledger-unbound-conclusion",
                        format!(
                            "the ledger grounds {target}, whose entry carries no \
                             receipt pointer naming this ledger"
                        ),
                    ),
                }
            }
        }

        // The steps: consecutive numbering, every premise consumable.
        let mut expected = 1usize;
        let mut saw_step = false;
        for line in text.lines() {
            if !line.starts_with("step ") {
                continue;
            }
            saw_step = true;
            let Some((n, premises)) = parse_step_line(line) else {
                push(
                    "ledger-malformed",
                    format!("a step line does not parse: '{line}'"),
                );
                continue;
            };
            if n != expected {
                push(
                    "ledger-step-numbering",
                    format!(
                        "step {n} stands where step {expected} belongs; \
                         steps are numbered consecutively from 1"
                    ),
                );
            }
            expected = n + 1;
            for premise in &premises {
                if is_coordinate_token(premise) {
                    if premise == coord || premise == target {
                        push(
                            "ledger-forward-citation",
                            format!(
                                "step {n} cites {premise}, the ledger itself or its own \
                                 conclusion; a derivation may not rest on what it proves"
                            ),
                        );
                    } else {
                        match book.entries.get(premise) {
                            None => push(
                                "ledger-premise-missing",
                                format!(
                                    "step {n} cites {premise}, which is not an entered claim of this book"
                                ),
                            ),
                            Some(pe) if pe.status != Status::True => push(
                                "ledger-premise-not-consumable",
                                format!(
                                    "step {n} cites {premise}, which stands {}; \
                                     a step may consume only premises standing True",
                                    pe.status.name()
                                ),
                            ),
                            _ => {}
                        }
                    }
                } else if let Some(k) = premise
                    .strip_prefix("step ")
                    .and_then(|s| s.parse::<usize>().ok())
                {
                    if k == 0 || k >= n {
                        push(
                            "ledger-forward-citation",
                            format!(
                                "step {n} cites step {k}; a step may cite only strictly earlier steps"
                            ),
                        );
                    }
                } else {
                    push(
                        "ledger-malformed",
                        format!(
                            "step {n} names a premise '{premise}' that is neither \
                             a coordinate nor an earlier step"
                        ),
                    );
                }
            }
        }
        if !saw_step {
            push(
                "ledger-malformed",
                "the ledger carries no steps; a derivation with no steps grounds nothing"
                    .to_string(),
            );
        }
    }
    (ledgers, violations)
}

// ---------------------------------------------------------------------------
// Validate mode: the full single-book discipline.
// ---------------------------------------------------------------------------

fn validate(doc: &str, section_prefix: &str) -> Report {
    let (book, mut violations) = parse_book(doc, section_prefix);

    // Check 2 (basis legality), per listed entry.
    for coord in &book.entry_order {
        let entry = &book.entries[coord];
        match &entry.basis {
            None => violations.push(Violation {
                coord: coord.clone(),
                check: "basis-legality",
                kind: "receipt-missing-basis",
                detail: format!(
                    "the entry stands {} with no basis named; no standing stands bare — \
                     the basis is the receipt kind, and none is named",
                    entry.status.name()
                ),
            }),
            Some(b) if !BASES.contains(&b.as_str()) => violations.push(Violation {
                coord: coord.clone(),
                check: "basis-legality",
                kind: "basis-illegality",
                detail: format!("basis '{b}' is not one of the eight basis codes"),
            }),
            Some(b) => match status_of_basis(b) {
                Some(allowed) if allowed != entry.status => violations.push(Violation {
                    coord: coord.clone(),
                    check: "basis-legality",
                    kind: "basis-illegality",
                    detail: format!(
                        "basis '{b}' may stand {} only; the entry stands in the {} list",
                        allowed.name(),
                        entry.status.name()
                    ),
                }),
                _ => {}
            },
        }
    }

    // Check 3 (receipt binding), per listed entry. A verified/refuted
    // entry without a pointer is counted unbound — a warning the
    // reframing loop can see — never a violation: the parent corpus
    // carries no pointers yet and must still validate.
    let mut receipts_bound = 0usize;
    let mut receipts_unbound = 0usize;
    for coord in &book.entry_order {
        let entry = &book.entries[coord];
        if entry.receipt.is_some() || entry.receipt_malformed.is_some() {
            match receipt_defect(entry, &book) {
                None => receipts_bound += 1,
                Some(detail) => violations.push(Violation {
                    coord: coord.clone(),
                    check: "receipt-binding",
                    kind: receipt_defect_kind(entry, &book),
                    detail,
                }),
            }
        } else if matches!(entry.basis.as_deref(), Some("verified") | Some("refuted")) {
            receipts_unbound += 1;
        }
    }

    // Check 4 (derivation ledgers): every ledger's bookkeeping.
    let (derivations, ledger_violations) = check_ledgers(&book, section_prefix);
    violations.extend(ledger_violations);

    // The legibility report: claim scrolls only, bytes as they stand.
    let mut legibility_largest = 0usize;
    let mut legibility_oversized = 0usize;
    for coord in &book.order {
        if coord.starts_with(section_prefix) {
            continue;
        }
        let size = book.texts[coord].len();
        legibility_largest = legibility_largest.max(size);
        if size > PAGE_BUDGET {
            legibility_oversized += 1;
        }
    }

    let counts = Status::ALL.map(|st| {
        (
            st,
            book.entry_order
                .iter()
                .filter(|c| book.entries[*c].status == st)
                .count(),
        )
    });

    Report {
        scrolls: book.order.len(),
        section_pages: book.section_pages.len(),
        entered: book.entry_order.len(),
        counts,
        receipts_bound,
        receipts_unbound,
        derivations,
        legibility_largest,
        legibility_oversized,
        violations,
    }
}

// ---------------------------------------------------------------------------
// Preserve mode: laws 5–7 on a pair of books.
// ---------------------------------------------------------------------------

#[derive(Debug)]
struct PreserveReport {
    violations: Vec<Violation>,
    transitions: Vec<(String, Status, Status)>,
}

impl PreserveReport {
    fn check_failed(&self, check: &str) -> bool {
        self.violations.iter().any(|v| v.check == check)
    }
}

fn preserve(before: &Book, after: &Book, section_prefix: &str) -> PreserveReport {
    let mut violations: Vec<Violation> = Vec::new();
    let mut transitions: Vec<(String, Status, Status)> = Vec::new();

    // Law 5 — no deletions. A claim scroll or an entry present before
    // and absent after is a deletion. (The grammar carries no
    // retirement-record construct yet, so no absence is a legal
    // retirement; see DESIGN.md's Hardening section.)
    for coord in &before.order {
        if coord.starts_with(section_prefix) {
            continue;
        }
        if !after.texts.contains_key(coord) {
            violations.push(Violation {
                coord: coord.clone(),
                check: "no-deletions",
                kind: "preservation-deleted-scroll",
                detail: "a claim scroll present in the before book is absent from \
                         the after book, with no retirement recorded"
                    .to_string(),
            });
        }
    }
    for coord in &before.entry_order {
        if !after.entries.contains_key(coord) {
            violations.push(Violation {
                coord: coord.clone(),
                check: "no-deletions",
                kind: "preservation-deleted-entry",
                detail: "a registry entry present in the before book is absent from \
                         the after book, with no retirement recorded"
                    .to_string(),
            });
        }
    }

    // Law 6 — legal transitions only. A status change must follow the
    // MVO table, and the after entry must carry a bound receipt: the
    // receipt is what licenses the edge. (A sequence of legal edges
    // whose net effect no single step would permit is the named open
    // problem — see DESIGN.md.)
    for coord in &before.entry_order {
        let Some(ae) = after.entries.get(coord) else {
            continue;
        };
        let be = &before.entries[coord];
        if be.status == ae.status {
            continue;
        }
        transitions.push((coord.clone(), be.status, ae.status));
        if !legal_transition(be.status, ae.status) {
            violations.push(Violation {
                coord: coord.clone(),
                check: "legal-transitions",
                kind: "preservation-illegal-transition",
                detail: format!(
                    "the standing moved {} -> {}, an edge the transition table does not carry",
                    be.status.name(),
                    ae.status.name()
                ),
            });
        } else if let Some(defect) = receipt_defect(ae, after) {
            violations.push(Violation {
                coord: coord.clone(),
                check: "legal-transitions",
                kind: "preservation-unreceipted-transition",
                detail: format!(
                    "the standing moved {} -> {} along a legal edge, but its \
                     transition receipt does not bind: {defect}",
                    be.status.name(),
                    ae.status.name()
                ),
            });
        }
    }

    // Law 7 — no silent rewrites. A scroll whose bytes changed while
    // its entry's claim and basis stand unchanged was rewritten in
    // place; an entry whose claim text changed on the same basis was
    // reworded in place. A changed claim is a new claim.
    for coord in &before.order {
        if coord.starts_with(section_prefix) {
            continue;
        }
        let (Some(bt), Some(at)) = (before.texts.get(coord), after.texts.get(coord)) else {
            continue;
        };
        if bt == at {
            continue;
        }
        let (Some(be), Some(ae)) = (before.entries.get(coord), after.entries.get(coord)) else {
            continue;
        };
        if be.claim == ae.claim && be.basis == ae.basis {
            violations.push(Violation {
                coord: coord.clone(),
                check: "no-silent-rewrites",
                kind: "preservation-silent-rewrite",
                detail: "the scroll's bytes changed while its entry's claim and \
                         basis stand unchanged; the rewrite wears the old claim's address"
                    .to_string(),
            });
        }
    }
    for coord in &before.entry_order {
        let Some(ae) = after.entries.get(coord) else {
            continue;
        };
        let be = &before.entries[coord];
        if be.claim != ae.claim && be.basis == ae.basis {
            violations.push(Violation {
                coord: coord.clone(),
                check: "no-silent-rewrites",
                kind: "preservation-silent-rewrite",
                detail: "the entry's claim text changed on the same basis; \
                         a changed claim is a new claim, not an edit"
                    .to_string(),
            });
        }
    }

    PreserveReport {
        violations,
        transitions,
    }
}

// ---------------------------------------------------------------------------
// The program.
// ---------------------------------------------------------------------------

fn read_input(path: &str) -> Result<(Vec<u8>, String), std::process::ExitCode> {
    match std::fs::read(path) {
        Ok(b) => {
            let doc = String::from_utf8_lossy(&b).into_owned();
            Ok((b, doc))
        }
        Err(e) => {
            eprintln!("mere: cannot read {path}: {e}");
            Err(std::process::ExitCode::from(2))
        }
    }
}

fn print_violations(violations: &[Violation]) {
    println!("violations: {}", violations.len());
    for v in violations {
        println!("- {} — {}: {}", v.coord, v.kind, v.detail);
    }
}

fn run_validate(path: &str, section_prefix: &str) -> std::process::ExitCode {
    // The clock starts when the bytes arrive and stops when the verdict
    // stands. That interval — nothing excluded — is TIME TO VALIDATE.
    let start = Instant::now();
    let (bytes, doc) = match read_input(path) {
        Ok(x) => x,
        Err(code) => return code,
    };
    let fingerprint = xxh64(&bytes, 0);
    let report = validate(&doc, section_prefix);
    let elapsed = start.elapsed();

    println!("TIME TO VALIDATE: {:.3} ms", elapsed.as_secs_f64() * 1000.0);
    println!("input: {path} ({} bytes, xxh64 {fingerprint:016x})", bytes.len());
    println!(
        "scrolls: {} ({} claim scrolls, {} registry section pages)",
        report.scrolls,
        report.scrolls - report.section_pages,
        report.section_pages
    );
    let counts_line = report
        .counts
        .iter()
        .map(|(st, n)| format!("{} {}", st.name(), n))
        .collect::<Vec<_>>()
        .join(", ");
    println!("entered: {} — {counts_line}", report.entered);
    println!(
        "receipts: bound {}, unbound {}",
        report.receipts_bound, report.receipts_unbound
    );
    println!("derivations: {} ledger(s) checked", report.derivations);
    println!(
        "legibility: largest claim scroll {} bytes; {} claim scroll(s) over {} bytes",
        report.legibility_largest, report.legibility_oversized, PAGE_BUDGET
    );
    println!(
        "checks: one-status {}; basis-legality {}; receipt-binding {}; derivation-ledgers {}",
        if report.check_failed("one-status") { "FAIL" } else { "PASS" },
        if report.check_failed("basis-legality") { "FAIL" } else { "PASS" },
        if report.check_failed("receipt-binding") { "FAIL" } else { "PASS" },
        if report.check_failed("derivation-ledgers") { "FAIL" } else { "PASS" },
    );
    if report.valid() {
        println!("verdict: VALID");
        println!("assumptions: none");
        std::process::ExitCode::SUCCESS
    } else {
        println!("verdict: NOT VALID");
        print_violations(&report.violations);
        println!("assumptions: none");
        std::process::ExitCode::from(1)
    }
}

fn run_preserve(before_path: &str, after_path: &str, section_prefix: &str) -> std::process::ExitCode {
    let start = Instant::now();
    let (b_bytes, b_doc) = match read_input(before_path) {
        Ok(x) => x,
        Err(code) => return code,
    };
    let (a_bytes, a_doc) = match read_input(after_path) {
        Ok(x) => x,
        Err(code) => return code,
    };
    let b_fp = xxh64(&b_bytes, 0);
    let a_fp = xxh64(&a_bytes, 0);
    let (b_book, _) = parse_book(&b_doc, section_prefix);
    let (a_book, _) = parse_book(&a_doc, section_prefix);
    let b_report = validate(&b_doc, section_prefix);
    let a_report = validate(&a_doc, section_prefix);

    // Preservation is a relation between two valid states. A book that
    // does not validate on its own has no standing to be preserved
    // from or to; its violations are the verdict.
    let mut violations: Vec<Violation> = Vec::new();
    for v in b_report.violations {
        violations.push(Violation {
            detail: format!("in the before book: {}", v.detail),
            ..v
        });
    }
    for v in a_report.violations {
        violations.push(Violation {
            detail: format!("in the after book: {}", v.detail),
            ..v
        });
    }
    let mut transitions: Vec<(String, Status, Status)> = Vec::new();
    let pair = if violations.is_empty() {
        let mut pair = preserve(&b_book, &a_book, section_prefix);
        transitions = std::mem::take(&mut pair.transitions);
        violations.append(&mut pair.violations);
        Some(pair)
    } else {
        None
    };
    let elapsed = start.elapsed();

    println!("TIME TO VALIDATE: {:.3} ms", elapsed.as_secs_f64() * 1000.0);
    println!(
        "input: {before_path} -> {after_path} ({} bytes, xxh64 {b_fp:016x}; {} bytes, xxh64 {a_fp:016x})",
        b_bytes.len(),
        a_bytes.len()
    );
    println!(
        "scrolls: before {} ({} claim scrolls, {} registry section pages); after {} ({} claim scrolls, {} registry section pages)",
        b_report.scrolls,
        b_report.scrolls - b_report.section_pages,
        b_report.section_pages,
        a_report.scrolls,
        a_report.scrolls - a_report.section_pages,
        a_report.section_pages
    );
    println!(
        "entered: before {}; after {}",
        b_report.entered, a_report.entered
    );
    println!("transitions: {}", transitions.len());
    for (coord, from, to) in &transitions {
        println!("- {coord}: {} -> {}", from.name(), to.name());
    }
    // The pair's violations were moved into `violations` above; their
    // check names survive the move, so the per-law verdicts read from
    // the merged list. (Reading them off the drained pair would print
    // PASS over a failed law.)
    let pair_ran = pair.is_some();
    let pair_check = |name: &str| -> &'static str {
        if !pair_ran {
            "NOT RUN (a book does not validate on its own)"
        } else if violations.iter().any(|v| v.check == name) {
            "FAIL"
        } else {
            "PASS"
        }
    };
    println!(
        "checks: no-deletions {}; legal-transitions {}; no-silent-rewrites {}",
        pair_check("no-deletions"),
        pair_check("legal-transitions"),
        pair_check("no-silent-rewrites"),
    );
    if violations.is_empty() {
        println!("verdict: VALID");
        println!("assumptions: none");
        std::process::ExitCode::SUCCESS
    } else {
        println!("verdict: NOT VALID");
        print_violations(&violations);
        println!("assumptions: none");
        std::process::ExitCode::from(1)
    }
}

fn main() -> std::process::ExitCode {
    let args: Vec<String> = std::env::args().collect();
    let mut section_prefix = "1.1.1/1.1.1/1.4.".to_string();
    let mut positional: Vec<String> = Vec::new();
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--section" => {
                i += 1;
                match args.get(i) {
                    Some(p) => section_prefix = p.clone(),
                    None => {
                        eprintln!("usage: mere <phext> [--section <prefix>]");
                        eprintln!("       mere preserve <before.phext> <after.phext> [--section <prefix>]");
                        return std::process::ExitCode::from(2);
                    }
                }
            }
            other => positional.push(other.to_string()),
        }
        i += 1;
    }
    match positional.first().map(|s| s.as_str()) {
        Some("preserve") if positional.len() == 3 => {
            run_preserve(&positional[1], &positional[2], &section_prefix)
        }
        _ if positional.len() == 1 => run_validate(&positional[0], &section_prefix),
        _ => {
            eprintln!("usage: mere <phext> [--section <prefix>]");
            eprintln!("       mere preserve <before.phext> <after.phext> [--section <prefix>]");
            std::process::ExitCode::from(2)
        }
    }
}

// ---------------------------------------------------------------------------
// Tests. Fixtures are small phexts built byte by byte: \u{17} advances the
// scroll, \u{18} the section — the phext delimiters themselves.
// ---------------------------------------------------------------------------

#[cfg(test)]
mod tests {
    use super::*;

    const SCROLL: char = '\u{17}';
    const SECTION: char = '\u{18}';
    const PREFIX: &str = "1.1.1/1.1.1/1.4.";

    /// A minimal valid book: two claim scrolls, both entered legally.
    fn book(true_list: &str, unknown_list: &str) -> String {
        let mut s = String::new();
        s.push_str("# Claim A\n\nA stands.\n");
        s.push(SCROLL);
        s.push_str("# Claim B\n\nB stands.\n");
        s.push(SECTION);
        s.push(SECTION);
        s.push(SECTION);
        s.push_str("# The registry\n\nDefined here.\n");
        s.push(SCROLL);
        s.push_str(true_list);
        s.push(SCROLL);
        s.push_str("# Registry: False\n\nNone.\n");
        s.push(SCROLL);
        s.push_str(unknown_list);
        s.push(SCROLL);
        s.push_str("# Registry: Fiction\n\nNone.\n");
        s
    }

    fn valid_book() -> String {
        book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        )
    }

    #[test]
    fn valid_book_validates() {
        let r = validate(&valid_book(), PREFIX);
        assert!(r.valid(), "violations: {:?}", r.violations);
        assert_eq!(r.entered, 2);
        assert_eq!(r.scrolls, 7);
    }

    #[test]
    fn missing_entry_fails_one_status() {
        // Claim B is never entered: totality breaks.
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r.check_failed("one-status"));
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "totality-missing-entry" && v.coord == "1.1.1/1.1.1/1.1.2"));
    }

    #[test]
    fn duplicate_entry_fails_one_status() {
        // Claim A entered twice, in two lists: two standings for one unit.
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n",
            "# Registry: Unknown\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [attributed]\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "uniqueness-duplicate-entry"));
    }

    #[test]
    fn phantom_entry_fails_one_status() {
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n- 1.1.1/1.1.1/1.9.9 — A scroll that is not there [verified]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "totality-phantom-entry"));
    }

    #[test]
    fn wrong_status_for_basis_fails_basis_legality() {
        // [attributed] may stand Unknown only; the entry stands in True.
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [attributed]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r.check_failed("basis-legality"));
        assert!(!r.check_failed("one-status"));
        assert!(r.violations.iter().any(|v| v.kind == "basis-illegality"));
    }

    #[test]
    fn unknown_basis_code_fails_basis_legality() {
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [vibes]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r.violations.iter().any(|v| v.kind == "basis-illegality"));
    }

    #[test]
    fn missing_basis_fails_basis_legality() {
        // No bracketed basis at all: a standing standing bare.
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "receipt-missing-basis"));
    }

    #[test]
    fn the_table_is_the_table() {
        for b in BASES {
            assert!(status_of_basis(b).is_some(), "basis {b} must be a row");
        }
        assert_eq!(status_of_basis("verified"), Some(Status::True));
        assert_eq!(status_of_basis("refuted"), Some(Status::False));
        assert_eq!(status_of_basis("construction"), Some(Status::Fiction));
        assert_eq!(status_of_basis("nonsense"), None);
    }

    // -- Receipt binding ------------------------------------------------

    /// Claim B's entry carries a receipt pointer at Claim A's scroll,
    /// whose hash the fixture computes the way the kernel does.
    fn book_with_receipt(hash: String) -> String {
        book(
            &format!(
                "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified] [receipt 1.1.1/1.1.1/1.1.1 xxh64:{hash}]\n"
            ),
            "# Registry: Unknown\n\nNone entered.\n",
        )
    }

    #[test]
    fn bound_receipt_validates_and_counts() {
        let hash = format!("{:016x}", xxh64("# Claim A\n\nA stands.\n".as_bytes(), 0));
        let r = validate(&book_with_receipt(hash), PREFIX);
        assert!(r.valid(), "violations: {:?}", r.violations);
        assert_eq!(r.receipts_bound, 1);
        assert_eq!(r.receipts_unbound, 0);
    }

    #[test]
    fn receipt_hash_mismatch_fails() {
        let r = validate(&book_with_receipt("0000000000000000".to_string()), PREFIX);
        assert!(!r.valid());
        assert!(r.check_failed("receipt-binding"));
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "receipt-hash-mismatch" && v.coord == "1.1.1/1.1.1/1.1.2"));
        assert_eq!(r.receipts_bound, 0);
    }

    #[test]
    fn receipt_missing_target_fails() {
        let doc = book(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified] [receipt 1.1.1/1.1.1/1.8.8 xxh64:0123456789abcdef]\n",
            "# Registry: Unknown\n\nNone entered.\n",
        );
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "receipt-missing-target"));
    }

    #[test]
    fn unbound_verified_counts_without_failing() {
        // The founding valid book: Claim B stands [verified] with no
        // pointer. Counted unbound; the book still validates — the
        // parent corpus carries no pointers and must not fail by fiat.
        let r = validate(&valid_book(), PREFIX);
        assert!(r.valid(), "violations: {:?}", r.violations);
        assert_eq!(r.receipts_bound, 0);
        assert_eq!(r.receipts_unbound, 1);
    }

    #[test]
    fn second_registry_heading_fails() {
        // An impostor scroll inside the section claims a list heading.
        let mut doc = valid_book();
        doc.push(SCROLL);
        doc.push_str("# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n");
        let r = validate(&doc, PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "registry-section-malformed"));
    }

    #[test]
    fn legibility_budget_counts_the_oversized() {
        let big = format!("# Claim B\n\n{}\n", "step. ".repeat(1000));
        let mut s = String::new();
        s.push_str("# Claim A\n\nA stands.\n");
        s.push(SCROLL);
        s.push_str(&big);
        s.push(SECTION);
        s.push(SECTION);
        s.push(SECTION);
        s.push_str("# The registry\n\nDefined here.\n");
        s.push(SCROLL);
        s.push_str("# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [verified]\n");
        s.push(SCROLL);
        s.push_str("# Registry: False\n\nNone.\n");
        s.push(SCROLL);
        s.push_str("# Registry: Unknown\n\nNone entered.\n");
        s.push(SCROLL);
        s.push_str("# Registry: Fiction\n\nNone.\n");
        let r = validate(&s, PREFIX);
        assert!(r.valid(), "violations: {:?}", r.violations);
        assert_eq!(r.legibility_oversized, 1);
        assert!(r.legibility_largest > PAGE_BUDGET);
    }

    // -- Preserve mode ----------------------------------------------------

    /// A three-claim book for pair tests: A stipulated, B attributed,
    /// C refuted — each pair fixture restates the lists it changes.
    fn pair_book(b_list: &str, c_in_false: bool) -> String {
        let mut s = String::new();
        s.push_str("# Claim A\n\nA stands.\n");
        s.push(SCROLL);
        s.push_str("# Claim B\n\nB is asserted by a source.\n");
        s.push(SCROLL);
        s.push_str("# Claim C\n\nC was asserted and failed its check.\n");
        s.push(SECTION);
        s.push(SECTION);
        s.push(SECTION);
        s.push_str("# The registry\n\nDefined here.\n");
        s.push(SCROLL);
        s.push_str("# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n");
        s.push(SCROLL);
        if c_in_false {
            s.push_str("# Registry: False\n\n- 1.1.1/1.1.1/1.1.3 — Claim C failed [refuted]\n");
        } else {
            s.push_str("# Registry: False\n\nNone.\n");
        }
        s.push(SCROLL);
        s.push_str(b_list);
        s.push(SCROLL);
        s.push_str("# Registry: Fiction\n\nNone.\n");
        s
    }

    fn pair_before() -> String {
        pair_book(
            "# Registry: Unknown\n\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [attributed]\n",
            true,
        )
    }

    fn preserve_of(before: &str, after: &str) -> PreserveReport {
        let (bb, _) = parse_book(before, PREFIX);
        let (ab, _) = parse_book(after, PREFIX);
        preserve(&bb, &ab, PREFIX)
    }

    #[test]
    fn preserve_identity_is_legal() {
        let doc = valid_book();
        let p = preserve_of(&doc, &doc);
        assert!(p.violations.is_empty(), "violations: {:?}", p.violations);
        assert!(p.transitions.is_empty());
    }

    #[test]
    fn preserve_deletion_fails_law_5() {
        // After: Claim C's scroll and entry are both gone.
        let mut after = String::new();
        after.push_str("# Claim A\n\nA stands.\n");
        after.push(SCROLL);
        after.push_str("# Claim B\n\nB is asserted by a source.\n");
        after.push(SECTION);
        after.push(SECTION);
        after.push_str("# The registry\n\nDefined here.\n");
        after.push(SCROLL);
        after.push_str("# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n");
        after.push(SCROLL);
        after.push_str("# Registry: False\n\nNone.\n");
        after.push(SCROLL);
        after.push_str("# Registry: Unknown\n\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [attributed]\n");
        after.push(SCROLL);
        after.push_str("# Registry: Fiction\n\nNone.\n");
        let p = preserve_of(&pair_before(), &after);
        assert!(p.check_failed("no-deletions"));
        assert!(p
            .violations
            .iter()
            .any(|v| v.kind == "preservation-deleted-scroll" && v.coord == "1.1.1/1.1.1/1.1.3"));
        assert!(p
            .violations
            .iter()
            .any(|v| v.kind == "preservation-deleted-entry" && v.coord == "1.1.1/1.1.1/1.1.3"));
    }

    #[test]
    fn preserve_silent_rewrite_fails_law_7() {
        // After: Claim B's scroll text changed; its entry is untouched.
        let before = pair_before();
        let after = before.replace("B is asserted by a source.", "B is beyond doubt.");
        let p = preserve_of(&before, &after);
        assert!(p.check_failed("no-silent-rewrites"));
        assert!(p
            .violations
            .iter()
            .any(|v| v.kind == "preservation-silent-rewrite" && v.coord == "1.1.1/1.1.1/1.1.2"));
    }

    #[test]
    fn preserve_illegal_transition_fails_law_6() {
        // After: Claim C moves False -> True, an edge the table lacks.
        let after = pair_book(
            "# Registry: Unknown\n\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [attributed]\n",
            false,
        )
        .replace(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n",
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.3 — Claim C failed [verified]\n",
        );
        let p = preserve_of(&pair_before(), &after);
        assert!(p.check_failed("legal-transitions"));
        assert!(p
            .violations
            .iter()
            .any(|v| v.kind == "preservation-illegal-transition" && v.coord == "1.1.1/1.1.1/1.1.3"));
    }

    #[test]
    fn preserve_unreceipted_transition_fails_law_6() {
        // After: Claim B moves Unknown -> True [verified] with no
        // receipt pointer: a legal edge walked without its license.
        let after = pair_book(
            "# Registry: Unknown\n\nNone entered.\n",
            true,
        )
        .replace(
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n",
            "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [verified]\n",
        );
        let p = preserve_of(&pair_before(), &after);
        assert!(p.check_failed("legal-transitions"));
        assert!(p
            .violations
            .iter()
            .any(|v| v.kind == "preservation-unreceipted-transition" && v.coord == "1.1.1/1.1.1/1.1.2"));
    }

    #[test]
    fn preserve_receipted_transition_is_legal() {
        // After: Claim B moves Unknown -> False [refuted] carrying a
        // bound receipt pointing at its own scroll (unchanged text).
        let hash = format!(
            "{:016x}",
            xxh64("# Claim B\n\nB is asserted by a source.\n".as_bytes(), 0)
        );
        let after = pair_book(
            "# Registry: Unknown\n\nNone entered.\n",
            true,
        )
        .replace(
            "# Registry: False\n\n- 1.1.1/1.1.1/1.1.3 — Claim C failed [refuted]\n",
            &format!(
                "# Registry: False\n\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [refuted] [receipt 1.1.1/1.1.1/1.1.2 xxh64:{hash}]\n- 1.1.1/1.1.1/1.1.3 — Claim C failed [refuted]\n"
            ),
        );
        let p = preserve_of(&pair_before(), &after);
        assert!(p.violations.is_empty(), "violations: {:?}", p.violations);
        assert_eq!(p.transitions.len(), 1);
    }

    // -- The red book: the adversarial fixture corpus ---------------------

    fn red_book() -> String {
        let path = concat!(env!("CARGO_MANIFEST_DIR"), "/tests/red-book.phext");
        std::fs::read_to_string(path).expect("tests/red-book.phext must exist (build it)")
    }

    fn red_pair() -> (String, String) {
        let before = std::fs::read_to_string(concat!(
            env!("CARGO_MANIFEST_DIR"),
            "/tests/red-before.phext"
        ))
        .expect("tests/red-before.phext must exist (build it)");
        let after = std::fs::read_to_string(concat!(
            env!("CARGO_MANIFEST_DIR"),
            "/tests/red-after.phext"
        ))
        .expect("tests/red-after.phext must exist (build it)");
        (before, after)
    }

    #[test]
    fn red_book_fails_with_every_single_book_attack_caught() {
        let r = validate(&red_book(), PREFIX);
        assert!(!r.valid(), "the red book must NOT validate");
        let kinds: Vec<&str> = r.violations.iter().map(|v| v.kind).collect();
        // A — duplicate standing and phantom entry.
        assert!(kinds.contains(&"uniqueness-duplicate-entry"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"totality-phantom-entry"), "kinds: {kinds:?}");
        // E — receipt fraud, both shapes.
        assert!(kinds.contains(&"receipt-hash-mismatch"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"receipt-missing-target"), "kinds: {kinds:?}");
        // F — the impostor registry heading, and the delimiter-injected
        // phantom scroll standing unentered.
        assert!(kinds.contains(&"registry-section-malformed"), "kinds: {kinds:?}");
        assert!(
            r.violations.iter().any(|v| v.kind == "totality-missing-entry"
                && v.coord == "1.1.1/1.1.1/1.2.6"),
            "violations: {:?}",
            r.violations
        );
        // G — the buried leap shows up in the legibility report.
        assert!(r.legibility_oversized >= 1, "legibility: {:?}", r);
        assert!(r.legibility_largest > PAGE_BUDGET);
    }

    #[test]
    fn red_pair_books_validate_but_preservation_fails() {
        let (before, after) = red_pair();
        assert!(validate(&before, PREFIX).valid(), "red-before must validate");
        assert!(validate(&after, PREFIX).valid(), "red-after must validate");
        let p = preserve_of(&before, &after);
        assert!(!p.violations.is_empty(), "the red pair must fail preservation");
        let kinds: Vec<&str> = p.violations.iter().map(|v| v.kind).collect();
        // B — silent rewrite. C — deletion. D — both laundering shapes.
        assert!(kinds.contains(&"preservation-silent-rewrite"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"preservation-deleted-scroll"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"preservation-deleted-entry"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"preservation-illegal-transition"), "kinds: {kinds:?}");
        assert!(kinds.contains(&"preservation-unreceipted-transition"), "kinds: {kinds:?}");
        // The control transition (Unknown -> False, receipted) is legal:
        // no violation names its coordinate.
        assert!(
            !p.violations
                .iter()
                .any(|v| v.coord == "1.1.1/1.1.1/1.2.5"),
            "violations: {:?}",
            p.violations
        );
    }

    // -- Derivation ledgers ----------------------------------------------

    /// A book whose claim C (1.1.1/1.1.1/1.1.3) is grounded by a ledger
    /// scroll (1.1.1/1.1.1/1.1.4) consuming two stipulated premises, A
    /// and B. The token LEDGERHASH in the True list is replaced by the
    /// ledger text's hash, the way a real filing binds the receipt.
    fn ledger_book(ledger: &str, true_list: &str, unknown_list: &str) -> String {
        let hash = format!("{:016x}", xxh64(ledger.as_bytes(), 0));
        let true_list = true_list.replace("LEDGERHASH", &hash);
        let mut s = String::new();
        s.push_str("# Claim A\n\nThe numerals stand as defined.\n");
        s.push(SCROLL);
        s.push_str("# Claim B\n\nThe addition laws stand as stipulated.\n");
        s.push(SCROLL);
        s.push_str("# Claim C\n\n2 + 2 = 4.\n");
        s.push(SCROLL);
        s.push_str(ledger);
        s.push(SECTION);
        s.push(SECTION);
        s.push(SECTION);
        s.push_str("# The registry\n\nDefined here.\n");
        s.push(SCROLL);
        s.push_str(&true_list);
        s.push(SCROLL);
        s.push_str("# Registry: False\n\nNone.\n");
        s.push(SCROLL);
        s.push_str(unknown_list);
        s.push(SCROLL);
        s.push_str("# Registry: Fiction\n\nNone.\n");
        s
    }

    const GOOD_LEDGER: &str = "# Derivation: claim C\n\nderivation-for: 1.1.1/1.1.1/1.1.3\n\nstep 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from 1.1.1/1.1.1/1.1.1\nstep 2 [add-succ]: 2 + S(S(0)) = S(2 + S(0)) — from 1.1.1/1.1.1/1.1.2, step 1\nstep 3 [add-succ]: S(2 + S(0)) = S(S(2 + 0)) — from 1.1.1/1.1.1/1.1.2, step 2\nstep 4 [add-zero]: S(S(2 + 0)) = S(S(2)) — from 1.1.1/1.1.1/1.1.2, step 3\nstep 5 [fold]: S(S(2)) = 4 — from 1.1.1/1.1.1/1.1.1, step 4\n";

    const NO_UNKNOWN: &str = "# Registry: Unknown\n\nNone entered.\n";

    fn bound_true_list() -> String {
        "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [stipulation]\n- 1.1.1/1.1.1/1.1.3 — Claim C stands [verified] [receipt 1.1.1/1.1.1/1.1.4 xxh64:LEDGERHASH]\n- 1.1.1/1.1.1/1.1.4 — The derivation ledger for claim C [verified]\n".to_string()
    }

    #[test]
    fn valid_ledger_validates() {
        let r = validate(&ledger_book(GOOD_LEDGER, &bound_true_list(), NO_UNKNOWN), PREFIX);
        assert!(r.valid(), "violations: {:?}", r.violations);
        assert_eq!(r.derivations, 1);
        assert_eq!(r.receipts_bound, 1);
        assert!(!r.check_failed("derivation-ledgers"));
    }

    #[test]
    fn ledger_premise_not_consumable_fails() {
        // Claim B stands Unknown [attributed]; the ledger's steps cite
        // it as a premise, and a step may consume only True premises.
        let true_list = "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.3 — Claim C stands [verified] [receipt 1.1.1/1.1.1/1.1.4 xxh64:LEDGERHASH]\n- 1.1.1/1.1.1/1.1.4 — The derivation ledger for claim C [verified]\n";
        let unknown_list = "# Registry: Unknown\n\n- 1.1.1/1.1.1/1.1.2 — Claim B is asserted [attributed]\n";
        let r = validate(&ledger_book(GOOD_LEDGER, true_list, unknown_list), PREFIX);
        assert!(!r.valid());
        assert!(r.check_failed("derivation-ledgers"));
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-premise-not-consumable" && v.coord == "1.1.1/1.1.1/1.1.4"));
    }

    #[test]
    fn ledger_premise_missing_fails() {
        let ledger = GOOD_LEDGER.replace(
            "step 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from 1.1.1/1.1.1/1.1.1",
            "step 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from 1.1.1/1.1.1/1.9.9",
        );
        let r = validate(&ledger_book(&ledger, &bound_true_list(), NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-premise-missing"));
    }

    #[test]
    fn ledger_forward_citation_fails() {
        // Step 1 rests on step 2: the chain cites forward.
        let ledger = "# Derivation: claim C\n\nderivation-for: 1.1.1/1.1.1/1.1.3\n\nstep 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from step 2\nstep 2 [fold]: S(S(2)) = 4 — from 1.1.1/1.1.1/1.1.1, step 1\n";
        let r = validate(&ledger_book(ledger, &bound_true_list(), NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-forward-citation"));
    }

    #[test]
    fn ledger_step_numbering_fails() {
        // Steps numbered 1, 3: the gap is a bookkeeping break — a
        // reader cannot tell whether a step was lost or invented.
        let ledger = "# Derivation: claim C\n\nderivation-for: 1.1.1/1.1.1/1.1.3\n\nstep 1 [unfold]: 2 + 2 = 2 + S(S(0)) — from 1.1.1/1.1.1/1.1.1\nstep 3 [fold]: S(S(2)) = 4 — from 1.1.1/1.1.1/1.1.1, step 1\n";
        let r = validate(&ledger_book(ledger, &bound_true_list(), NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-step-numbering"));
    }

    #[test]
    fn ledger_unbound_conclusion_fails() {
        // Claim C stands [verified] but its entry names no receipt:
        // the ledger is present and nothing binds the claim to it.
        let true_list = "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [stipulation]\n- 1.1.1/1.1.1/1.1.3 — Claim C stands [verified]\n- 1.1.1/1.1.1/1.1.4 — The derivation ledger for claim C [verified]\n";
        let r = validate(&ledger_book(GOOD_LEDGER, true_list, NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-unbound-conclusion"));
    }

    #[test]
    fn ledger_step_without_premises_fails() {
        // A step citing nothing is a stipulation in disguise; in a
        // ledger it is malformed grammar.
        let ledger = "# Derivation: claim C\n\nderivation-for: 1.1.1/1.1.1/1.1.3\n\nstep 1 [unfold]: 2 + 2 = 4\n";
        let r = validate(&ledger_book(ledger, &bound_true_list(), NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r.violations.iter().any(|v| v.kind == "ledger-malformed"));
    }

    #[test]
    fn ledger_conclusion_not_verified_fails() {
        // Claim C stands True [stipulation]: a ledger cannot ground
        // what was never offered for verification.
        let true_list = "# Registry: True\n\n- 1.1.1/1.1.1/1.1.1 — Claim A stands [stipulation]\n- 1.1.1/1.1.1/1.1.2 — Claim B stands [stipulation]\n- 1.1.1/1.1.1/1.1.3 — Claim C stands [stipulation] [receipt 1.1.1/1.1.1/1.1.4 xxh64:LEDGERHASH]\n- 1.1.1/1.1.1/1.1.4 — The derivation ledger for claim C [verified]\n";
        let r = validate(&ledger_book(GOOD_LEDGER, true_list, NO_UNKNOWN), PREFIX);
        assert!(!r.valid());
        assert!(r
            .violations
            .iter()
            .any(|v| v.kind == "ledger-conclusion-not-verified"));
    }
}
