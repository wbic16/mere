//! mere — a minimal math oracle.
//!
//! Reads a phext through libphext and validates its registry: the section
//! of the phext that enters every claim-bearing scroll exactly once, each
//! entry carrying one status on a named basis. Two founding checks:
//!
//!   1. one-status      — every scroll outside the registry section is
//!                        entered exactly once across the four lists
//!                        (True / False / Unknown / Fiction); no entry is
//!                        duplicated, none names a scroll that does not
//!                        exist, and no registry-section page is listed in
//!                        its own lists (section pages stand by self-entry,
//!                        True on a stipulation basis).
//!   2. basis legality  — every entry names a basis; the basis is one of
//!                        the eight codes; and the status of the list it
//!                        stands in is the status its basis row allows.
//!
//! The headline of every run is TIME TO VALIDATE: the wall-clock from the
//! input bytes arriving to the verdict standing. Mere has one form — the
//! readable form — and this file is most of it. The trust surface is the
//! input bytes and this code.

use std::collections::{HashMap, HashSet};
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

// ---------------------------------------------------------------------------
// The report.
// ---------------------------------------------------------------------------

#[derive(Debug)]
struct Violation {
    coord: String,
    check: &'static str, // "one-status" or "basis-legality"
    kind: &'static str,
    detail: String,
}

#[derive(Debug)]
struct Report {
    scrolls: usize,
    section_pages: usize,
    entered: usize,
    counts: [(Status, usize); 4],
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
// Entry lines: `- <coordinate> — <claim> [<basis>]` (the MOAT grammar).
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

struct Entry {
    coord: String,
    status: Status,
    basis: Option<String>,
}

/// Parse one entry line. Returns None when the line is not an entry line.
fn parse_entry_line(line: &str, status: Status) -> Option<Entry> {
    let rest = line.strip_prefix("- ")?;
    let (coord, rest) = rest.split_once(" — ")?;
    if !is_coordinate_token(coord) {
        return None;
    }
    // The basis is the final bracketed token; the claim may itself
    // contain brackets and em-dashes.
    let basis = if rest.ends_with(']') {
        rest.rfind('[').and_then(|open| {
            let token = &rest[open + 1..rest.len() - 1];
            if !token.is_empty() && token.chars().all(|c| c.is_ascii_lowercase()) {
                Some(token.to_string())
            } else {
                None
            }
        })
    } else {
        None
    };
    Some(Entry {
        coord: coord.to_string(),
        status,
        basis,
    })
}

// ---------------------------------------------------------------------------
// The validation.
// ---------------------------------------------------------------------------

fn validate(doc: &str, section_prefix: &str) -> Report {
    let positioned = phext::phokenize(doc);
    let mut scroll_order: Vec<String> = Vec::new();
    let mut scroll_set: HashSet<String> = HashSet::new();
    let mut texts: HashMap<String, String> = HashMap::new();
    for ps in &positioned {
        let c = ps.coord.to_string();
        if scroll_set.insert(c.clone()) {
            scroll_order.push(c.clone());
        }
        texts.entry(c).or_insert_with(|| ps.scroll.clone());
    }

    let mut violations: Vec<Violation> = Vec::new();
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
            if !scroll_set.contains(&coord) {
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

    // Check 1 (totality): every scroll outside the section is listed.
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

    // Check 2 (basis legality + receipt-backed), per listed entry.
    for coord in &entry_order {
        let entry = &entries[coord];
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

    let counts = Status::ALL.map(|st| {
        (
            st,
            entry_order.iter().filter(|c| entries[*c].status == st).count(),
        )
    });

    Report {
        scrolls: scroll_order.len(),
        section_pages: section_pages.len(),
        entered: entry_order.len(),
        counts,
        violations,
    }
}

// ---------------------------------------------------------------------------
// The program.
// ---------------------------------------------------------------------------

fn main() -> std::process::ExitCode {
    let args: Vec<String> = std::env::args().collect();
    let mut section_prefix = "1.1.1/1.1.1/1.4.".to_string();
    let mut path: Option<String> = None;
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--section" => {
                i += 1;
                match args.get(i) {
                    Some(p) => section_prefix = p.clone(),
                    None => {
                        eprintln!("usage: mere <phext> [--section <prefix>]");
                        return std::process::ExitCode::from(2);
                    }
                }
            }
            other => path = Some(other.to_string()),
        }
        i += 1;
    }
    let Some(path) = path else {
        eprintln!("usage: mere <phext> [--section <prefix>]");
        return std::process::ExitCode::from(2);
    };

    // The clock starts when the bytes arrive and stops when the verdict
    // stands. That interval — nothing excluded — is TIME TO VALIDATE.
    let start = Instant::now();
    let bytes = match std::fs::read(&path) {
        Ok(b) => b,
        Err(e) => {
            eprintln!("mere: cannot read {path}: {e}");
            return std::process::ExitCode::from(2);
        }
    };
    let fingerprint = xxh64(&bytes, 0);
    let doc = String::from_utf8_lossy(&bytes);
    let report = validate(&doc, &section_prefix);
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
        "checks: one-status {}; basis-legality {}",
        if report.check_failed("one-status") { "FAIL" } else { "PASS" },
        if report.check_failed("basis-legality") { "FAIL" } else { "PASS" },
    );
    if report.valid() {
        println!("verdict: VALID");
        println!("assumptions: none");
        std::process::ExitCode::SUCCESS
    } else {
        println!("verdict: NOT VALID");
        println!("violations: {}", report.violations.len());
        for v in &report.violations {
            println!("- {} — {}: {}", v.coord, v.kind, v.detail);
        }
        println!("assumptions: none");
        std::process::ExitCode::from(1)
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
}
