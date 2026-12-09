#!/usr/bin/env python3
"""MVT census v2: parse mathlib4 .lean sources as inert text; extract every
type class: `class` declarations (incl. `class abbrev`, `class inductive`)
and the `@[class] structure` form. Per class: full name, file, line,
namespace, sort ascription, extends-parents (or := parents for abbrev),
instance-binder class references, fields (name, type or default), ctors.

Nothing in the parsed tree is executed, built, or loaded; text only.
Usage: census.py <repo_root> <out.json>
"""
import json, os, re, sys

ROOT = sys.argv[1]
OUT = sys.argv[2]
COMMIT = "81afe3a0946c01d15986110352287a067ed4f2e4"

def strip_comments(text):
    """Blank comments AND string contents (newlines preserved)."""
    out = []
    i, n = 0, len(text)
    state = "code"; depth = 0
    while i < n:
        c = text[i]
        nxt = text[i+1] if i + 1 < n else ""
        if state == "code":
            if c == "-" and nxt == "-":
                state = "line"; out.append("  "); i += 2
            elif c == "/" and nxt == "-":
                state = "block"; depth = 1; out.append("  "); i += 2
            elif c == '"':
                state = "string"; out.append(" "); i += 1
            else:
                out.append(c); i += 1
        elif state == "line":
            if c == "\n":
                state = "code"; out.append(c)
            else:
                out.append(" ")
            i += 1
        elif state == "block":
            if c == "/" and nxt == "-":
                depth += 1; out.append("  "); i += 2
            elif c == "-" and nxt == "/":
                depth -= 1; out.append("  "); i += 2
                if depth == 0: state = "code"
            else:
                out.append("\n" if c == "\n" else " "); i += 1
        elif state == "string":
            if c == "\\" and i + 1 < n:
                out.append("  " if text[i+1] != "\n" else " \n"); i += 2
            elif c == '"':
                state = "code"; out.append(" "); i += 1
            elif c == "\n":
                out.append("\n"); i += 1
            else:
                out.append(" "); i += 1
    return "".join(out)

IDENT = r"[A-Za-z_\u0391-\u03a9\u03b1-\u03c9][\w.'\u2080-\u2089]*"
MODS = r"(?:@\[[^\]]*\]\s*)?(?:public\s+)?(?:protected\s+)?(?:private\s+)?"
CLASS_RE = re.compile(r"^\s*" + MODS + r"class\s+(abbrev\s+)?(inductive\s+)?(" + IDENT + r")")
STRUCT_RE = re.compile(r"^\s*" + MODS + r"structure\s+(" + IDENT + r")")
NS_RE = re.compile(r"^\s*(?:public\s+)?namespace\s+([A-Za-z_][\w.]*)")
SECTION_RE = re.compile(r"^\s*(?:public\s+|private\s+)?section\b")
END_RE = re.compile(r"^\s*end\b")
FIELD_RE = re.compile(r"^\s*(?:protected\s+)?\|?\s*(" + IDENT + r")\s*(:|:=)\s*(.*)$")
CTOR_RE = re.compile(r"^\s*\|\s*(" + IDENT + r")\s*(.*)$")

def bracket_depth(s):
    d = 0
    for ch in s:
        if ch in "([{": d += 1
        elif ch in ")]}": d -= 1
    return d

def find_where(s):
    d = 0; i = 0
    while i < len(s):
        c = s[i]
        if c in "([{": d += 1
        elif c in ")]}": d -= 1
        elif d == 0 and c == "w" and s.startswith("where", i):
            before = s[i-1] if i > 0 else " "
            after = s[i+5] if i + 5 < len(s) else " "
            if not (before.isalnum() or before in "_'.") and not (after.isalnum() or after in "_'."):
                return i
        i += 1
    return None

TOK_RE = re.compile(r"\u00ab[^\u00bb]*\u00bb|[A-Za-z_\u0391-\u03a9\u03b1-\u03c9][\w'\u2080-\u2089]*(?:\.[A-Za-z_\u0391-\u03a9\u03b1-\u03c9][\w'\u2080-\u2089]*)*|\(|\)|\[|\]|\{|\}|,|:|[^\s]")
def tokenize(s):
    return TOK_RE.findall(s)

def split_default(s):
    """Split 'type := default' at the first depth-0 ':='."""
    d = 0; i = 0
    while i + 1 < len(s):
        c = s[i]
        if c in "([{": d += 1
        elif c in ")]}": d -= 1
        elif d == 0 and c == ":" and s[i+1] == "=":
            return s[:i].strip(), s[i+2:].strip()
        i += 1
    return s.strip(), None

def parse_header(pre):
    """Returns (sort_text, prop, parents_raw, binder_refs, binder_groups)."""
    toks = tokenize(pre)
    pos = 0; sort_text = None; parents = []; binders = []; groups = []
    def skip_group(pos):
        close = {"(": ")", "[": "]", "{": "}"}[toks[pos]]
        op = toks[pos]; d = 0
        while pos < len(toks):
            if toks[pos] == op: d += 1
            elif toks[pos] == close:
                d -= 1
                if d == 0: return pos + 1
            pos += 1
        return pos
    while pos < len(toks) and toks[pos] in "([{":
        end = skip_group(pos)
        groups.append(" ".join(toks[pos+1:end-1]))
        if toks[pos] == "[":
            grp = toks[pos+1:end-1]
            if "\u2200" not in grp and grp:
                if len(grp) >= 3 and grp[1] == ":":
                    binders.append(grp[2])
                elif grp[0] not in ("instance",):
                    binders.append(grp[0])
            pos = end
        else:
            pos = skip_group(pos)
    def parse_parents(pos):
        ps = []
        while pos < len(toks):
            ps.append(toks[pos]); pos += 1
            d = 0
            while pos < len(toks):
                t = toks[pos]
                if t in "([{": d += 1
                elif t in ")]}": d -= 1
                elif t == "," and d == 0: break
                pos += 1
            if pos < len(toks) and toks[pos] == ",":
                pos += 1; continue
            break
        return ps, pos
    if pos + 1 < len(toks) and toks[pos] == ":" and toks[pos+1] == "=":
        parents, pos = parse_parents(pos + 2)
    elif pos < len(toks) and toks[pos] == ":":
        pos += 1; start = pos
        while pos < len(toks) and toks[pos] != "extends" and not (toks[pos] == ":" and pos + 1 < len(toks) and toks[pos+1] == "="):
            pos += 1
        sort_text = " ".join(toks[start:pos])
        if pos + 1 < len(toks) and toks[pos] == ":" and toks[pos+1] == "=":
            parents, pos = parse_parents(pos + 2)
    if pos < len(toks) and toks[pos] == "extends":
        parents, pos = parse_parents(pos + 1)
    prop = False
    if sort_text:
        cod = sort_text.split("\u2192")[-1].strip()
        prop = (sort_text == "Prop") or (cod == "Prop")
    return sort_text, prop, parents, binders, groups


def parse_field_line(txt):
    """Parse one field line: [protected] [|] name binders (: type | := default),
    or an instance-implicit field written [name : type].
    Returns dict {n, binders, t, dflt} or None."""
    s = txt.strip()
    if s.startswith("protected "):
        s = s[len("protected "):].lstrip()
    if s.startswith("|"):
        s = s[1:].lstrip()
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        m = re.match(IDENT, inner)
        if m:
            rest = inner[m.end():].lstrip()
            if rest.startswith(":"):
                t, dflt = split_default(" ".join(rest[1:].split()))
                return {"n": m.group(0), "binders": "[inst]", "t": t, "dflt": dflt}
        return None
    m = re.match(IDENT, s)
    if not m:
        return None
    name = m.group(0)
    rest = s[m.end():].lstrip()
    binders = ""
    while rest:
        if rest[:1] in ("(", "[", "{", "\u2983"):
            close = {"(": ")", "[": "]", "{": "}", "\u2983": "\u2984"}[rest[0]]
            d = 0; k = 0
            while k < len(rest):
                if rest[k] == rest[0]: d += 1
                elif rest[k] == close:
                    d -= 1
                    if d == 0: break
                k += 1
            if d != 0:
                return None
            binders += (" " if binders else "") + rest[:k+1]
            rest = rest[k+1:].lstrip()
        elif rest.startswith(":"):
            break
        else:
            bm = re.match(IDENT, rest)
            if not bm:
                return None
            binders += (" " if binders else "") + bm.group(0)
            rest = rest[bm.end():].lstrip()
    if rest.startswith(":="):
        return {"n": name, "binders": binders, "t": None, "dflt": " ".join(rest[2:].split())}
    if rest.startswith(":"):
        t, dflt = split_default(" ".join(rest[1:].split()))
        return {"n": name, "binders": binders, "t": t, "dflt": dflt}
    return None

def parse_decl(lines, i, stack, m, via):
    first = lines[i]
    indent = len(first) - len(first.lstrip())
    if via == "class":
        abbrev = bool(m.group(1)); inductive = bool(m.group(2)); name = m.group(3)
    else:
        abbrev = False; inductive = False; name = m.group(1)
    name = name.rstrip(".")
    header = first[m.end():]
    j = i
    while True:
        if find_where(header) is not None: break
        if j + 1 >= len(lines): break
        nxt = lines[j+1]; nstripped = nxt.strip(); nindent = len(nxt) - len(nxt.lstrip())
        extend = False
        if bracket_depth(header) > 0: extend = True
        elif header.rstrip().endswith(","): extend = True
        elif header.rstrip().endswith("extends"): extend = True
        elif header.rstrip().endswith(":"): extend = True
        elif nstripped == "where" or nstripped.startswith("extends ") or nstripped.startswith("extends\t"): extend = True
        elif nstripped[:1] in ("(", "[", "{") and nindent > indent: extend = True
        if not extend: break
        j += 1; header += "\n" + lines[j]
    wpos = find_where(header)
    fields = []; ctors = []
    next_i = j + 1
    if wpos is not None:
        pre = header[:wpos]
        after = header[wpos+5:].strip()
        raw_fields = []
        if after:
            raw_fields.append(after)
        k = j + 1
        field_indent = None
        while k < len(lines):
            ln = lines[k]
            if ln.strip() == "":
                k += 1; continue
            ind = len(ln) - len(ln.lstrip())
            if ind <= indent: break
            if field_indent is None: field_indent = ind
            if ind == field_indent:
                raw_fields.append(ln.strip())
            elif raw_fields:
                raw_fields[-1] += " " + ln.strip()
            k += 1
        next_i = k
        for txt in raw_fields:
            pf = parse_field_line(txt)
            if pf:
                fields.append(pf)
            else:
                fields.append({"n": "<unparsed>", "binders": "", "t": " ".join(txt.split()), "dflt": None})
    else:
        pre = header
        if inductive:
            k = j + 1
            while k < len(lines):
                ln = lines[k]
                if ln.strip() == "":
                    k += 1; continue
                ind = len(ln) - len(ln.lstrip())
                cm = CTOR_RE.match(ln.strip()) if ln.strip().startswith("|") else None
                if cm and ind >= indent:
                    ctors.append({"n": cm.group(1), "t": " ".join(cm.group(2).split())})
                    k += 1; continue
                if ctors and ind > indent:
                    ctors[-1]["t"] += " " + ln.strip()
                    k += 1; continue
                break
            next_i = k
            next_i = k
    sort_text, prop, parents, binders, groups = parse_header(pre)
    ns_frames = [f[1] for f in stack if f[0] == "ns"]
    ns = ".".join(ns_frames)
    full = (ns + "." + name) if ns else name
    return {"name": full, "short": name, "ns": ns, "sort": sort_text, "prop": prop,
            "inductive": inductive, "abbrev": abbrev, "via": via,
            "parents_raw": parents, "binders_raw": binders, "binder_groups": groups, "fields": fields,
            "ctors": ctors, "line": i + 1}, next_i

def parse_file(path, rel):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    lines = strip_comments(text).split("\n")
    stack = []; records = []
    attr_pending = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("@["):
            attr_pending += " " + stripped
        m = NS_RE.match(line)
        if m:
            stack.append(("ns", m.group(1))); attr_pending = ""; i += 1; continue
        if SECTION_RE.match(line):
            stack.append(("sec",)); attr_pending = ""; i += 1; continue
        if END_RE.match(line):
            if stack: stack.pop()
            attr_pending = ""; i += 1; continue
        m = CLASS_RE.match(line)
        if m:
            rec, i = parse_decl(lines, i, stack, m, "class")
            rec["file"] = rel; records.append(rec); attr_pending = ""; continue
        m = STRUCT_RE.match(line)
        if m and ("class" in attr_pending or "@[class" in line):
            rec, i = parse_decl(lines, i, stack, m, "attr-structure")
            rec["file"] = rel; records.append(rec); attr_pending = ""; continue
        if stripped and not stripped.startswith("@["):
            attr_pending = ""
        i += 1
    return records

def main():
    all_records = []; files = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "Mathlib")):
        dirnames.sort()
        for fn in sorted(filenames):
            if fn.endswith(".lean"):
                files.append(os.path.join(dirpath, fn))
    for path in files:
        rel = os.path.relpath(path, ROOT)
        all_records.extend(parse_file(path, rel))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"commit": COMMIT, "classes": all_records}, f, ensure_ascii=False, indent=1)
    print(f"files parsed: {len(files)}")
    print(f"classes found: {len(all_records)}")
    print(f"via attr-structure: {sum(1 for c in all_records if c['via'] == 'attr-structure')}")
    print(f"abbrev: {sum(1 for c in all_records if c['abbrev'])}; inductive: {sum(1 for c in all_records if c['inductive'])}")

if __name__ == "__main__":
    main()
